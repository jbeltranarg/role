"""Tests del reparto de sesiones para "las máximas posibles"."""

from engine.models import WeeklyRequest
from engine.session_limits import SessionLimits, resolve_limits, split_max_sessions


def make_request(
    closer_max: int | None = 2,
    lead_max: int | None = 2,
    observer_max: int | None = 1,
) -> WeeklyRequest:
    """Petición con disponibilidad para 4 sesiones (16 casillas seguidas: T = 4)."""
    return WeeklyRequest(
        user_id="ana",
        availability=frozenset(range(40, 56)),
        closer_max=closer_max,
        lead_max=lead_max,
        observer_max=observer_max,
        wants_observer=False,
    )


def test_split_with_plenty_of_coins() -> None:
    # Ejemplo de la especificación: T = 8 y 10 monedas -> 4 closer y 4 lead.
    assert split_max_sessions(8, 10) == (4, 4)


def test_split_limited_by_coins() -> None:
    # T = 8 y 3 monedas -> el closer se queda en 3 y el resto va a lead.
    assert split_max_sessions(8, 3) == (3, 5)


def test_split_without_coins() -> None:
    assert split_max_sessions(8, 0) == (0, 8)


def test_split_with_negative_balance() -> None:
    # Saldo negativo (posible tras un no-show del lead): no puede ser closer.
    assert split_max_sessions(8, -2) == (0, 8)


def test_split_odd_total_gives_extra_to_lead() -> None:
    assert split_max_sessions(7, 10) == (3, 4)


def test_split_with_no_available_time() -> None:
    assert split_max_sessions(0, 10) == (0, 0)


def test_split_always_adds_up_to_total() -> None:
    for total in range(0, 12):
        for coins in range(-2, 15):
            closer, lead = split_max_sessions(total, coins)
            assert closer + lead == total


def test_resolve_keeps_requested_numbers_when_coins_suffice() -> None:
    limits = resolve_limits(make_request(closer_max=3, lead_max=1), coins=10)
    assert limits == SessionLimits(closer=3, lead=1, observer=1)


def test_resolve_caps_closer_by_coins() -> None:
    # Pide 3 como closer pero solo tiene 2 monedas; lead no cambia.
    limits = resolve_limits(make_request(closer_max=3, lead_max=1), coins=2)
    assert limits == SessionLimits(closer=2, lead=1, observer=1)


def test_resolve_closer_is_zero_without_coins() -> None:
    assert resolve_limits(make_request(), coins=0).closer == 0
    assert resolve_limits(make_request(), coins=-3).closer == 0


def test_resolve_max_possible_splits_total() -> None:
    request = make_request(closer_max=None, lead_max=None)
    assert resolve_limits(request, coins=10) == SessionLimits(2, 2, 1)
    assert resolve_limits(request, coins=1) == SessionLimits(1, 3, 1)
    assert resolve_limits(request, coins=0) == SessionLimits(0, 4, 1)


def test_resolve_observer_max_possible_is_total() -> None:
    limits = resolve_limits(make_request(observer_max=None), coins=10)
    assert limits.observer == 4


def test_resolve_observer_uses_requested_number() -> None:
    limits = resolve_limits(make_request(observer_max=3), coins=10)
    assert limits.observer == 3
