"""Tests de la etapa 2: asignación de observadores (sesiones de 3 casillas)."""

from collections import Counter

from engine.models import ScheduledSession, Session, WeeklyRequest
from engine.observers import assign_observers
from engine.session_limits import resolve_limits


def req(
    user_id: str,
    slots: range,
    wants_observer: bool = False,
    observer_max: int = 0,
) -> WeeklyRequest:
    """Petición sin sesiones propias (la etapa 1 ya está decidida en estos tests)."""
    return WeeklyRequest(
        user_id=user_id,
        availability=frozenset(slots),
        closer_max=0,
        lead_max=0,
        observer_max=observer_max,
        wants_observer=wants_observer,
    )


def run(sessions: list[Session], requests: list[WeeklyRequest]) -> list[ScheduledSession]:
    limits = {r.user_id: resolve_limits(r, coins=10) for r in requests}
    return assign_observers(sessions, requests, limits)


def observers_of(result: list[ScheduledSession]) -> list[str | None]:
    return [item.observer_id for item in result]


def test_no_sessions_gives_empty_result() -> None:
    assert run([], [req("ana", range(40, 43))]) == []


def test_a_free_user_observes_a_session_that_asks_for_it() -> None:
    sessions = [Session("ana", "luis", 40)]
    requests = [
        req("ana", range(40, 43), wants_observer=True),
        req("luis", range(40, 43)),
        req("marta", range(40, 43), observer_max=1),
    ]
    assert run(sessions, requests) == [ScheduledSession(sessions[0], "marta")]


def test_session_whose_closer_does_not_ask_has_no_observer() -> None:
    sessions = [Session("ana", "luis", 40)]
    requests = [
        req("ana", range(40, 43), wants_observer=False),
        req("luis", range(40, 43)),
        req("marta", range(40, 43), observer_max=1),
    ]
    assert observers_of(run(sessions, requests)) == [None]


def test_observer_must_be_free_during_the_whole_session() -> None:
    sessions = [Session("ana", "luis", 40)]
    requests = [
        req("ana", range(40, 43), wants_observer=True),
        req("luis", range(40, 43)),
        req("marta", range(40, 42), observer_max=1),  # le falta la casilla 42
    ]
    assert observers_of(run(sessions, requests)) == [None]


def test_observer_cannot_have_another_session_at_the_same_time() -> None:
    # Marta es lead de otra sesión (41..43) que se solapa con la de Ana (40..42).
    sessions = [Session("ana", "luis", 40), Session("pablo", "marta", 41)]
    requests = [
        req("ana", range(40, 44), wants_observer=True),
        req("luis", range(40, 44)),
        req("pablo", range(40, 44)),
        req("marta", range(40, 44), observer_max=1),
    ]
    assert observers_of(run(sessions, requests)) == [None, None]


def test_closer_and_lead_cannot_observe_their_own_session() -> None:
    sessions = [Session("ana", "luis", 40)]
    requests = [
        req("ana", range(40, 43), wants_observer=True, observer_max=1),
        req("luis", range(40, 43), observer_max=1),
    ]
    assert observers_of(run(sessions, requests)) == [None]


def test_user_with_observer_limit_zero_never_observes() -> None:
    sessions = [Session("ana", "luis", 40)]
    requests = [
        req("ana", range(40, 43), wants_observer=True),
        req("luis", range(40, 43)),
        req("marta", range(40, 43), observer_max=0),
    ]
    assert observers_of(run(sessions, requests)) == [None]


def test_observer_limit_caps_the_sessions_observed() -> None:
    # Dos sesiones seguidas; Marta puede observar 1 y es la única disponible.
    sessions = [Session("ana", "luis", 40), Session("ana", "luis", 43)]
    requests = [
        req("ana", range(40, 46), wants_observer=True),
        req("luis", range(40, 46)),
        req("marta", range(40, 46), observer_max=1),
    ]
    assert observers_of(run(sessions, requests)).count("marta") == 1


def test_only_one_observer_per_session() -> None:
    sessions = [Session("ana", "luis", 40)]
    requests = [
        req("ana", range(40, 43), wants_observer=True),
        req("luis", range(40, 43)),
        req("marta", range(40, 43), observer_max=1),
        req("pablo", range(40, 43), observer_max=1),
    ]
    assert observers_of(run(sessions, requests))[0] in ("marta", "pablo")


def test_observer_cannot_watch_two_overlapping_sessions() -> None:
    sessions = [Session("a", "b", 40), Session("c", "d", 41)]
    requests = [
        req("a", range(40, 44), wants_observer=True),
        req("b", range(40, 44)),
        req("c", range(40, 44), wants_observer=True),
        req("d", range(40, 44)),
        req("x", range(40, 44), observer_max=2),
    ]
    assert observers_of(run(sessions, requests)).count("x") == 1


def test_assignment_maximizes_the_number_of_observed_sessions() -> None:
    # X puede observar cualquiera de las dos sesiones; Y solo la primera.
    # Cada uno observa una como máximo: la única forma de observar las 2 es Y -> S1, X -> S2.
    sessions = [Session("a", "b", 40), Session("c", "d", 43)]
    requests = [
        req("a", range(40, 43), wants_observer=True),
        req("b", range(40, 43)),
        req("c", range(43, 46), wants_observer=True),
        req("d", range(43, 46)),
        req("x", range(40, 46), observer_max=1),
        req("y", range(40, 43), observer_max=1),
    ]
    assert observers_of(run(sessions, requests)) == ["y", "x"]


def test_load_is_spread_across_observers() -> None:
    # 5 sesiones seguidas de Ana y Luis; 5 observadores libres que podrían observar todas.
    # Cada uno debe observar una, no uno las 5.
    sessions = [Session("ana", "luis", start) for start in (40, 43, 46, 49, 52)]
    requests = [
        req("ana", range(40, 55), wants_observer=True),
        req("luis", range(40, 55)),
        *[req(f"o{i}", range(40, 55), observer_max=5) for i in range(5)],
    ]
    counts = Counter(observers_of(run(sessions, requests)))
    assert None not in counts
    assert sorted(counts.values()) == [1, 1, 1, 1, 1]


def test_load_is_spread_when_sessions_outnumber_observers() -> None:
    sessions = [Session("ana", "luis", start) for start in (40, 43, 46, 49)]
    requests = [
        req("ana", range(40, 52), wants_observer=True),
        req("luis", range(40, 52)),
        req("o1", range(40, 52), observer_max=4),
        req("o2", range(40, 52), observer_max=4),
    ]
    counts = Counter(observers_of(run(sessions, requests)))
    assert counts == {"o1": 2, "o2": 2}


def test_result_keeps_the_order_and_the_sessions() -> None:
    sessions = [Session("ana", "luis", 43), Session("ana", "luis", 40)]
    requests = [req("ana", range(40, 46)), req("luis", range(40, 46))]
    result = run(sessions, requests)
    assert [item.session for item in result] == sessions


def test_same_problem_gives_the_same_result() -> None:
    sessions = [Session("ana", "luis", start) for start in (40, 43, 46)]
    requests = [
        req("ana", range(40, 49), wants_observer=True),
        req("luis", range(40, 49)),
        *[req(f"o{i}", range(40, 49), observer_max=3) for i in range(3)],
    ]
    results = [run(sessions, requests) for _ in range(3)]
    assert all(result == results[0] for result in results)
