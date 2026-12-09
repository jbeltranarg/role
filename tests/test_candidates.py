"""Tests de la generación de sesiones candidatas (sesiones de 3 casillas)."""

from engine.candidates import candidate_sessions
from engine.models import Session, WeeklyRequest
from engine.session_limits import resolve_limits


def make_request(
    user_id: str,
    slots: range,
    closer_max: int = 1,
    lead_max: int = 1,
) -> WeeklyRequest:
    return WeeklyRequest(
        user_id=user_id,
        availability=frozenset(slots),
        closer_max=closer_max,
        lead_max=lead_max,
        observer_max=0,
        wants_observer=False,
    )


def generate(requests: list[WeeklyRequest]) -> list[Session]:
    """Genera candidatas suponiendo que todos tienen monedas de sobra."""
    limits = {r.user_id: resolve_limits(r, coins=10) for r in requests}
    return candidate_sessions(requests, limits)


def test_two_users_with_one_common_start() -> None:
    # Ana (casillas 40..46) puede empezar en 40..44 y Luis (44..50) en 44..48:
    # solo coinciden en 44.
    ana = make_request("ana", range(40, 47))
    luis = make_request("luis", range(44, 51))
    assert set(generate([ana, luis])) == {
        Session("ana", "luis", 44),
        Session("luis", "ana", 44),
    }


def test_user_without_common_time_has_no_candidates() -> None:
    ana = make_request("ana", range(40, 47))
    luis = make_request("luis", range(44, 51))
    marta = make_request("marta", range(100, 103), closer_max=1, lead_max=0)
    sessions = generate([ana, luis, marta])
    assert all("marta" not in (s.closer_id, s.lead_id) for s in sessions)


def test_no_candidates_with_no_overlap_at_all() -> None:
    ana = make_request("ana", range(40, 47))
    marta = make_request("marta", range(100, 103), closer_max=1, lead_max=0)
    assert generate([ana, marta]) == []


def test_a_user_cannot_be_closer_and_lead_of_the_same_session() -> None:
    ana = make_request("ana", range(40, 47))
    assert generate([ana]) == []


def test_user_with_zero_closer_limit_is_never_closer() -> None:
    ana = make_request("ana", range(40, 47), closer_max=0, lead_max=2)
    luis = make_request("luis", range(44, 51))
    assert generate([ana, luis]) == [Session("luis", "ana", 44)]


def test_user_with_zero_lead_limit_is_never_lead() -> None:
    ana = make_request("ana", range(40, 47))
    luis = make_request("luis", range(44, 51), closer_max=2, lead_max=0)
    assert generate([ana, luis]) == [Session("luis", "ana", 44)]


def test_all_common_start_times_are_generated() -> None:
    # 12 casillas seguidas cada uno: pueden empezar en 40..49 (10 casillas).
    ana = make_request("ana", range(40, 52))
    luis = make_request("luis", range(40, 52))
    sessions = generate([ana, luis])
    assert len(sessions) == 20  # 10 inicios x 2 direcciones
    assert {s.start for s in sessions} == set(range(40, 50))


def test_candidates_come_out_in_a_fixed_order() -> None:
    ana = make_request("ana", range(40, 52))
    luis = make_request("luis", range(40, 52))
    sessions = generate([ana, luis])
    assert sessions == sorted(sessions, key=lambda s: (s.closer_id, s.lead_id, s.start))
