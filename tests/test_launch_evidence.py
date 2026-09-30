"""Completed launch examples must preserve missing data and their source frames."""

from pathlib import Path

import pytest

from labbook.launches import load_examples
from rocketry.library import Library, load


def test_unmodelled_vehicles_are_reference_examples_without_new_presets():
    lib = load()
    examples = load_examples(lib)
    assert {example.key for example in examples} == {
        "starship_f14", "spectrum_f2", "zhuque3_y2", "pallas1_debut",
    }
    for example in examples:
        assert example.observed and example.claimed and example.estimated and example.unknown
        assert example.sources
        assert example.launch_date(lib) <= example.reviewed
    assert "spectrum" not in lib.vehicles


def test_starship_reuses_the_flight_record_instead_of_a_second_manifest():
    original = load()
    lib = Library(original.engines, original.stages, original.vehicles, original.flights)
    example = next(item for item in load_examples(lib) if item.key == "starship_f14")
    assert example.flight_number == 14
    assert example.date is None
    assert example.payload_t is None
    assert example.launch_date(lib) == lib.flight(14).date
    assert example.delivered_cargo(lib) is None
    assert example.cargo_description(lib) == lib.flight(14).payload_description
    assert example.destination_frame(lib) == lib.flight(14).trajectory
    assert lib.flight(14).booster_outcome in example.recovery_outcome(lib)
    lib.flights = [
        flight.model_copy(update={"payload_t": 42.0}) if flight.number == 14 else flight
        for flight in lib.flights
    ]
    assert example.delivered_cargo(lib) == 42.0


def test_no_missing_cargo_is_silently_replaced_with_advertised_capacity():
    lib = load()
    assert all(example.delivered_cargo(lib) is None for example in load_examples(lib))


def test_capacity_claims_keep_their_own_orbit_recovery_and_variant():
    lib = load()
    zhuque = next(item for item in load_examples(lib) if item.key == "zhuque3_y2")
    assert [claim.low_t for claim in zhuque.capacity_claims] == [21.3, 18.3, 12.5]
    assert all("450 km" in claim.destination for claim in zhuque.capacity_claims)
    assert all("B-engine" in claim.variant for claim in zhuque.capacity_claims)
    assert len({claim.recovery for claim in zhuque.capacity_claims}) == 3
    assert zhuque.delivered_cargo(lib) is None


def test_a_future_dated_example_is_rejected(tmp_path: Path):
    source = Path("data/launch-examples.yaml").read_text()
    (tmp_path / "launch-examples.yaml").write_text(source.replace("2026-09-05", "2027-09-05"))
    with pytest.raises(ValueError, match="completed"):
        load_examples(load(), tmp_path)


def test_a_flight_reference_cannot_duplicate_its_manifest(tmp_path: Path):
    source = Path("data/launch-examples.yaml").read_text()
    (tmp_path / "launch-examples.yaml").write_text(
        source.replace("flight_number: 14", "flight_number: 14\n  payload_t: 52.0")
    )
    with pytest.raises(ValueError, match="flight record"):
        load_examples(load(), tmp_path)
