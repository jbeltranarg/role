"""Tests del reparto de sesiones para "las máximas posibles"."""

from engine.session_limits import split_max_sessions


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
