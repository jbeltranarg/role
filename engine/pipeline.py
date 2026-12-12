"""La ronda de emparejamiento completa: de las peticiones al calendario."""

from collections import Counter
from collections.abc import Iterable, Mapping, Sequence

from engine.candidates import candidate_sessions
from engine.model import solve_matching
from engine.models import (
    CalendarEntry,
    PastMeeting,
    Role,
    ScheduledSession,
    User,
    WeeklyRequest,
)
from engine.observers import assign_observers
from engine.session_limits import resolve_limits


def run_round(
    users: Sequence[User],
    requests: Sequence[WeeklyRequest],
    history: Iterable[PastMeeting] = (),
    past_satisfaction: Mapping[str, float] | None = None,
    seed: int = 0,
) -> list[ScheduledSession]:
    """Ejecuta la ronda semanal y devuelve todas las sesiones, con su observador.

    Pasos:
    1. Comprobar que los datos cuadran (cada petición es de un usuario que existe).
    2. Resolver los límites de cada petición según el saldo de su usuario.
    3. Generar las sesiones candidatas.
    4. Emparejar (máximo de sesiones, equidad y rotación).
    5. Asignar observadores con el tiempo sobrante.

    Los usuarios sin petición esta semana simplemente no participan. Las sesiones salen
    ordenadas por casilla de inicio. El resultado es repetible (ver `solve_matching`).
    """
    user_ids = [user.id for user in users]
    _fail_on_duplicates(user_ids, "usuarios")
    _fail_on_duplicates([request.user_id for request in requests], "peticiones")

    coins = {user.id: user.coins for user in users}
    for request in requests:
        if request.user_id not in coins:
            raise ValueError(f"la petición es de un usuario desconocido: {request.user_id}")

    limits = {request.user_id: resolve_limits(request, coins[request.user_id]) for request in requests}
    candidates = candidate_sessions(requests, limits)
    chosen = solve_matching(candidates, limits, history, past_satisfaction, seed)
    chosen.sort(key=lambda session: (session.start, session.closer_id, session.lead_id))
    return assign_observers(chosen, requests, limits, seed)


def calendar_for(schedule: Sequence[ScheduledSession], user_id: str) -> list[CalendarEntry]:
    """Saca de la lista de sesiones el calendario de una persona, ordenado por hora.

    Una persona puede salir como closer, como lead o como observador. El lead no ve al
    observador, y el observador solo ve al closer.
    """
    entries: list[CalendarEntry] = []
    for item in schedule:
        session = item.session
        if session.closer_id == user_id:
            entries.append(CalendarEntry(session.start, Role.CLOSER, session.lead_id, item.observer_id))
        elif session.lead_id == user_id:
            entries.append(CalendarEntry(session.start, Role.LEAD, session.closer_id))
        elif item.observer_id == user_id:
            entries.append(CalendarEntry(session.start, Role.OBSERVER, session.closer_id))
    return sorted(entries, key=lambda entry: entry.start)


def _fail_on_duplicates(ids: Sequence[str], what: str) -> None:
    repeated = sorted(name for name, count in Counter(ids).items() if count > 1)
    if repeated:
        raise ValueError(f"hay {what} repetidos: {', '.join(repeated)}")
