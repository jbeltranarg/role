"""Etapa 2 del motor: asignación de observadores a las sesiones ya decididas."""

from collections import defaultdict
from collections.abc import Mapping, Sequence

from ortools.sat.python import cp_model

from engine.availability import SLOTS_PER_SESSION, possible_starts
from engine.model import new_solver
from engine.models import ScheduledSession, Session, WeeklyRequest
from engine.session_limits import SessionLimits


def _session_slots(session: Session) -> range:
    return range(session.start, session.start + SLOTS_PER_SESSION)


def _observer_candidates(
    sessions: Sequence[Session],
    requests: Sequence[WeeklyRequest],
    limits: Mapping[str, SessionLimits],
) -> list[tuple[str, int]]:
    """Parejas (observador, índice de sesión) que podrían darse.

    Un usuario puede observar una sesión si:
    - el closer de esa sesión pidió observador,
    - no es el closer ni el lead de esa sesión,
    - su límite de sesiones como observador es mayor que 0,
    - la sesión cabe entera en su disponibilidad,
    - y no tiene ya otra sesión (como closer o lead, de la etapa 1) que se solape.
    """
    request_by_user = {request.user_id: request for request in requests}
    starts = {user: possible_starts(request.availability) for user, request in request_by_user.items()}

    busy: dict[str, set[int]] = defaultdict(set)  # casillas ocupadas por la etapa 1
    for session in sessions:
        busy[session.closer_id].update(_session_slots(session))
        busy[session.lead_id].update(_session_slots(session))

    candidates: list[tuple[str, int]] = []
    for index, session in enumerate(sessions):
        if not request_by_user[session.closer_id].wants_observer:
            continue
        slots = set(_session_slots(session))
        for user in request_by_user:
            if user in (session.closer_id, session.lead_id):
                continue
            if limits[user].observer == 0 or session.start not in starts[user]:
                continue
            if busy[user] & slots:
                continue
            candidates.append((user, index))
    return candidates


def _build_observer_model(
    sessions: Sequence[Session],
    candidates: Sequence[tuple[str, int]],
    limits: Mapping[str, SessionLimits],
) -> tuple[cp_model.CpModel, list[cp_model.IntVar], dict[str, list[cp_model.IntVar]]]:
    """Variables y[o, s] y restricciones. Devuelve el modelo, las variables y las de cada observador."""
    model = cp_model.CpModel()
    variables = [model.new_bool_var(f"y_{user}_{index}") for user, index in candidates]

    by_session: dict[int, list[cp_model.IntVar]] = defaultdict(list)
    by_observer: dict[str, list[cp_model.IntVar]] = defaultdict(list)
    by_observer_slot: dict[tuple[str, int], list[cp_model.IntVar]] = defaultdict(list)
    for (user, index), variable in zip(candidates, variables):
        by_session[index].append(variable)
        by_observer[user].append(variable)
        for slot in _session_slots(sessions[index]):
            by_observer_slot[(user, slot)].append(variable)

    # Máximo 1 observador por sesión, y nadie observa dos sesiones que se solapen.
    for group in (*by_session.values(), *by_observer_slot.values()):
        if len(group) > 1:
            model.add_at_most_one(group)

    # Cada observador respeta su límite de sesiones como observador.
    for user, user_variables in by_observer.items():
        model.add(sum(user_variables) <= limits[user].observer)

    return model, variables, by_observer


def _chosen(solver: cp_model.CpSolver, variables: Sequence[cp_model.IntVar]) -> list[int]:
    return [i for i, variable in enumerate(variables) if solver.value(variable) == 1]


def assign_observers(
    sessions: Sequence[Session],
    requests: Sequence[WeeklyRequest],
    limits: Mapping[str, SessionLimits],
    seed: int = 0,
) -> list[ScheduledSession]:
    """Asigna observadores a las sesiones que lo piden, con el tiempo que sobra.

    Dos pasadas, por orden de prioridad:
    1. El máximo número de observadores asignados.
    2. Entre esas soluciones, la que reparte mejor la carga: minimiza el mayor número
       de sesiones que observa una misma persona (con 5 sesiones y 5 observadores
       disponibles, cada uno observa una).

    Devuelve las sesiones en el mismo orden, cada una con su observador o `None`.
    """
    candidates = _observer_candidates(sessions, requests, limits)
    observers: dict[int, str] = {}

    if candidates:
        # Pasada 1: máximo de observadores.
        model, variables, _ = _build_observer_model(sessions, candidates, limits)
        model.maximize(sum(variables))
        solver = new_solver(seed)
        solver.solve(model)
        best_count = len(_chosen(solver, variables))

        # Pasada 2: con al menos esos observadores, repartir la carga.
        model, variables, by_observer = _build_observer_model(sessions, candidates, limits)
        model.add(sum(variables) >= best_count)
        max_load = model.new_int_var(0, len(sessions), "max_load")
        for user_variables in by_observer.values():
            model.add(sum(user_variables) <= max_load)
        model.minimize(max_load)
        solver = new_solver(seed)
        status = solver.solve(model)
        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            raise RuntimeError(f"el solver no encontró solución (estado {status})")
        for i in _chosen(solver, variables):
            user, index = candidates[i]
            observers[index] = user

    return [
        ScheduledSession(session=session, observer_id=observers.get(index))
        for index, session in enumerate(sessions)
    ]
