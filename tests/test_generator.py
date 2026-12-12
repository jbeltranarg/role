"""Tests del generador de grupos de prueba."""

import random

from engine.availability import SLOTS_PER_WEEK, max_sessions
from engine.generator import (
    SLOTS_PER_DAY,
    Archetype,
    GroupProfile,
    SimulatedPerson,
    create_person,
    draw_availability,
    draw_profile,
    growth_schedule,
    weekly_request,
)

SEEDS = range(40)


def day_of(slot: int) -> int:
    return slot // SLOTS_PER_DAY


def hour_of(slot: int) -> int:
    return (slot % SLOTS_PER_DAY) // 4


def test_the_same_seed_gives_the_same_group() -> None:
    first = [create_person(random.Random(5), i) for i in range(10)]
    second = [create_person(random.Random(5), i) for i in range(10)]
    assert first == second


def test_different_seeds_give_different_availability() -> None:
    availabilities = {draw_availability(random.Random(seed), Archetype.SCATTERED) for seed in SEEDS}
    assert len(availabilities) > 10


def test_every_archetype_gives_a_valid_availability_with_room_for_a_session() -> None:
    for archetype in Archetype:
        for seed in SEEDS:
            slots = draw_availability(random.Random(seed), archetype)
            assert slots, archetype
            assert all(0 <= slot < SLOTS_PER_WEEK for slot in slots)
            assert max_sessions(slots) >= 1


def test_mornings_are_on_weekdays_before_the_afternoon() -> None:
    for seed in SEEDS:
        slots = draw_availability(random.Random(seed), Archetype.MORNINGS)
        assert all(day_of(s) < 5 and 8 <= hour_of(s) < 15 for s in slots)


def test_afternoons_are_on_weekdays_after_midday() -> None:
    for seed in SEEDS:
        slots = draw_availability(random.Random(seed), Archetype.AFTERNOONS)
        assert all(day_of(s) < 5 and 15 <= hour_of(s) < 22 for s in slots)


def test_nights_are_a_single_late_slot_on_one_day() -> None:
    for seed in SEEDS:
        slots = draw_availability(random.Random(seed), Archetype.NIGHTS)
        assert len({day_of(s) for s in slots}) == 1
        assert all(hour_of(s) >= 21 for s in slots)


def test_weekends_only_use_saturday_and_sunday() -> None:
    for seed in SEEDS:
        slots = draw_availability(random.Random(seed), Archetype.WEEKENDS)
        assert {day_of(s) for s in slots} <= {5, 6}


def test_always_available_is_free_most_of_the_week() -> None:
    slots = draw_availability(random.Random(1), Archetype.ALWAYS)
    assert {day_of(s) for s in slots} == set(range(7))
    assert len(slots) >= 7 * 13 * 4


def test_the_profile_is_drawn_inside_its_ranges() -> None:
    for seed in SEEDS:
        profile = draw_profile(random.Random(seed))
        assert 0.1 <= profile.wants_observer_rate <= 0.7
        assert 0.1 <= profile.offers_observer_rate <= 0.7
        assert 0.05 <= profile.max_possible_rate <= 0.4
        assert 2 <= profile.request_size_max <= 5


def test_different_seeds_give_different_profiles() -> None:
    assert len({draw_profile(random.Random(seed)) for seed in SEEDS}) == len(SEEDS)


def person(activity: float, archetype: Archetype = Archetype.ALWAYS) -> SimulatedPerson:
    availability = draw_availability(random.Random(0), archetype)
    return SimulatedPerson("u001", archetype, activity, availability)


PROFILE = GroupProfile(0.5, 0.5, 0.2, 4)


def test_a_person_with_activity_one_always_participates() -> None:
    rng = random.Random(3)
    assert all(weekly_request(rng, person(1.0), PROFILE) is not None for _ in range(50))


def test_a_person_with_activity_zero_never_participates() -> None:
    rng = random.Random(3)
    assert all(weekly_request(rng, person(0.0), PROFILE) is None for _ in range(50))


def test_activity_controls_how_often_somebody_participates() -> None:
    rng = random.Random(3)
    times = sum(weekly_request(rng, person(0.5), PROFILE) is not None for _ in range(400))
    assert 140 < times < 260  # alrededor de la mitad


def test_every_generated_request_is_valid_and_asks_for_something() -> None:
    # WeeklyRequest rechaza peticiones imposibles, así que si no salta, son válidas.
    rng = random.Random(11)
    for archetype in Archetype:
        for _ in range(60):
            request = weekly_request(rng, person(1.0, archetype), PROFILE)
            assert request is not None
            if request.closer_max is not None and request.lead_max is not None:
                assert request.closer_max + request.lead_max >= 1


def test_max_possible_is_chosen_at_about_the_profile_rate() -> None:
    rng = random.Random(8)
    requests = [weekly_request(rng, person(1.0), PROFILE) for _ in range(500)]
    maximum = sum(r is not None and r.closer_max is None for r in requests)
    assert 60 < maximum < 140  # alrededor del 20 %


def test_a_request_keeps_the_availability_of_the_person() -> None:
    someone = person(1.0, Archetype.NIGHTS)
    request = weekly_request(random.Random(1), someone, PROFILE)
    assert request is not None
    assert request.user_id == someone.id
    assert request.availability == someone.availability


def test_requests_are_repeatable_with_the_same_seed() -> None:
    someone = person(1.0)
    first = [weekly_request(random.Random(9), someone, PROFILE) for _ in range(3)]
    second = [weekly_request(random.Random(9), someone, PROFILE) for _ in range(3)]
    assert first == second


def test_the_group_grows_from_the_start_size_to_the_final_size() -> None:
    for seed in SEEDS:
        sizes = growth_schedule(random.Random(seed), start=6, final=50, weeks=12)
        assert len(sizes) == 12
        assert sizes[0] == 6
        assert sizes[-1] == 50
        assert all(a <= b for a, b in zip(sizes, sizes[1:]))


def test_growth_is_gradual_and_random() -> None:
    schedules = {tuple(growth_schedule(random.Random(seed), 6, 100, 20)) for seed in SEEDS}
    assert len(schedules) > 10
    for schedule in schedules:
        jumps = [b - a for a, b in zip(schedule, schedule[1:])]
        assert max(jumps) <= 20  # nadie se une "de golpe"


def test_growth_with_a_single_week_is_just_the_start() -> None:
    assert growth_schedule(random.Random(0), start=6, final=50, weeks=1) == [6]


def test_growth_when_the_group_already_has_its_final_size() -> None:
    assert growth_schedule(random.Random(0), start=50, final=50, weeks=4) == [50, 50, 50, 50]
