"""Métricas para evaluar una ronda del motor (especificación, sección 13)."""

from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from statistics import fmean, pstdev

from engine.candidates import candidate_sessions
from engine.models import PastMeeting, ScheduledSession, User, WeeklyRequest
from engine.rotation import pair_key
from engine.session_limits import resolve_limits


@dataclass(frozen=True)
class WeekMetrics:
    """Cómo ha salido una ronda. Un valor es `None` cuando no hay nada que medir."""

    participants: int  # personas con petición esta semana
    sessions: int  # sesiones asignadas

    # Cobertura: de lo pedido (límites ya resueltos), qué fracción se ha cubierto.
    closer_coverage: float | None
    lead_coverage: float | None
    # De las sesiones cuyo closer pidió observador, qué fracción lo tiene.
    observer_coverage: float | None

    # Rotación: fracción de sesiones entre dos personas que ya se habían juntado
    # (en el historial o antes en la misma semana).
    repeat_rate: float | None

    # Equidad: cobertura de cada persona (sesiones conseguidas / pedidas, closer y lead
    # juntas), y cómo se reparte entre las personas.
    user_coverage: dict[str, float]  # cobertura de cada persona que pidió algo
    mean_user_coverage: float | None
    min_user_coverage: float | None
    std_user_coverage: float | None  # 0 = todos igual; más alto = más desigualdad
    users_without_sessions: int  # personas que se quedaron sin ninguna sesión
    # De esas, las que sí tenían alguna sesión posible: son las que el motor pudo atender.
    unserved_with_options: int


def week_metrics(
    users: Sequence[User],
    requests: Sequence[WeeklyRequest],
    schedule: Sequence[ScheduledSession],
    history: Iterable[PastMeeting] = (),
) -> WeekMetrics:
    """Calcula las métricas de una ronda a partir de lo que entró y lo que salió."""
    coins = {user.id: user.coins for user in users}
    limits = {r.user_id: resolve_limits(r, coins[r.user_id]) for r in requests}

    sessions = len(schedule)
    closer_requested = sum(limit.closer for limit in limits.values())
    lead_requested = sum(limit.lead for limit in limits.values())

    # Observadores: solo cuentan las sesiones cuyo closer lo pidió.
    wants = {r.user_id: r.wants_observer for r in requests}
    asked = [item for item in schedule if wants[item.session.closer_id]]
    observer_coverage = (
        sum(item.observer_id is not None for item in asked) / len(asked) if asked else None
    )

    # Rotación: una sesión es repetida si su pareja ya estaba en el historial o ya salió
    # antes en esta misma semana.
    seen = {pair_key(m.user_a, m.user_b) for m in history}
    repeated = 0
    for item in schedule:
        pair = pair_key(item.session.closer_id, item.session.lead_id)
        repeated += pair in seen
        seen.add(pair)

    # Equidad: cobertura de cada persona que pidió algo.
    done: dict[str, int] = {r.user_id: 0 for r in requests}
    for item in schedule:
        done[item.session.closer_id] += 1
        done[item.session.lead_id] += 1
    coverage = {
        user: done[user] / (limit.closer + limit.lead)
        for user, limit in limits.items()
        if limit.closer + limit.lead > 0
    }
    values = list(coverage.values())

    without_sessions = [user for user in coverage if done[user] == 0]
    with_options = {
        user
        for session in candidate_sessions(requests, limits)
        for user in (session.closer_id, session.lead_id)
    }

    return WeekMetrics(
        participants=len(requests),
        sessions=sessions,
        closer_coverage=sessions / closer_requested if closer_requested else None,
        lead_coverage=sessions / lead_requested if lead_requested else None,
        observer_coverage=observer_coverage,
        repeat_rate=repeated / sessions if sessions else None,
        user_coverage=coverage,
        mean_user_coverage=fmean(values) if values else None,
        min_user_coverage=min(values) if values else None,
        std_user_coverage=pstdev(values) if values else None,
        users_without_sessions=len(without_sessions),
        unserved_with_options=sum(user in with_options for user in without_sessions),
    )
