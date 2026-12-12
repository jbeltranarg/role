"""Tests de la equidad dentro del emparejamiento (pasadas 2 y 3 del motor)."""

from collections import Counter

import pytest

from engine.candidates import candidate_sessions
from engine.model import solve_matching
from engine.models import PastMeeting, Session, WeeklyRequest
from engine.session_limits import resolve_limits


def request(user_id: str, slots: range, closer_max: int, lead_max: int) -> WeeklyRequest:
    return WeeklyRequest(
        user_id=user_id,
        availability=frozenset(slots),
        closer_max=closer_max,
        lead_max=lead_max,
        observer_max=0,
        wants_observer=False,
    )


def match(
    requests: list[WeeklyRequest],
    history: list[PastMeeting] | None = None,
    past_satisfaction: dict[str, float] | None = None,
) -> list[Session]:
    limits = {r.user_id: resolve_limits(r, coins=10) for r in requests}
    return solve_matching(
        candidate_sessions(requests, limits), limits, history or [], past_satisfaction
    )


def closers(chosen: list[Session]) -> Counter[str]:
    return Counter(s.closer_id for s in chosen)


def test_the_one_who_asks_for_little_is_served_before_the_fifth_session() -> None:
    # Ejemplo de la conversación: Ana pide 3 y Pablo 1, pero Xavi solo puede ser lead 3
    # veces. Ana 3 + Pablo 0 dejaría a Pablo en 0 %; Ana 2 + Pablo 1 es más justo.
    requests = [
        request("ana", range(40, 49), closer_max=3, lead_max=0),
        request("pablo", range(40, 49), closer_max=1, lead_max=0),
        request("xavi", range(40, 49), closer_max=0, lead_max=3),
    ]
    chosen = match(requests)
    assert len(chosen) == 3
    assert closers(chosen) == {"ana": 2, "pablo": 1}


def test_equal_requests_share_the_available_sessions() -> None:
    # Ana y Pablo piden 2 cada uno; solo hay 2 sesiones: una para cada uno, no 2 y 0.
    requests = [
        request("ana", range(40, 46), closer_max=2, lead_max=0),
        request("pablo", range(40, 46), closer_max=2, lead_max=0),
        request("xavi", range(40, 46), closer_max=0, lead_max=2),
    ]
    chosen = match(requests)
    assert len(chosen) == 2
    assert closers(chosen) == {"ana": 1, "pablo": 1}


def test_equity_never_costs_a_session() -> None:
    # Misma situación que el primer test: el total sigue siendo el máximo (3).
    requests = [
        request("ana", range(40, 49), closer_max=3, lead_max=0),
        request("pablo", range(40, 49), closer_max=1, lead_max=0),
        request("xavi", range(40, 49), closer_max=0, lead_max=3),
    ]
    assert len(match(requests)) == 3


def two_closers_one_lead() -> list[WeeklyRequest]:
    """Ana y Pablo piden 1 sesión como closer; Xavi solo puede ser lead 1 vez."""
    return [
        request("ana", range(40, 43), closer_max=1, lead_max=0),
        request("pablo", range(40, 43), closer_max=1, lead_max=0),
        request("xavi", range(40, 43), closer_max=0, lead_max=1),
    ]


def test_the_less_satisfied_recently_is_served_first() -> None:
    # Ana salió muy bien parada hace poco (0,9) y Pablo muy mal (0,1): sirve a Pablo.
    chosen = match(two_closers_one_lead(), past_satisfaction={"ana": 0.9, "pablo": 0.1})
    assert chosen == [Session("pablo", "xavi", 40)]


def test_the_priority_follows_the_past_satisfaction_not_the_alphabet() -> None:
    chosen = match(two_closers_one_lead(), past_satisfaction={"ana": 0.1, "pablo": 0.9})
    assert chosen == [Session("ana", "xavi", 40)]


def test_users_without_past_satisfaction_count_only_this_week() -> None:
    # Ana no tiene historial: sin sesión, esta semana queda al 0 %. Pablo, aunque salió
    # mal parado (pasado 0,1), sin sesión queda al 5 % (media de 0,1 y 0). Gana quien
    # está peor ahora mismo: Ana.
    chosen = match(two_closers_one_lead(), past_satisfaction={"pablo": 0.1})
    assert chosen == [Session("ana", "xavi", 40)]


