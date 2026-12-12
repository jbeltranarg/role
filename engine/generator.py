"""Generador de grupos de prueba para las simulaciones.

Todo es aleatorio pero repetible: cada función recibe un `random.Random` creado con una
semilla, y la misma semilla da siempre los mismos datos. Se simula que todos están en la
misma zona horaria (la casilla 0 es el lunes a las 00:00).
"""

import random
from dataclasses import dataclass
from enum import StrEnum

from engine.availability import SLOT_MINUTES, max_sessions
from engine.models import WeeklyRequest

SLOTS_PER_HOUR = 60 // SLOT_MINUTES
SLOTS_PER_DAY = 24 * SLOTS_PER_HOUR
WEEKDAYS = range(5)  # lunes a viernes
WEEKEND = (5, 6)  # sábado y domingo
INITIAL_COINS = 10


class Archetype(StrEnum):
    """Tipos de persona según cuándo tiene tiempo libre."""

    MORNINGS = "mañanas"  # libre por las mañanas entre semana
    AFTERNOONS = "tardes"  # libre por las tardes entre semana
    NIGHTS = "noches"  # solo un hueco a la semana por la noche
    ALWAYS = "siempre"  # disponible casi todo el día, todos los días
    WEEKENDS = "fines de semana"  # solo sábado y domingo
    SCATTERED = "disperso"  # varias franjas sueltas durante la semana


# Cuánta gente hay de cada tipo (pesos relativos): las tardes son lo más habitual.
ARCHETYPE_WEIGHTS = {
    Archetype.AFTERNOONS: 30,
    Archetype.NIGHTS: 20,
    Archetype.MORNINGS: 15,
    Archetype.SCATTERED: 15,
    Archetype.ALWAYS: 10,
    Archetype.WEEKENDS: 10,
}


@dataclass(frozen=True)
class GroupProfile:
    """Los parámetros de una simulación, sorteados una vez para todo el grupo."""

    wants_observer_rate: float  # fracción que pide observador en sus sesiones
    offers_observer_rate: float  # fracción que se ofrece a observar
    max_possible_rate: float  # fracción que elige "las máximas posibles"
    request_size_max: int  # máximo de sesiones que se pide por rol


@dataclass(frozen=True)
class SimulatedPerson:
    """Una persona del grupo: su tipo de horario y su disponibilidad semanal."""

    id: str
    archetype: Archetype
    activity: float  # probabilidad de participar cada semana (entre 0 y 1)
    availability: frozenset[int]


def draw_profile(rng: random.Random) -> GroupProfile:
    """Sortea los parámetros de un grupo dentro de rangos amplios."""
    return GroupProfile(
        wants_observer_rate=rng.uniform(0.1, 0.7),
        offers_observer_rate=rng.uniform(0.1, 0.7),
        max_possible_rate=rng.uniform(0.05, 0.4),
        request_size_max=rng.randint(2, 5),
    )


def _slot(day: int, hour: int) -> int:
    """Casilla en la que empieza `hour` (en punto) del día `day` (0 = lunes)."""
    return day * SLOTS_PER_DAY + hour * SLOTS_PER_HOUR


def _window(day: int, start_hour: int, length_hours: int) -> set[int]:
    start = _slot(day, start_hour)
    return set(range(start, start + length_hours * SLOTS_PER_HOUR))


def _random_days(rng: random.Random, days: tuple[int, ...] | range, probability: float) -> list[int]:
    """Elige cada día con la probabilidad dada, pero siempre al menos uno."""
    chosen = [day for day in days if rng.random() < probability]
    return chosen or [rng.choice(list(days))]


