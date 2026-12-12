"""Tests de la ronda completa (run_round) y de los calendarios (calendar_for)."""

import pytest

from engine.models import (
    CalendarEntry,
    PastMeeting,
    Role,
    ScheduledSession,
    Session,
    User,
    WeeklyRequest,
)
from engine.pipeline import calendar_for, run_round


def req(
    user_id: str,
    slots: range,
    closer_max: int | None = 0,
    lead_max: int | None = 0,
    observer_max: int | None = 0,
    wants_observer: bool = False,
) -> WeeklyRequest:
    return WeeklyRequest(
        user_id=user_id,
        availability=frozenset(slots),
        closer_max=closer_max,
        lead_max=lead_max,
        observer_max=observer_max,
        wants_observer=wants_observer,
    )


def users(*names: str, coins: int = 10) -> list[User]:
    return [User(id=name, coins=coins) for name in names]


def small_group() -> list[WeeklyRequest]:
    """Ana quiere 1 sesión como closer con observador; Luis, 1 como lead; Marta observa."""
    return [
        req("ana", range(40, 43), closer_max=1, wants_observer=True),
        req("luis", range(40, 43), lead_max=1),
        req("marta", range(40, 43), observer_max=1),
    ]


def test_full_round_for_a_small_group() -> None:
    schedule = run_round(users("ana", "luis", "marta"), small_group())
    assert schedule == [ScheduledSession(Session("ana", "luis", 40), "marta")]


def test_calendars_of_each_person_in_the_round() -> None:
    schedule = run_round(users("ana", "luis", "marta"), small_group())
    # El closer ve a su lead y al observador; el lead no ve al observador;
    # el observador solo ve al closer.
    assert calendar_for(schedule, "ana") == [CalendarEntry(40, Role.CLOSER, "luis", "marta")]
    assert calendar_for(schedule, "luis") == [CalendarEntry(40, Role.LEAD, "ana", None)]
    assert calendar_for(schedule, "marta") == [CalendarEntry(40, Role.OBSERVER, "ana", None)]


def test_a_user_without_sessions_has_an_empty_calendar() -> None:
    schedule = run_round(users("ana", "luis", "marta"), small_group())
    assert calendar_for(schedule, "pol") == []


def test_the_balance_limits_the_sessions_as_closer() -> None:
    # Ana quiere ser closer pero no tiene monedas.
    people = [User("ana", coins=0), User("luis", coins=10), User("marta", coins=10)]
    assert run_round(people, small_group()) == []


def test_max_possible_is_split_using_the_balance() -> None:
    # Ana y Luis piden "las máximas" con 6 casillas libres (T = 2): 1 como closer y 1 como lead.
    requests = [
        req("ana", range(40, 46), closer_max=None, lead_max=None),
        req("luis", range(40, 46), closer_max=None, lead_max=None),
    ]
    schedule = run_round(users("ana", "luis"), requests)
    sessions = [item.session for item in schedule]
    assert len(sessions) == 2
    assert {s.closer_id for s in sessions} == {"ana", "luis"}
    assert {s.lead_id for s in sessions} == {"ana", "luis"}


def test_the_history_is_used_to_rotate() -> None:
    # Ana puede hacer 1 sesión; Luis y Marta pueden ser lead. Ana y Luis se vieron.
    requests = [
        req("ana", range(40, 43), closer_max=1),
        req("luis", range(40, 43), lead_max=1),
        req("marta", range(40, 43), lead_max=1),
    ]
    schedule = run_round(
        users("ana", "luis", "marta"), requests, history=[PastMeeting("ana", "luis", 1)]
    )
    assert [item.session for item in schedule] == [Session("ana", "marta", 40)]


def test_the_past_satisfaction_is_used_for_ties() -> None:
    requests = [
        req("ana", range(40, 43), closer_max=1),
        req("pablo", range(40, 43), closer_max=1),
        req("xavi", range(40, 43), lead_max=1),
    ]
    schedule = run_round(
        users("ana", "pablo", "xavi"), requests, past_satisfaction={"ana": 0.9, "pablo": 0.1}
    )
    assert [item.session for item in schedule] == [Session("pablo", "xavi", 40)]


def test_sessions_come_out_sorted_by_start() -> None:
    # Ana y Luis hacen dos sesiones seguidas, una en cada sentido.
    requests = [
        req("ana", range(40, 46), closer_max=1, lead_max=1),
        req("luis", range(40, 46), closer_max=1, lead_max=1),
    ]
    schedule = run_round(users("ana", "luis"), requests)
    starts = [item.session.start for item in schedule]
    assert len(starts) == 2
    assert starts == sorted(starts)


def test_a_person_with_several_roles_gets_one_sorted_calendar() -> None:
    schedule = [
        ScheduledSession(Session("ana", "luis", 43)),
        ScheduledSession(Session("marta", "ana", 40), observer_id="pol"),
    ]
    assert calendar_for(schedule, "ana") == [
        CalendarEntry(40, Role.LEAD, "marta", None),
        CalendarEntry(43, Role.CLOSER, "luis", None),
    ]
    assert calendar_for(schedule, "pol") == [CalendarEntry(40, Role.OBSERVER, "marta", None)]


def test_no_requests_give_an_empty_round() -> None:
    assert run_round(users("ana", "luis"), []) == []


def test_a_request_from_an_unknown_user_is_rejected() -> None:
    with pytest.raises(ValueError, match="desconocido"):
        run_round(users("ana"), [req("luis", range(40, 43), closer_max=1)])


def test_repeated_users_are_rejected() -> None:
    with pytest.raises(ValueError, match="usuarios repetidos"):
        run_round(users("ana", "ana"), [])


def test_repeated_requests_are_rejected() -> None:
    requests = [req("ana", range(40, 43), closer_max=1), req("ana", range(40, 43), lead_max=1)]
    with pytest.raises(ValueError, match="peticiones repetidos"):
        run_round(users("ana"), requests)


def test_the_round_is_repeatable() -> None:
    requests = [req(name, range(40, 52), closer_max=2, lead_max=2) for name in "abcd"]
    results = [run_round(users("a", "b", "c", "d"), requests) for _ in range(3)]
    assert all(result == results[0] for result in results)
