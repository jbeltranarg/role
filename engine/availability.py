"""Disponibilidad de los usuarios, medida en casillas de 15 minutos.

La semana se divide en 7 * 24 * 4 = 672 casillas numeradas del 0 al 671.
La casilla 0 es el lunes a las 00:00 (UTC). Por ejemplo, el lunes de 10:00
a 12:00 son las casillas 40 a 47.
"""

SLOT_MINUTES = 15
SESSION_MINUTES = 60
SLOTS_PER_SESSION = SESSION_MINUTES // SLOT_MINUTES  # 4 casillas por sesión


def can_start(available: set[int], start: int) -> bool:
    """Indica si cabe una sesión de 1 hora que empieza en la casilla `start`.

    Una sesión que empieza en `start` ocupa las casillas
    start, start + 1, start + 2 y start + 3: las cuatro tienen que estar libres.
    """
    return all(slot in available for slot in range(start, start + SLOTS_PER_SESSION))
