"""Tests de las restricciones del modelo CP-SAT.

Como todavía no hay objetivo, se prueba forzando que ciertas sesiones se hagan y
comprobando si el solver las acepta (FEASIBLE/OPTIMAL) o las rechaza (INFEASIBLE).
Las sesiones duran 3 casillas: una que empieza en 40 ocupa 40, 41 y 42.
"""

import pytest
from ortools.sat.python import cp_model

from engine.model import build_model
from engine.models import Session
from engine.session_limits import SessionLimits

# Límites holgados: no molestan en los tests que no hablan de límites.
PLENTY = SessionLimits(closer=5, lead=5, observer=0)


def solve_forcing(
    sessions: list[Session],
    forced: list[int],
    limits: dict[str, SessionLimits] | None = None,
) -> int:
    """Construye el modelo, obliga a que se hagan las sesiones `forced` y resuelve."""
    if limits is None:
        users = {s.closer_id for s in sessions} | {s.lead_id for s in sessions}
        limits = {user: PLENTY for user in users}
    matching = build_model(sessions, limits)
    for index in forced:
        matching.model.add(matching.variables[index] == 1)
    return cp_model.CpSolver().solve(matching.model)


def is_feasible(status: int) -> bool:
    return status in (cp_model.OPTIMAL, cp_model.FEASIBLE)


def test_one_variable_per_session_in_the_same_order() -> None:
    sessions = [Session("ana", "luis", 40), Session("luis", "ana", 50)]
    matching = build_model(sessions, {"ana": PLENTY, "luis": PLENTY})
    assert matching.sessions == sessions
    assert len(matching.variables) == 2


def test_a_single_session_is_feasible() -> None:
    sessions = [Session("ana", "luis", 40)]
    assert is_feasible(solve_forcing(sessions, [0]))


def test_overlapping_sessions_of_the_same_user_are_infeasible() -> None:
    # Ana es closer en dos sesiones que comparten la casilla 42.
    sessions = [Session("ana", "luis", 40), Session("ana", "marta", 42)]
    assert solve_forcing(sessions, [0, 1]) == cp_model.INFEASIBLE


def test_back_to_back_sessions_do_not_overlap() -> None:
    # 40..42 y 43..45: una empieza justo cuando acaba la otra.
    sessions = [Session("ana", "luis", 40), Session("ana", "marta", 43)]
    assert is_feasible(solve_forcing(sessions, [0, 1]))


def test_overlap_counts_across_roles() -> None:
    # Ana es closer (40..42) y lead (41..43): se solapan aunque sean roles distintos.
    sessions = [Session("ana", "luis", 40), Session("marta", "ana", 41)]
    assert solve_forcing(sessions, [0, 1]) == cp_model.INFEASIBLE


def test_overlapping_sessions_of_different_people_are_feasible() -> None:
    # Misma hora, pero ninguna persona está en las dos sesiones.
    sessions = [Session("ana", "luis", 40), Session("marta", "pablo", 40)]
    assert is_feasible(solve_forcing(sessions, [0, 1]))


def test_closer_limit_is_respected() -> None:
    sessions = [Session("ana", "luis", 40), Session("ana", "marta", 43)]
    limits = {
        "ana": SessionLimits(closer=1, lead=5, observer=0),
        "luis": PLENTY,
        "marta": PLENTY,
    }
    assert solve_forcing(sessions, [0], limits) != cp_model.INFEASIBLE
    assert solve_forcing(sessions, [0, 1], limits) == cp_model.INFEASIBLE


def test_closer_limit_allows_up_to_the_limit() -> None:
    sessions = [Session("ana", "luis", 40), Session("ana", "marta", 43)]
    limits = {
        "ana": SessionLimits(closer=2, lead=5, observer=0),
        "luis": PLENTY,
        "marta": PLENTY,
    }
    assert is_feasible(solve_forcing(sessions, [0, 1], limits))


def test_lead_limit_is_respected() -> None:
    sessions = [Session("ana", "luis", 40), Session("marta", "luis", 43)]
    limits = {
        "ana": PLENTY,
        "marta": PLENTY,
        "luis": SessionLimits(closer=5, lead=1, observer=0),
    }
    assert is_feasible(solve_forcing(sessions, [0], limits))
    assert solve_forcing(sessions, [0, 1], limits) == cp_model.INFEASIBLE


def test_limits_are_per_role() -> None:
    # Luis tiene límite de lead 1 y de closer 1: puede hacer una sesión de cada rol.
    sessions = [Session("ana", "luis", 40), Session("luis", "marta", 43)]
    limits = {
        "ana": PLENTY,
        "marta": PLENTY,
        "luis": SessionLimits(closer=1, lead=1, observer=0),
    }
    assert is_feasible(solve_forcing(sessions, [0, 1], limits))


def test_user_cannot_be_closer_and_lead_of_the_same_session() -> None:
    with pytest.raises(ValueError):
        build_model([Session("ana", "ana", 40)], {"ana": PLENTY})
