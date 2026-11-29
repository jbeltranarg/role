"""Tests de la disponibilidad en casillas de 15 minutos."""

from engine.availability import can_start


def test_can_start_when_whole_hour_fits() -> None:
    assert can_start({40, 41, 42, 43}, 40) is True


def test_cannot_start_when_session_overflows() -> None:
    # Empezar en 41 necesita también la casilla 44, que no está libre.
    assert can_start({40, 41, 42, 43}, 41) is False


def test_can_start_with_extra_free_slots() -> None:
    # Rango de 2 horas (40 a 47): puede empezar en 40, 41, 42, 43 o 44.
    available = set(range(40, 48))
    assert [can_start(available, t) for t in range(39, 46)] == [
        False, True, True, True, True, True, False,
    ]


def test_cannot_start_with_gap_in_the_middle() -> None:
    # Falta la casilla 42: ninguna hora que la incluya es válida.
    assert can_start({40, 41, 43, 44, 45}, 40) is False


def test_cannot_start_with_empty_availability() -> None:
    assert can_start(set(), 0) is False
