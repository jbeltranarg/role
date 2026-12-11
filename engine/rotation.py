"""Rotación: cuánto cuesta repetir cada pareja según el historial."""

from collections import defaultdict
from collections.abc import Iterable

from engine.models import PastMeeting

# OR-Tools solo trabaja con números enteros, así que las penalizaciones se multiplican
# por 1000: repetir una pareja de la semana pasada cuesta 1000 en lugar de 1.
ROTATION_SCALE = 1000
DECAY = 0.5  # cada semana que pasa, la penalización se reduce a la mitad


def pair_key(user_a: str, user_b: str) -> frozenset[str]:
    """La pareja son las dos personas, sin importar el orden ni el rol."""
    return frozenset({user_a, user_b})


def rotation_weights(history: Iterable[PastMeeting]) -> dict[frozenset[str], int]:
    """Calcula el coste de repetir cada pareja que aparece en el historial.

    Por cada vez que una pareja coincidió hace `k` semanas se suma 0,5^(k-1):
    1 la semana pasada, 0,5 hace dos, 0,25 hace tres... (especificación, sección 13).
    El resultado va multiplicado por `ROTATION_SCALE`. Las parejas que nunca han
    coincidido no aparecen: su coste es 0.
    """
    totals: dict[frozenset[str], float] = defaultdict(float)
    for meeting in history:
        # Las potencias de 0,5 son exactas en coma flotante, así que sumar no pierde precisión.
        totals[pair_key(meeting.user_a, meeting.user_b)] += DECAY ** (meeting.weeks_ago - 1)
    return {pair: round(ROTATION_SCALE * total) for pair, total in totals.items()}
