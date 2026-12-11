"""Tests de PastMeeting y del cálculo de pesos de rotación."""

import pytest

from engine.models import PastMeeting
from engine.rotation import pair_key, rotation_weights

ANA_LUIS = pair_key("ana", "luis")


def test_past_meeting_stores_its_data() -> None:
    meeting = PastMeeting("ana", "luis", 2)
    assert (meeting.user_a, meeting.user_b, meeting.weeks_ago) == ("ana", "luis", 2)


def test_past_meeting_rejects_the_same_person_twice() -> None:
    with pytest.raises(ValueError):
        PastMeeting("ana", "ana", 1)


def test_past_meeting_rejects_weeks_ago_below_one() -> None:
    with pytest.raises(ValueError):
        PastMeeting("ana", "luis", 0)
    with pytest.raises(ValueError):
        PastMeeting("ana", "luis", -1)


def test_pair_key_ignores_order() -> None:
    assert pair_key("ana", "luis") == pair_key("luis", "ana")


def test_no_history_means_no_weights() -> None:
    assert rotation_weights([]) == {}


def test_weight_decays_by_half_each_week() -> None:
    # Especificación: 1 la semana pasada, 0,5 hace dos, 0,25 hace tres... (x1000).
    expected = {1: 1000, 2: 500, 3: 250, 4: 125}
    for weeks_ago, weight in expected.items():
        weights = rotation_weights([PastMeeting("ana", "luis", weeks_ago)])
        assert weights == {ANA_LUIS: weight}


def test_several_meetings_of_the_same_pair_add_up() -> None:
    # Hace 1 semana (1) y hace 3 semanas (0,25): 1,25 -> 1250.
    history = [PastMeeting("ana", "luis", 1), PastMeeting("ana", "luis", 3)]
    assert rotation_weights(history) == {ANA_LUIS: 1250}


def test_the_order_of_the_two_users_does_not_matter() -> None:
    # Ana-Luis y Luis-Ana la semana pasada son la misma pareja, dos veces.
    history = [PastMeeting("ana", "luis", 1), PastMeeting("luis", "ana", 1)]
    assert rotation_weights(history) == {ANA_LUIS: 2000}


def test_different_pairs_are_kept_separate() -> None:
    history = [PastMeeting("ana", "luis", 1), PastMeeting("ana", "marta", 2)]
    assert rotation_weights(history) == {ANA_LUIS: 1000, pair_key("ana", "marta"): 500}


def test_very_old_meetings_weigh_almost_nothing() -> None:
    # Hace 20 semanas: 0,5^19 x 1000 redondea a 0.
    weights = rotation_weights([PastMeeting("ana", "luis", 20)])
    assert weights.get(ANA_LUIS, 0) == 0
