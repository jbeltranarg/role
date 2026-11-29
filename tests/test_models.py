"""Tests de User y WeeklyRequest."""

from dataclasses import FrozenInstanceError

import pytest

from engine.models import User, WeeklyRequest


def make_request(**changes: object) -> WeeklyRequest:
    """Crea una petición válida; `changes` sustituye los campos que se indiquen."""
    values: dict[str, object] = {
        "user_id": "ana",
        "availability": frozenset(range(40, 48)),
        "closer_max": 2,
        "lead_max": 2,
        "observer_max": 1,
        "wants_observer": False,
    }
    values.update(changes)
    return WeeklyRequest(**values)  # type: ignore[arg-type]


def test_user_stores_its_data() -> None:
    user = User(id="ana", coins=10)
    assert user.id == "ana"
    assert user.coins == 10


def test_user_is_immutable() -> None:
    user = User(id="ana", coins=10)
    with pytest.raises(FrozenInstanceError):
        user.coins = 5  # type: ignore[misc]


def test_request_with_numbers_is_valid() -> None:
    request = make_request()
    assert request.closer_max == 2
    assert request.lead_max == 2


def test_request_with_max_possible_is_valid() -> None:
    request = make_request(closer_max=None, lead_max=None, observer_max=None)
    assert request.closer_max is None
    assert request.lead_max is None


def test_request_is_immutable() -> None:
    request = make_request()
    with pytest.raises(FrozenInstanceError):
        request.closer_max = 3  # type: ignore[misc]


def test_request_rejects_only_one_of_closer_and_lead_as_max_possible() -> None:
    with pytest.raises(ValueError):
        make_request(closer_max=None, lead_max=2)
    with pytest.raises(ValueError):
        make_request(closer_max=2, lead_max=None)


def test_request_rejects_negative_maxima() -> None:
    with pytest.raises(ValueError):
        make_request(closer_max=-1)
    with pytest.raises(ValueError):
        make_request(observer_max=-1)


def test_request_rejects_slots_outside_the_week() -> None:
    with pytest.raises(ValueError):
        make_request(availability=frozenset({-1}))
    with pytest.raises(ValueError):
        make_request(availability=frozenset({672}))


def test_request_accepts_first_and_last_slot_of_the_week() -> None:
    request = make_request(availability=frozenset({0, 671}))
    assert request.availability == frozenset({0, 671})
