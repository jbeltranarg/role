"""Límites de sesiones: cuántas sesiones puede pedir un usuario como closer y como lead."""

from dataclasses import dataclass

from engine.availability import max_sessions
from engine.models import WeeklyRequest


@dataclass(frozen=True)
class SessionLimits:
    """Máximos finales de sesiones de una petición, ya como números concretos."""

    closer: int
    lead: int
    observer: int


def split_max_sessions(total: int, coins: int) -> tuple[int, int]:
    """Reparte `total` (T) entre closer y lead para quien pide "las máximas posibles".

    Closer = el menor entre las monedas disponibles y la mitad de T (T // 2).
    Lead = lo que queda de T. Si T es impar, la sesión sobrante va a lead.
    Con saldo 0 o negativo no se puede pedir como closer (especificación, sección 9).

    Devuelve la pareja (closer, lead).
    """
    closer = max(0, min(coins, total // 2))
    lead = total - closer
    return closer, lead


def resolve_limits(request: WeeklyRequest, coins: int) -> SessionLimits:
    """Convierte una petición en los números que usará el motor.

    - Si pidió números: se usan tal cual, pero el closer se limita por las monedas
      (con saldo 0 o negativo, 0 sesiones como closer).
    - Si pidió "las máximas posibles" (closer y lead en None): se calcula T con
      `max_sessions` y se reparte con `split_max_sessions`.
    - Observador: si pidió "las máximas", el tope es T; si no, el número pedido.
      Es un tope nominal: el tiempo realmente libre lo decide el motor después.
    """
    total = max_sessions(request.availability)

    if request.closer_max is None or request.lead_max is None:
        closer, lead = split_max_sessions(total, coins)
    else:
        closer = max(0, min(request.closer_max, coins))
        lead = request.lead_max

    observer = total if request.observer_max is None else request.observer_max
    return SessionLimits(closer=closer, lead=lead, observer=observer)
