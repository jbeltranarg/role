"""Tests del emparejamiento completo: candidatas + modelo + objetivo.

Cuando hay varias soluciones igual de buenas, los tests comprueban cuántas sesiones
salen y que se cumplan las reglas, no cuáles son exactamente.
"""

from collections import defaultdict

from engine.candidates import candidate_sessions
from engine.model import solve_matching
from engine.models import Session, WeeklyRequest
from engine.session_limits import SessionLimits, resolve_limits


def request(user_id: str, slots: range, closer_max: int, lead_max: int) -> WeeklyRequest:
    return WeeklyRequest(
        user_id=user_id,
        availability=frozenset(slots),
        closer_max=closer_max,
        lead_max=lead_max,
        observer_max=0,
        wants_observer=False,
    )


def match(requests: list[WeeklyRequest]) -> tuple[list[Session], dict[str, SessionLimits]]:
    """Calcula el emparejamiento suponiendo que todos tienen monedas de sobra."""
    limits = {r.user_id: resolve_limits(r, coins=10) for r in requests}
    return solve_matching(candidate_sessions(requests, limits), limits), limits


def assert_valid(chosen: list[Session], limits: dict[str, SessionLimits]) -> None:
    """Comprueba que nadie se solapa y que se respetan los límites por rol."""
    occupied: dict[str, list[int]] = defaultdict(list)
    closer_count: dict[str, int] = defaultdict(int)
    lead_count: dict[str, int] = defaultdict(int)
    for session in chosen:
        closer_count[session.closer_id] += 1
        lead_count[session.lead_id] += 1
        for user in (session.closer_id, session.lead_id):
            occupied[user].extend(range(session.start, session.start + 3))
    for slots in occupied.values():
        assert len(slots) == len(set(slots)), "una persona está en dos sesiones a la vez"
    for user, count in closer_count.items():
        assert count <= limits[user].closer
    for user, count in lead_count.items():
        assert count <= limits[user].lead


def test_two_users_fit_two_sessions_back_to_back() -> None:
    # 6 casillas libres (40..45): caben dos sesiones seguidas, una en cada sentido.
    ana = request("ana", range(40, 46), closer_max=1, lead_max=1)
    luis = request("luis", range(40, 46), closer_max=1, lead_max=1)
    chosen, limits = match([ana, luis])
    assert len(chosen) == 2
    assert_valid(chosen, limits)


def test_user_that_can_only_be_closer() -> None:
    ana = request("ana", range(40, 46), closer_max=1, lead_max=1)
    luis = request("luis", range(43, 46), closer_max=1, lead_max=0)
    chosen, limits = match([ana, luis])
    assert chosen == [Session("luis", "ana", 43)]
    assert_valid(chosen, limits)


def test_no_common_time_gives_no_sessions() -> None:
    ana = request("ana", range(40, 43), closer_max=1, lead_max=0)
    luis = request("luis", range(100, 103), closer_max=0, lead_max=1)
    chosen, _ = match([ana, luis])
    assert chosen == []


def test_scarcity_of_leads_limits_the_total() -> None:
    # Tres closers para un solo lead que solo quiere 1 sesión: máximo 1.
    closers = [request(name, range(40, 43), closer_max=1, lead_max=0) for name in "abc"]
    lead = request("x", range(40, 43), closer_max=0, lead_max=1)
    chosen, limits = match([*closers, lead])
    assert len(chosen) == 1
    assert_valid(chosen, limits)


def test_solver_places_sessions_without_overlapping() -> None:
    # Ana es lead dos veces (6 casillas libres); Luis y Marta, closers una vez cada uno.
    # Hay muchos inicios posibles, pero solo caben 2 sesiones sin pisarse (p. ej. 40 y 43).
    ana = request("ana", range(40, 46), closer_max=0, lead_max=2)
    luis = request("luis", range(40, 46), closer_max=1, lead_max=0)
    marta = request("marta", range(40, 46), closer_max=1, lead_max=0)
    chosen, limits = match([ana, luis, marta])
    assert len(chosen) == 2
    assert {s.closer_id for s in chosen} == {"luis", "marta"}
    assert_valid(chosen, limits)


def test_same_problem_gives_the_same_result() -> None:
    # Muchos empates posibles: aun así, el resultado debe repetirse.
    requests = [request(name, range(40, 52), closer_max=2, lead_max=2) for name in "abcd"]
    limits = {r.user_id: resolve_limits(r, coins=10) for r in requests}
    candidates = candidate_sessions(requests, limits)
    results = [solve_matching(candidates, limits) for _ in range(5)]
    assert all(result == results[0] for result in results)


def test_no_candidates_gives_empty_result() -> None:
    assert solve_matching([], {}) == []
