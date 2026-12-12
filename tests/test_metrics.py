"""Tests de las métricas de una ronda."""

import pytest

from engine.metrics import WeekMetrics, week_metrics
from engine.models import PastMeeting, User, WeeklyRequest
from engine.pipeline import run_round


def req(
    user_id: str,
    slots: range,
    closer_max: int = 0,
    lead_max: int = 0,
    observer_max: int = 0,
    wants_observer: bool = False,
) -> WeeklyRequest:
    return WeeklyRequest(
        user_id=user_id,
        availability=frozenset(slots),
        closer_max=closer_max,
        lead_max=lead_max,
        observer_max=observer_max,
        wants_observer=wants_observer,
    )


def measure(
    names: list[str],
    requests: list[WeeklyRequest],
    history: list[PastMeeting] | None = None,
) -> WeekMetrics:
    users = [User(name, coins=10) for name in names]
    schedule = run_round(users, requests, history or [])
    return week_metrics(users, requests, schedule, history or [])


def test_a_perfect_round_covers_everything() -> None:
    metrics = measure(
        ["ana", "luis"],
        [req("ana", range(40, 43), closer_max=1), req("luis", range(40, 43), lead_max=1)],
    )
    assert metrics.participants == 2
    assert metrics.sessions == 1
    assert metrics.closer_coverage == 1.0
    assert metrics.lead_coverage == 1.0
    assert metrics.mean_user_coverage == 1.0
    assert metrics.min_user_coverage == 1.0
    assert metrics.std_user_coverage == 0.0
    assert metrics.users_without_sessions == 0
    assert metrics.repeat_rate == 0.0


def test_partial_coverage_per_role_and_per_user() -> None:
    # Ana pide 2 como closer y Luis solo puede ser lead 1 vez: 1 sesión.
    requests = [req("ana", range(40, 46), closer_max=2), req("luis", range(40, 43), lead_max=1)]
    metrics = measure(["ana", "luis"], requests)
    assert metrics.sessions == 1
    assert metrics.closer_coverage == 0.5  # 1 de 2
    assert metrics.lead_coverage == 1.0  # 1 de 1
    # Ana: 1 de 2 = 0,5; Luis: 1 de 1 = 1,0.
    assert metrics.mean_user_coverage == 0.75
    assert metrics.min_user_coverage == 0.5
    assert metrics.std_user_coverage == pytest.approx(0.25)


def test_the_coverage_of_each_person_is_available() -> None:
    requests = [req("ana", range(40, 46), closer_max=2), req("luis", range(40, 43), lead_max=1)]
    metrics = measure(["ana", "luis"], requests)
    assert metrics.user_coverage == {"ana": 0.5, "luis": 1.0}


def test_repeat_rate_counts_pairs_from_the_history() -> None:
    requests = [req("ana", range(40, 43), closer_max=1), req("luis", range(40, 43), lead_max=1)]
    metrics = measure(["ana", "luis"], requests, [PastMeeting("luis", "ana", 3)])
    assert metrics.repeat_rate == 1.0


def test_repeat_rate_counts_a_pair_repeated_within_the_week() -> None:
    # Ana y Luis solo pueden juntarse entre ellos, dos veces: la 2.ª es repetida.
    requests = [req("ana", range(40, 46), closer_max=2), req("luis", range(40, 46), lead_max=2)]
    metrics = measure(["ana", "luis"], requests)
    assert metrics.sessions == 2
    assert metrics.repeat_rate == 0.5


def test_observer_coverage_only_counts_sessions_that_asked_for_one() -> None:
    requests = [
        req("ana", range(40, 43), closer_max=1, wants_observer=True),
        req("luis", range(40, 43), lead_max=1),
        req("marta", range(40, 43), observer_max=1),
    ]
    assert measure(["ana", "luis", "marta"], requests).observer_coverage == 1.0


def test_observer_coverage_is_zero_when_nobody_can_observe() -> None:
    requests = [
        req("ana", range(40, 43), closer_max=1, wants_observer=True),
        req("luis", range(40, 43), lead_max=1),
    ]
    assert measure(["ana", "luis"], requests).observer_coverage == 0.0


def test_observer_coverage_is_none_when_nobody_asked() -> None:
    requests = [req("ana", range(40, 43), closer_max=1), req("luis", range(40, 43), lead_max=1)]
    assert measure(["ana", "luis"], requests).observer_coverage is None


def test_someone_with_no_possible_partner_is_unserved_without_options() -> None:
    # Marta no coincide con nadie: se queda sin sesión, pero el motor no podía hacer nada.
    requests = [
        req("ana", range(40, 43), closer_max=1),
        req("luis", range(40, 43), lead_max=1),
        req("marta", range(100, 103), closer_max=1),
    ]
    metrics = measure(["ana", "luis", "marta"], requests)
    assert metrics.users_without_sessions == 1
    assert metrics.unserved_with_options == 0


def test_someone_left_out_despite_having_options_is_counted() -> None:
    # Ana y Bea quieren ser closer con el único lead (Xavi): una se queda sin sesión.
    requests = [
        req("ana", range(40, 43), closer_max=1),
        req("bea", range(40, 43), closer_max=1),
        req("xavi", range(40, 43), lead_max=1),
    ]
    metrics = measure(["ana", "bea", "xavi"], requests)
    assert metrics.users_without_sessions == 1
    assert metrics.unserved_with_options == 1
    assert metrics.min_user_coverage == 0.0


def test_an_empty_round_has_nothing_to_measure() -> None:
    metrics = measure(["ana"], [])
    assert metrics.participants == 0
    assert metrics.sessions == 0
    assert metrics.closer_coverage is None
    assert metrics.lead_coverage is None
    assert metrics.repeat_rate is None
    assert metrics.mean_user_coverage is None
    assert metrics.users_without_sessions == 0
