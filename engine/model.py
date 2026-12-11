"""Modelo CP-SAT del motor (etapa 1: parejas)."""

from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

from ortools.sat.python import cp_model

from engine.availability import SLOTS_PER_SESSION
from engine.models import PastMeeting, Session
from engine.rotation import ROTATION_SCALE, pair_key, rotation_weights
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
    La rotación se optimiza después, en una segunda pasada (ver `solve_matching`).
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


def rotation_penalty(
    matching: MatchingModel,
    weights: Mapping[frozenset[str], int],
) -> cp_model.LinearExpr:
    """Crea la expresión de penalización por repetir pareja (especificación, sección 13).

    Para cada pareja de personas (da igual el rol) se cuenta cuántas sesiones tiene
    esta semana. Su coste es:
    - su peso del historial (`weights`) por cada sesión de esta semana, y
    - `ROTATION_SCALE` por cada sesión a partir de la segunda (repetir en la misma semana).

    Añade al modelo las variables auxiliares que hacen falta. Quien minimice esta
    expresión evita repetir parejas siempre que pueda.
    """
    model = matching.model

    variables_by_pair: dict[frozenset[str], list[cp_model.IntVar]] = defaultdict(list)
    for session, variable in zip(matching.sessions, matching.variables):
        variables_by_pair[pair_key(session.closer_id, session.lead_id)].append(variable)

    terms: list[cp_model.LinearExprT] = []
    for pair, pair_variables in variables_by_pair.items():
        sessions_this_week = sum(pair_variables)

        history_weight = weights.get(pair, 0)
        if history_weight > 0:
            terms.append(history_weight * sessions_this_week)

        if len(pair_variables) > 1:
            # repeats >= sesiones - 1. Como se minimiza, repeats acaba valiendo
            # exactamente max(0, sesiones - 1).
            name = "_".join(sorted(pair))
            repeats = model.new_int_var(0, len(pair_variables) - 1, f"repeats_{name}")
            model.add(repeats >= sessions_this_week - 1)
            terms.append(ROTATION_SCALE * repeats)

    return cp_model.LinearExpr.sum(terms)


def _new_solver(seed: int) -> cp_model.CpSolver:
    """Solver repetible: un solo hilo (sin azar por el reparto de hilos) y semilla fija."""
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.random_seed = seed
    return solver


def _solve(matching: MatchingModel, seed: int) -> list[Session]:
    """Resuelve el modelo y devuelve las sesiones cuya variable vale 1."""
    solver = _new_solver(seed)
    status = solver.solve(matching.model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        # No debería pasar: no hacer ninguna sesión siempre es una solución válida.
        raise RuntimeError(f"el solver no encontró solución (estado {status})")
    return [
        session
        for session, variable in zip(matching.sessions, matching.variables)
        if solver.value(variable) == 1
    ]


def solve_matching(
    sessions: Sequence[Session],
    limits: Mapping[str, SessionLimits],
    history: Iterable[PastMeeting] = (),
    seed: int = 0,
) -> list[Session]:
    """Resuelve el emparejamiento en dos pasadas y devuelve las sesiones elegidas.

    1. Primera pasada: el máximo número de sesiones posible, `N`.
    2. Segunda pasada: entre las soluciones con al menos `N` sesiones, la que menos
       penaliza repetir pareja. La rotación nunca quita sesiones.

    El resultado es repetible: con un solo hilo de cálculo y una semilla fija, el mismo
    problema da siempre la misma solución, aunque haya varias igual de buenas.
    """
    if not sessions:
        return []

    best_count = len(_solve(build_model(sessions, limits), seed))

    second = build_model(sessions, limits)
    penalty = rotation_penalty(second, rotation_weights(history))
    second.model.add(sum(second.variables) >= best_count)
    second.model.minimize(penalty)  # sustituye al objetivo de la primera pasada
    return _solve(second, seed)
