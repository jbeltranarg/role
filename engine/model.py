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

    Todavía no hay objetivo: eso se añade en el paso siguiente.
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

    return MatchingModel(model=model, sessions=list(sessions), variables=variables)