def test_equity_goes_before_rotation() -> None:
    # Ana y Xavi se vieron la semana pasada. Sin pasado de satisfacción, la rotación
    # prefiere a Pablo; pero Ana quedó muy mal parada y la equidad manda sobre la rotación.
    history = [PastMeeting("ana", "xavi", 1)]
    only_rotation = match(two_closers_one_lead(), history=history)
    assert only_rotation == [Session("pablo", "xavi", 40)]

    with_equity = match(
        two_closers_one_lead(),
        history=history,
        past_satisfaction={"ana": 0.0, "pablo": 0.9},
    )
    assert with_equity == [Session("ana", "xavi", 40)]


def test_user_with_no_possible_partner_does_not_block_the_others() -> None:
    # Marta no coincide con nadie: no tiene sesiones candidatas y no debe falsear el reparto.
    requests = [
        *two_closers_one_lead(),
        request("marta", range(100, 103), closer_max=1, lead_max=0),
    ]
    chosen = match(requests, past_satisfaction={"ana": 0.9, "pablo": 0.1})
    assert chosen == [Session("pablo", "xavi", 40)]


def test_everyone_gets_a_first_session_before_anyone_gets_a_second() -> None:
    # Tres closers piden 3 cada uno; Xavi solo puede ser lead 3 veces: una para cada uno.
    requests = [
        request(name, range(40, 49), closer_max=3, lead_max=0) for name in ("ana", "bea", "pol")
    ]
    requests.append(request("xavi", range(40, 49), closer_max=0, lead_max=3))
    chosen = match(requests)
    assert closers(chosen) == {"ana": 1, "bea": 1, "pol": 1}


def test_the_fifth_session_of_one_goes_after_the_first_of_another() -> None:
    # Ana pide 8 y Pablo 1; Xavi solo puede ser lead 5 veces. Pablo recoge su única
    # sesión y las otras 4 son de Ana.
    requests = [
        request("ana", range(40, 64), closer_max=8, lead_max=0),
        request("pablo", range(40, 64), closer_max=1, lead_max=0),
        request("xavi", range(40, 55), closer_max=0, lead_max=5),
    ]
    chosen = match(requests)
    assert closers(chosen) == {"ana": 4, "pablo": 1}


def test_a_tie_goes_to_whoever_asked_for_more() -> None:
    # Con una sola sesión y los dos sin ninguna, se la lleva quien pidió 8 y no quien pidió 1.
    requests = [
        request("ana", range(40, 64), closer_max=8, lead_max=0),
        request("pablo", range(40, 64), closer_max=1, lead_max=0),
        request("xavi", range(40, 43), closer_max=0, lead_max=1),
    ]
    assert closers(match(requests)) == {"ana": 1}


def test_the_past_comes_before_who_asked_for_more() -> None:
    # Mismo empate, pero Ana (la que pidió 8) lo pasó muy bien y Pablo muy mal: va Pablo.
    requests = [
        request("ana", range(40, 64), closer_max=8, lead_max=0),
        request("pablo", range(40, 64), closer_max=1, lead_max=0),
        request("xavi", range(40, 43), closer_max=0, lead_max=1),
    ]
    chosen = match(requests, past_satisfaction={"ana": 0.9, "pablo": 0.1})
    assert closers(chosen) == {"pablo": 1}


def test_the_past_never_lets_anyone_skip_a_step() -> None:
    # Ana tiene un pasado malísimo (0,0), pero Pablo aún no tiene ninguna sesión: con 2
    # sesiones posibles, cada uno recibe la primera en lugar de dar las 2 a Ana.
    requests = [
        request("ana", range(40, 46), closer_max=2, lead_max=0),
        request("pablo", range(40, 46), closer_max=2, lead_max=0),
        request("xavi", range(40, 46), closer_max=0, lead_max=2),
    ]
    chosen = match(requests, past_satisfaction={"ana": 0.0, "pablo": 1.0})
    assert closers(chosen) == {"ana": 1, "pablo": 1}


def test_past_satisfaction_must_be_between_zero_and_one() -> None:
    with pytest.raises(ValueError):
        match(two_closers_one_lead(), past_satisfaction={"ana": 1.5})
    with pytest.raises(ValueError):
        match(two_closers_one_lead(), past_satisfaction={"ana": -0.1})


def test_same_problem_gives_the_same_result_with_equity() -> None:
    requests = [request(name, range(40, 52), closer_max=2, lead_max=2) for name in "abcd"]
    past = {"a": 0.2, "b": 0.8}
    results = [match(requests, past_satisfaction=past) for _ in range(3)]
    assert all(result == results[0] for result in results)
