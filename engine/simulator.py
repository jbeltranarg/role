"""Simulador de varias semanas seguidas.

Hace el papel de la app: cada semana genera las peticiones, llama a `run_round` y
actualiza lo que cambia de una semana a otra (monedas, historial de parejas y satisfacción
reciente de cada persona). Supuestos de esta primera versión:
- Todas las sesiones asignadas se hacen (no hay no-shows).
- El closer paga 1 moneda al lead por sesión (especificación, sección 9).
"""

import random
import time
from collections.abc import Sequence
from dataclasses import dataclass, replace

from engine.generator import (
    INITIAL_COINS,
    GroupProfile,
    SimulatedPerson,
    create_person,
    draw_availability,
    draw_profile,
    growth_schedule,
    weekly_request,
)
from engine.metrics import WeekMetrics, week_metrics
from engine.models import PastMeeting, User
from engine.pipeline import run_round

HISTORY_WEEKS = 12  # el historial de parejas que se pasa al motor: las últimas 12 semanas
SATISFACTION_DECAY = 0.5  # cada semana que pasa, una cobertura pesa la mitad


@dataclass(frozen=True)
class WeekResult:
    """Lo que ocurrió en una semana de la simulación."""

    week: int  # empieza en 0
    group_size: int  # personas inscritas
    seconds: float  # lo que tardó `run_round`
    metrics: WeekMetrics


@dataclass(frozen=True)
class SimulationResult:
    profile: GroupProfile
    weeks: list[WeekResult]
    final_coins: dict[str, int]


def recent_satisfaction(entries: Sequence[tuple[int, float]], current_week: int) -> float:
    """Satisfacción reciente de una persona: media de sus coberturas pasadas con decaimiento.

    `entries` son (semana, cobertura) de las semanas en que participó. La semana pasada
    pesa 1, la anterior 0,5, la anterior 0,25… Se ignoran las semanas que no son pasadas.
    Devuelve un número entre 0 y 1.
    """
    weighted = [
        (SATISFACTION_DECAY ** (current_week - week - 1), coverage)
        for week, coverage in entries
        if week < current_week
    ]
    return sum(w * c for w, c in weighted) / sum(w for w, _ in weighted)


def simulate(
    seed: int,
    start: int = 6,
    final: int = 50,
    weeks: int = 12,
    availability_change_rate: float = 0.1,
    profile: GroupProfile | None = None,
) -> SimulationResult:
    """Simula `weeks` semanas con un grupo que crece de `start` a `final` personas.

    Todo es aleatorio pero repetible con `seed`. Si no se da `profile`, se sortea.
    Cada semana, cada persona cambia su disponibilidad con probabilidad
    `availability_change_rate` (manteniendo su tipo de horario).
    """
    rng = random.Random(seed)
    profile = profile or draw_profile(rng)
    sizes = growth_schedule(rng, start, final, weeks)

    people: dict[str, SimulatedPerson] = {}
    coins: dict[str, int] = {}
    meetings: list[tuple[int, str, str]] = []  # (semana, persona, persona)
    coverage_history: dict[str, list[tuple[int, float]]] = {}
    results: list[WeekResult] = []

    for week, size in enumerate(sizes):
        # Cambios de disponibilidad de quienes ya estaban, y altas nuevas.
        for person_id, person in list(people.items()):
            if rng.random() < availability_change_rate:
                new_availability = draw_availability(rng, person.archetype)
                people[person_id] = replace(person, availability=new_availability)
        while len(people) < size:
            person = create_person(rng, len(people))
            people[person.id] = person
            coins[person.id] = INITIAL_COINS

        requests = [
            request
            for person in people.values()
            if (request := weekly_request(rng, person, profile)) is not None
        ]
        users = [User(person_id, coins[person_id]) for person_id in people]
        history = [
            PastMeeting(a, b, week - met_week)
            for met_week, a, b in meetings
            if 1 <= week - met_week <= HISTORY_WEEKS
        ]
        past = {
            person_id: recent_satisfaction(entries, week)
            for person_id, entries in coverage_history.items()
            if any(w < week for w, _ in entries)
        }

        started = time.perf_counter()
        schedule = run_round(users, requests, history, past, seed=seed + week)
        seconds = time.perf_counter() - started

        metrics = week_metrics(users, requests, schedule, history)
        results.append(WeekResult(week, size, seconds, metrics))

        # Lo que cambia para la semana siguiente.
        for item in schedule:
            session = item.session
            coins[session.closer_id] -= 1
            coins[session.lead_id] += 1
            meetings.append((week, session.closer_id, session.lead_id))
        for person_id, value in metrics.user_coverage.items():
            coverage_history.setdefault(person_id, []).append((week, value))

    return SimulationResult(profile, results, coins)