def draw_availability(rng: random.Random, archetype: Archetype) -> frozenset[int]:
    """Sortea la disponibilidad semanal de una persona del tipo dado (casillas libres)."""
    slots: set[int] = set()

    if archetype == Archetype.MORNINGS:
        start, length = rng.randint(8, 10), rng.randint(3, 5)
        for day in _random_days(rng, WEEKDAYS, 0.8):
            slots |= _window(day, start, length)
    elif archetype == Archetype.AFTERNOONS:
        start, length = rng.randint(15, 17), rng.randint(2, 5)
        for day in _random_days(rng, WEEKDAYS, 0.8):
            slots |= _window(day, start, length)
    elif archetype == Archetype.NIGHTS:
        start = rng.randint(21, 22)
        slots |= _window(rng.randint(0, 6), start, rng.randint(1, 24 - start))
    elif archetype == Archetype.ALWAYS:
        for day in range(7):
            slots |= _window(day, 9, 13)  # de 9:00 a 22:00
    elif archetype == Archetype.WEEKENDS:
        start, length = rng.randint(10, 12), rng.randint(4, 8)
        for day in _random_days(rng, WEEKEND, 0.9):
            slots |= _window(day, start, length)
    else:  # SCATTERED: varias franjas de 1,5 a 3 horas repartidas por la semana
        for _ in range(rng.randint(3, 6)):
            day = rng.randint(0, 6)
            length = rng.randint(6, 12)  # en casillas de 15 minutos
            start = rng.randint(_slot(day, 8), _slot(day, 22) - length)
            slots |= set(range(start, start + length))

    return frozenset(slots)


def create_person(rng: random.Random, index: int) -> SimulatedPerson:
    """Crea una persona nueva con un tipo de horario y una participación sorteados."""
    archetype = rng.choices(list(ARCHETYPE_WEIGHTS), weights=list(ARCHETYPE_WEIGHTS.values()))[0]
    return SimulatedPerson(
        id=f"u{index:03d}",
        archetype=archetype,
        activity=rng.uniform(0.3, 1.0),
        availability=draw_availability(rng, archetype),
    )


def weekly_request(
    rng: random.Random,
    person: SimulatedPerson,
    profile: GroupProfile,
) -> WeeklyRequest | None:
    """Sortea la petición de esta semana de una persona, o `None` si no participa.

    Cumple siempre las reglas de `WeeklyRequest`: closer + lead no supera lo que cabe
    en su disponibilidad, y pide al menos una sesión.
    """
    if rng.random() >= person.activity:
        return None
    total = max_sessions(person.availability)
    if total == 0:
        return None

    closer: int | None
    lead: int | None
    if rng.random() < profile.max_possible_rate:
        closer, lead = None, None  # "las máximas posibles"
    else:
        closer = rng.randint(0, profile.request_size_max)
        lead = rng.randint(0, profile.request_size_max)
        if closer + lead == 0:
            closer, lead = rng.choice([(1, 0), (0, 1)])
        while closer + lead > total:  # que quepa en su horario
            if lead >= closer:
                lead -= 1
            else:
                closer -= 1

    observer_max: int | None = 0
    if rng.random() < profile.offers_observer_rate:
        observer_max = rng.choice([None, 1, 2, 3])  # None = las máximas posibles

    return WeeklyRequest(
        user_id=person.id,
        availability=person.availability,
        closer_max=closer,
        lead_max=lead,
        observer_max=observer_max,
        wants_observer=rng.random() < profile.wants_observer_rate,
    )


def _joiners_this_week(rng: random.Random, current: int, final: int, weeks_left: int) -> int:
    """Cuánta gente se une esta semana para llegar a `final` al acabar."""
    remaining = final - current
    if remaining <= 0:
        return 0
    if weeks_left <= 1:
        return remaining  # última semana: se une todo el que falte
    average = remaining / weeks_left
    return min(remaining, round(average * rng.uniform(0.5, 1.5)))


def growth_schedule(rng: random.Random, start: int, final: int, weeks: int) -> list[int]:
    """Tamaño del grupo en cada semana: empieza en `start` y llega a `final` en la última.

    Cada semana se une una cantidad aleatoria de gente, alrededor del ritmo necesario.
    Con una sola semana solo hay un tamaño: `start`.
    """
    sizes = [start]
    for week in range(1, weeks):
        sizes.append(sizes[-1] + _joiners_this_week(rng, sizes[-1], final, weeks - week))
    return sizes
