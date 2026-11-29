"""Límites de sesiones: cuántas sesiones puede pedir un usuario como closer y como lead."""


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
