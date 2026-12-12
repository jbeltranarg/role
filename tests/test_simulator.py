"""Tests del simulador de varias semanas (con grupos pequeños para que vaya rápido)."""

import pytest

from engine.generator import INITIAL_COINS
from engine.simulator import SimulationResult, recent_satisfaction, simulate


def small(seed: int = 1, **options: object) -> SimulationResult:
    return simulate(seed, start=4, final=8, weeks=3, **options)  # type: ignore[arg-type]


def test_recent_satisfaction_of_a_single_week() -> None:
    assert recent_satisfaction([(0, 0.4)], current_week=1) == 0.4


def test_recent_satisfaction_weights_the_last_week_the_most() -> None:
    # Semana 0: 0,0 (hace 2 semanas, pesa 0,5); semana 1: 1,0 (la pasada, pesa 1).
    value = recent_satisfaction([(0, 0.0), (1, 1.0)], current_week=2)
    assert value == pytest.approx(1.0 / 1.5)


def test_recent_satisfaction_ignores_the_current_and_future_weeks() -> None:
    assert recent_satisfaction([(0, 0.2), (1, 0.9), (2, 0.9)], current_week=1) == 0.2


def test_the_simulation_has_one_result_per_week() -> None:
    result = small()
    assert [w.week for w in result.weeks] == [0, 1, 2]


def test_the_group_grows_as_planned() -> None:
    result = small()
    sizes = [w.group_size for w in result.weeks]
    assert sizes[0] == 4
    assert sizes[-1] == 8
    assert sizes == sorted(sizes)


def test_the_same_seed_gives_the_same_simulation() -> None:
    first, second = small(7), small(7)
    assert first.profile == second.profile
    assert first.final_coins == second.final_coins
    assert [w.metrics for w in first.weeks] == [w.metrics for w in second.weeks]


def test_different_seeds_give_different_simulations() -> None:
    results = {tuple(w.metrics.sessions for w in small(seed).weeks) for seed in range(8)}
    assert len(results) > 1


def test_coins_are_only_transferred_never_created_or_destroyed() -> None:
    result = small(3)
    final_size = result.weeks[-1].group_size
    assert sum(result.final_coins.values()) == INITIAL_COINS * final_size
    assert len(result.final_coins) == final_size


def test_nobody_spends_coins_they_do_not_have() -> None:
    for seed in range(5):
        assert min(small(seed).final_coins.values()) >= 0


def test_every_week_has_metrics_and_a_time() -> None:
    for week in small(2).weeks:
        assert week.seconds >= 0
        assert week.metrics.participants <= week.group_size


def test_a_simulation_can_have_a_single_week() -> None:
    result = simulate(1, start=5, final=5, weeks=1)
    assert len(result.weeks) == 1
    assert result.weeks[0].group_size == 5


def test_the_availability_change_rate_is_accepted() -> None:
    assert len(small(4, availability_change_rate=1.0).weeks) == 3
