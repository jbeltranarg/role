"""Modelo CP-SAT del motor (etapa 1: parejas). Por ahora solo variables y restricciones."""

from collections import defaultdict
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from ortools.sat.python import cp_model

from engine.availability import SLOTS_PER_SESSION
from engine.models import Session
from engine.session_limits import SessionLimits


@dataclass(frozen=True)
class MatchingModel:
    """El modelo de OR-Tools junto con sus variables.

    `variables[i]` es la variable 0/1 de `sessions[i]`: vale 1 si esa sesión se hace.
    """

    model: cp_model.CpModel
    sessions: list[Session]
    variables: list[cp_model.IntVar]


def build_model(
    sessions: Sequence[Session],
    limits: Mapping[str, SessionLimits],
) -> MatchingModel:
    """Crea el modelo: una variable por sesión candidata y las restricciones.

    Restricciones:
    1. Nadie está en dos sesiones que se solapen, en cualquier rol.
    2. Las sesiones de cada usuario como closer no superan `limits[user].closer`.
    3. Las sesiones de cada usuario como lead no superan `limits[user].lead`.

    Objetivo: maximizar el número total de sesiones. Cada sesión tiene un closer y un
    lead, así que esto cubre a la vez las sesiones pedidas como closer y como lead.
    La rotación y la equidad se añadirán más adelante.
    """
    model = cp_model.CpModel()
    variables = [
        model.new_bool_var(f"x_{s.closer_id}_{s.lead_id}_{s.start}") for s in sessions
    ]

    # Qué variables afectan a cada (usuario, casilla), y a cada usuario por rol.
    occupancy: dict[tuple[str, int], list[cp_model.IntVar]] = defaultdict(list)
    as_closer: dict[str, list[cp_model.IntVar]] = defaultdict(list)
    as_lead: dict[str, list[cp_model.IntVar]] = defaultdict(list)

    for session, variable in zip(sessions, variables):
        if session.closer_id == session.lead_id:
            raise ValueError(f"un usuario no puede ser closer y lead a la vez: {session}")
        as_closer[session.closer_id].append(variable)
        as_lead[session.lead_id].append(variable)
        for slot in range(session.start, session.start + SLOTS_PER_SESSION):
            occupancy[(session.closer_id, slot)].append(variable)
            occupancy[(session.lead_id, slot)].append(variable)

    # 1. En cada casilla, cada usuario está en como máximo una sesión.
    for variables_in_slot in occupancy.values():
        if len(variables_in_slot) > 1:
            model.add_at_most_one(variables_in_slot)

    # 2 y 3. Límites de sesiones por rol.
    for user_id, user_variables in as_closer.items():
        model.add(sum(user_variables) <= limits[user_id].closer)
    for user_id, user_variables in as_lead.items():
        model.add(sum(user_variables) <= limits[user_id].lead)

    model.maximize(sum(variables))

    return MatchingModel(model=model, sessions=list(sessions), variables=variables)


def solve_matching(
    sessions: Sequence[Session],
    limits: Mapping[str, SessionLimits],
    seed: int = 0,
) -> list[Session]:
    """Resuelve el modelo y devuelve las sesiones elegidas.

    El resultado es repetible: con un solo hilo de cálculo y una semilla fija, el mismo
    problema da siempre la misma solución, aunque haya varias igual de buenas.
    """
    if not sessions:
        return []

    matching = build_model(sessions, limits)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1  # un solo hilo: sin azar por el reparto de hilos
    solver.parameters.random_seed = seed  # semilla fija: mismas decisiones en los empates
    status = solver.solve(matching.model)

    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        # No debería pasar: no hacer ninguna sesión siempre es una solución válida.
        raise RuntimeError(f"el solver no encontró solución (estado {status})")

    return [
        session
        for session, variable in zip(matching.sessions, matching.variables)
        if solver.value(variable) == 1
    ]
