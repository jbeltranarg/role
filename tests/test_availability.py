"""Tests de la disponibilidad en casillas de 15 minutos (sesiones de 3 casillas)."""

from engine.availability import can_start, max_sessions, possible_starts


def test_can_start_when_whole_session_fits() -> None:
    assert can_start({40, 41, 42}, 40) is True


def test_cannot_start_when_session_overflows() -> None:
    # Empezar en 41 necesita también la casilla 43, que no está libre.
    assert can_start({40, 41, 42}, 41) is False


def test_can_start_with_extra_free_slots() -> None:
    # Rango de 6 casillas (40 a 45): puede empezar en 40, 41, 42 o 43.
    available = set(range(40, 46))
    assert [can_start(available, t) for t in range(39, 45)] == [
        False, True, True, True, True, False,
    ]


def test_cannot_start_with_gap_in_the_middle() -> None:
    # Falta la casilla 42: ninguna sesión que la incluya es válida.
    assert can_start({40, 41, 43, 44, 45}, 40) is False


def test_cannot_start_with_empty_availability() -> None:
    assert can_start(set(), 0) is False


def test_max_sessions_empty() -> None:
    assert max_sessions(set()) == 0


def test_max_sessions_exact_block_of_one_session() -> None:
    assert max_sessions({40, 41, 42}) == 1


def test_max_sessions_block_of_five_slots() -> None:
    # 5 casillas seguidas = 1 h 15: solo cabe 1 sesión de 45 minutos.
    assert max_sessions(set(range(60, 65))) == 1


def test_max_sessions_two_separate_blocks() -> None:
    # Bloque de 6 casillas (2 sesiones) y bloque de 5 casillas (1 sesión).
    available = set(range(40, 46)) | set(range(60, 65))
    assert max_sessions(available) == 3


def test_max_sessions_scattered_slots_do_not_add_up() -> None:
    # Casillas sueltas, no seguidas: no forman ninguna sesión entera.
    assert max_sessions({10, 12, 14, 16}) == 0


def test_max_sessions_ignores_input_order() -> None:
    # Un set no tiene orden: el resultado no debe depender de cómo se escribió.
    assert max_sessions({42, 40, 41}) == 1


def test_possible_starts_exact_session() -> None:
    assert possible_starts({40, 41, 42}) == frozenset({40})


def test_possible_starts_six_slots() -> None:
    assert possible_starts(set(range(40, 46))) == frozenset(range(40, 44))


def test_possible_starts_empty_and_too_short() -> None:
    assert possible_starts(set()) == frozenset()
    assert possible_starts({40, 41}) == frozenset()


def test_possible_starts_at_the_end_of_the_week() -> None:
    # La última sesión posible de la semana empieza en la casilla 669 (669..671).
    assert possible_starts({669, 670, 671}) == frozenset({669})
