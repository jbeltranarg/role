"""Disponibilidad de los usuarios, medida en casillas de 15 minutos.

La semana se divide en 7 * 24 * 4 = 672 casillas numeradas del 0 al 671.
La casilla 0 es el lunes a las 00:00 (UTC). Por ejemplo, el lunes de 10:00
a 12:00 son las casillas 40 a 47.
"""

from collections.abc import Set

SLOT_MINUTES = 15
SESSION_MINUTES = 60
SLOTS_PER_SESSION = SESSION_MINUTES // SLOT_MINUTES  # 4 casillas por sesión
SLOTS_PER_WEEK = 7 * 24 * 60 // SLOT_MINUTES  # 672 casillas por semana


def can_start(available: Set[int], start: int) -> bool:
    """Indica si cabe una sesión de 1 hora que empieza en la casilla `start`.

    Una sesión que empieza en `start` ocupa las casillas
    start, start + 1, start + 2 y start + 3: las cuatro tienen que estar libres.
    """
    return all(slot in available for slot in range(start, start + SLOTS_PER_SESSION))


def max_sessions(available: Set[int]) -> int:
    """Calcula T: cuántas sesiones de 1 hora caben sin solaparse en la disponibilidad.

    Se agrupan las casillas libres en bloques de casillas seguidas. De cada bloque
    caben (longitud // 4) sesiones; T es la suma de todos los bloques.
    """
    total = 0
    run_length = 0  # longitud del bloque de casillas seguidas que estamos recorriendo
    previous: int | None = None
    for slot in sorted(available):
        if previous is not None and slot == previous + 1:
            run_length += 1  # la casilla continúa el bloque actual
        else:
            total += run_length // SLOTS_PER_SESSION  # el bloque anterior terminó
            run_length = 1  # empieza un bloque nuevo
        previous = slot
    total += run_length // SLOTS_PER_SESSION  # el último bloque
    return total


def possible_starts(available: Set[int]) -> frozenset[int]:
    """Todas las casillas en las que podría empezar una sesión de 1 hora.

    Es el resultado de aplicar `can_start` a cada casilla libre. Una sesión nunca
    cruza el final de la semana, porque no hay casillas libres más allá de la 671.
    """
    return frozenset(slot for slot in available if can_start(available, slot))
