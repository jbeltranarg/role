"""Datos de entrada del motor: usuarios y peticiones semanales."""

from dataclasses import dataclass
from enum import StrEnum

from engine.availability import SLOTS_PER_WEEK, max_sessions


@dataclass(frozen=True)
class User:
    """Lo que no cambia de una semana a otra."""

    id: str
    coins: int  # saldo de monedas; puede ser 0 o negativo


@dataclass(frozen=True)
class WeeklyRequest:
    """Lo que un usuario pide para una semana concreta.

    `closer_max` y `lead_max` van juntos: o son ambos números, o ambos `None`
    (el usuario eligió "las máximas posibles" para closer y lead).
    `observer_max` es independiente: `None` también significa "las máximas posibles".

    Si closer_max y lead_max son números, su suma no puede superar T (las sesiones
    de 45 minutos que caben en la disponibilidad). Las de observador no cuentan.
    """

    user_id: str
    availability: frozenset[int]  # casillas de 15 minutos libres (0 a 671)
    closer_max: int | None
    lead_max: int | None
    observer_max: int | None
    wants_observer: bool  # si quiere observador en sus sesiones como closer

    def __post_init__(self) -> None:
        if (self.closer_max is None) != (self.lead_max is None):
            raise ValueError(
                "closer_max y lead_max deben ser ambos números o ambos None"
            )
        maxima = {
            "closer_max": self.closer_max,
            "lead_max": self.lead_max,
            "observer_max": self.observer_max,
        }
        for name, value in maxima.items():
            if value is not None and value < 0:
                raise ValueError(f"{name} no puede ser negativo")
        if any(slot < 0 or slot >= SLOTS_PER_WEEK for slot in self.availability):
            raise ValueError(f"las casillas deben estar entre 0 y {SLOTS_PER_WEEK - 1}")
        if self.closer_max is not None and self.lead_max is not None:
            total = max_sessions(self.availability)
            if self.closer_max + self.lead_max > total:
                raise ValueError(
                    f"closer_max + lead_max ({self.closer_max + self.lead_max}) "
                    f"supera las sesiones que caben en la disponibilidad ({total})"
                )


@dataclass(frozen=True)
class Session:
    """Una sesión de roleplay: un closer, un lead y la casilla en la que empieza."""

    closer_id: str
    lead_id: str
    start: int  # casilla de inicio; la sesión ocupa start, start + 1 y start + 2


@dataclass(frozen=True)
class ScheduledSession:
    """Una sesión ya decidida, con su observador si lo tiene."""

    session: Session
    observer_id: str | None = None  # None si no tiene observador


class Role(StrEnum):
    """El papel de una persona en una sesión."""

    CLOSER = "closer"
    LEAD = "lead"
    OBSERVER = "observer"


@dataclass(frozen=True)
class CalendarEntry:
    """Una línea del calendario de una persona.

    `partner_id` es la persona con la que tiene que contactar: el lead para el closer, y
    el closer para el lead y para el observador. `observer_id` solo se rellena en la
    entrada del closer: el lead no debe saber que hay un observador (especificación,
    sección 11) y el observador no necesita saber quién más observa.
    """

    start: int  # casilla de inicio de la sesión
    role: Role
    partner_id: str
    observer_id: str | None = None


@dataclass(frozen=True)
class PastMeeting:
    """Dos personas que se juntaron en una sesión de una semana anterior.

    No importa quién fue closer y quién lead: para la rotación, la pareja son las dos
    personas. La app decide qué sesiones pasadas se le pasan al motor.
    """

    user_a: str
    user_b: str
    weeks_ago: int  # 1 = la semana pasada, 2 = hace dos semanas...

    def __post_init__(self) -> None:
        if self.user_a == self.user_b:
            raise ValueError("una pareja necesita dos personas distintas")
        if self.weeks_ago < 1:
            raise ValueError("weeks_ago debe ser al menos 1 (1 = la semana pasada)")
