"""Tests de la rotación dentro del emparejamiento (segunda pasada del motor)."""

from engine.candidates import candidate_sessions
from engine.model import solve_matching
from engine.models import PastMeeting, Session, WeeklyRequest
from engine.rotation import pair_key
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


def match(requests: list[WeeklyRequest], history: list[PastMeeting]) -> list[Session]:
    limits = {r.user_id: resolve_limits(r, coins=10) for r in requests}
    return solve_matching(candidate_sessions(requests, limits), limits, history)


def pairs(chosen: list[Session]) -> set[frozenset[str]]:
    return {pair_key(s.closer_id, s.lead_id) for s in chosen}


def one_closer_two_leads() -> list[WeeklyRequest]:
    """Ana puede hacer 1 sesión como closer; Luis y Marta, 1 como lead. Hay 1 sesión."""
    return [
        request("ana", range(40, 43), closer_max=1, lead_max=0),
        request("luis", range(40, 43), closer_max=0, lead_max=1),
        request("marta", range(40, 43), closer_max=0, lead_max=1),
    ]


def test_prefers_the_pair_that_did_not_meet_last_week() -> None:
    chosen = match(one_closer_two_leads(), [PastMeeting("ana", "luis", 1)])
    assert pairs(chosen) == {pair_key("ana", "marta")}


def test_the_preference_follows_the_history_not_the_alphabet() -> None:
    chosen = match(one_closer_two_leads(), [PastMeeting("ana", "marta", 1)])
    assert pairs(chosen) == {pair_key("ana", "luis")}


def test_older_meetings_weigh_less() -> None:
    # Ana vio a Luis hace 1 semana y a Marta hace 3: repite con Marta (cuesta menos).
    history = [PastMeeting("ana", "luis", 1), PastMeeting("ana", "marta", 3)]
    assert pairs(match(one_closer_two_leads(), history)) == {pair_key("ana", "marta")}
    history = [PastMeeting("ana", "luis", 3), PastMeeting("ana", "marta", 1)]
    assert pairs(match(one_closer_two_leads(), history)) == {pair_key("ana", "luis")}


def test_the_role_does_not_matter_for_the_history() -> None:
    # Luis fue closer de Ana: sigue contando como que Ana y Luis ya se vieron.
    chosen = match(one_closer_two_leads(), [PastMeeting("luis", "ana", 1)])
    assert pairs(chosen) == {pair_key("ana", "marta")}


def test_repeats_the_pair_when_there_is_no_alternative() -> None:
    requests = [
        request("ana", range(40, 43), closer_max=1, lead_max=0),
        request("luis", range(40, 43), closer_max=0, lead_max=1),
    ]
    chosen = match(requests, [PastMeeting("ana", "luis", 1)])
    assert chosen == [Session("ana", "luis", 40)]


def test_avoids_repeating_a_pair_within_the_same_week() -> None:
    # Ana hace 2 sesiones como closer; Luis y Marta pueden ser lead dos veces cada uno.
    # Sin historial, lo mejor es una sesión con cada uno y no dos con la misma persona.
    requests = [
        request("ana", range(40, 46), closer_max=2, lead_max=0),
        request("luis", range(40, 46), closer_max=0, lead_max=2),
        request("marta", range(40, 46), closer_max=0, lead_max=2),
    ]
    chosen = match(requests, [])
    assert len(chosen) == 2
    assert {s.lead_id for s in chosen} == {"luis", "marta"}


def test_repeats_within_the_week_if_it_is_the_only_way_to_fill_sessions() -> None:
    # Solo hay un lead: para cubrir las 2 sesiones de Ana hay que repetir pareja.
    requests = [
        request("ana", range(40, 46), closer_max=2, lead_max=0),
        request("luis", range(40, 46), closer_max=0, lead_max=2),
    ]
    chosen = match(requests, [PastMeeting("ana", "luis", 1)])
    assert len(chosen) == 2


def test_rotation_never_costs_a_session() -> None:
    # Ana y Pablo (closers) con Luis y Marta (leads): caben 2 sesiones.
    # Ana-Luis y Pablo-Marta ya se vieron la semana pasada: el motor las cruza, pero
    # sigue haciendo las 2 sesiones.
    requests = [
        request("ana", range(40, 43), closer_max=1, lead_max=0),
        request("pablo", range(40, 43), closer_max=1, lead_max=0),
        request("luis", range(40, 43), closer_max=0, lead_max=1),
        request("marta", range(40, 43), closer_max=0, lead_max=1),
    ]
    history = [PastMeeting("ana", "luis", 1), PastMeeting("pablo", "marta", 1)]
    chosen = match(requests, history)
    assert len(chosen) == 2
    assert pairs(chosen) == {pair_key("ana", "marta"), pair_key("pablo", "luis")}


def test_history_of_people_outside_the_group_is_ignored() -> None:
    history = [PastMeeting("zoe", "pol", 1)]
    chosen = match(one_closer_two_leads(), history)
    assert len(chosen) == 1


def test_same_history_gives_the_same_result() -> None:
    requests = [request(name, range(40, 52), closer_max=2, lead_max=2) for name in "abcd"]
    history = [PastMeeting("a", "b", 1), PastMeeting("c", "d", 2)]
    results = [match(requests, history) for _ in range(3)]
    assert all(result == results[0] for result in results)
