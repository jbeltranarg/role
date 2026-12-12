"""Modelo CP-SAT del motor (etapa 1: parejas)."""

from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

from ortools.sat.python import cp_model

from engine.availability import SLOTS_PER_SESSION
from engine.equity import add_equity_terms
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
    La equidad y la rotación se optimizan después (ver `solve_matching`).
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


def new_solver(seed: int) -> cp_model.CpSolver:
    """Solver repetible: un solo hilo (sin azar por el reparto de hilos) y semilla fija."""
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.random_seed = seed
    return solver


def _run(matching: MatchingModel, seed: int) -> cp_model.CpSolver:
    """Resuelve el modelo tal como está ahora y devuelve el solver con la solución."""
    solver = new_solver(seed)
    status = solver.solve(matching.model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        # No debería pasar: no hacer ninguna sesión siempre es una solución válida.
        raise RuntimeError(f"el solver no encontró solución (estado {status})")
    return solver


def _chosen(matching: MatchingModel, solver: cp_model.CpSolver) -> list[Session]:
    """Las sesiones cuya variable vale 1 en la solución del solver."""
    return [
        session
        for session, variable in zip(matching.sessions, matching.variables)
        if solver.value(variable) == 1
    ]


def solve_matching(
    sessions: Sequence[Session],
    limits: Mapping[str, SessionLimits],
    history: Iterable[PastMeeting] = (),
    past_satisfaction: Mapping[str, float] | None = None,
    seed: int = 0,
) -> list[Session]:
    """Resuelve el emparejamiento por pasadas y devuelve las sesiones elegidas.

    Por orden de prioridad (especificación, sección 13). Tras cada pasada se añade al
    modelo la regla "no empeorar lo conseguido" y se pasa al siguiente objetivo:
    1. El máximo número de sesiones.
    2. Equidad: la escalera (la primera sesión de cualquiera vale más que la segunda).
    3. Equidad, desempate 1: prioridad a quien peor lo ha pasado recientemente.
    4. Equidad, desempate 2: prioridad a quien pidió más sesiones.
    5. Rotación: minimizar la penalización por repetir pareja (`history` son las
       parejas de semanas anteriores).

    `past_satisfaction` es opcional: la satisfacción reciente de cada usuario (de 0 a 1).
    Un usuario que no aparece cuenta como 0 (usuario nuevo): tiene prioridad en los empates.

    El resultado es repetible: con un solo hilo de cálculo y una semilla fija, el mismo
    problema da siempre la misma solución, aunque haya varias igual de buenas.
    """
    past = dict(past_satisfaction or {})
    for user, value in past.items():
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"la satisfacción reciente de {user} debe estar entre 0 y 1")

    if not sessions:
        return []

    matching = build_model(sessions, limits)
    model = matching.model

    # 1. Máximo de sesiones.
    solver = _run(matching, seed)
    model.add(sum(matching.variables) >= len(_chosen(matching, solver)))

    # 2, 3 y 4. Equidad: la escalera y, después, sus dos desempates.
    equity = add_equity_terms(model, matching.sessions, matching.variables, limits, past)
    if equity is not None:
        for objective in (
            equity.stair_value,
            equity.past_priority,
            equity.requested_priority,
        ):
            model.maximize(objective)
            solver = _run(matching, seed)
            model.add(objective >= solver.value(objective))

    # 5. Rotación.
    model.minimize(rotation_penalty(matching, rotation_weights(history)))
    return _chosen(matching, _run(matching, seed))
