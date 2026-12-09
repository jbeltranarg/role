"""Sesiones candidatas: todas las sesiones que el motor podría llegar a asignar."""

from collections.abc import Mapping, Sequence

from engine.availability import possible_starts
from engine.models import Session, WeeklyRequest
from engine.session_limits import SessionLimits


def candidate_sessions(
    requests: Sequence[WeeklyRequest],
    limits: Mapping[str, SessionLimits],
) -> list[Session]:
    """Genera las sesiones posibles entre los usuarios de `requests`.

    Una sesión (closer, lead, inicio) es candidata si:
    - el closer y el lead son personas distintas,
    - los dos pueden empezar una sesión de 45 minutos en esa casilla,
    - el closer tiene al menos 1 sesión como closer y el lead al menos 1 como lead
      (si no, la candidata sería inútil y solo ralentizaría al solver).

    `limits` asocia cada `user_id` con sus límites ya resueltos (`resolve_limits`).
    El resultado sale en un orden fijo, para que los tests y las simulaciones sean
    reproducibles.
    """
    starts = {request.user_id: possible_starts(request.availability) for request in requests}

    candidates: list[Session] = []
    for closer in requests:
        if limits[closer.user_id].closer == 0:
            continue
        for lead in requests:
            if lead.user_id == closer.user_id or limits[lead.user_id].lead == 0:
                continue
            shared_starts = starts[closer.user_id] & starts[lead.user_id]
            for start in sorted(shared_starts):
                candidates.append(Session(closer.user_id, lead.user_id, start))
    return candidates
