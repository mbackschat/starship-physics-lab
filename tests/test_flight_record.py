"""Observed flights remain usable even when their cargo mass is unpublished."""

import datetime as dt
import shutil
from pathlib import Path

import pytest
import yaml

from rocketry.library import load
from rocketry.vehicle import analyse

ROOT = Path(__file__).resolve().parents[1]

OBSERVED = {
    "date": "2026-08-29",
    "date_precision": "day",
    "payload_t": 40.9,
    "payload_description": "24 operational Starlink V3 satellites",
    "reached_orbit": True,
    "trajectory": "low Earth orbit, 53 degrees",
    "max_velocity_kmh": 27400.0,
    "booster_outcome": "Returned to the launch site and was caught by the tower.",
    "ship_outcome": "Deployed its payload, deorbited and was caught by the tower.",
    "provenance": "published",
    "source": "Placeholder for the test. Not a prediction and not a claim.",
}
"""An invented future flight used purely to exercise the schema.

Deliberately unremarkable. The point is that the fields fit, not that these are
the numbers; the real prediction is pre-registered in
studies/flight-14-prediction/ and this must never be mistaken for it.
"""


@pytest.fixture
def flown(tmp_path: Path):
    """A copy of the library with a new observation added using only YAML."""
    data = tmp_path / "data"
    shutil.copytree(ROOT / "data", data)

    flights_file = data / "flights.yaml"
    flights = yaml.safe_load(flights_file.read_text())
    number = max(entry["number"] for entry in flights) + 1
    flights.append({"number": number, "vehicle": "starship_v3", **OBSERVED})
    flights_file.write_text(yaml.safe_dump(flights, sort_keys=False))

    load.cache_clear()
    library = load(data)
    yield library, number
    load.cache_clear()


def test_flight_14_records_orbital_delivery_without_inventing_a_payload_mass():
    flight = load().flight(14)
    assert flight.has_flown
    assert flight.date == dt.date(2026, 9, 28)
    assert flight.reached_orbit is True
    assert flight.payload_t is None
    assert "26" in flight.payload_description
    assert flight.booster_outcome is not None
    assert flight.ship_outcome is not None


def test_a_flown_flight_needs_only_the_yaml(flown):
    library, number = flown
    flight = library.flight(number)
    assert flight.has_flown
    assert flight.payload_t == pytest.approx(40.9)
    assert flight.reached_orbit is True
    assert flight.date is not None


def test_the_rest_of_the_library_still_loads_around_it(flown):
    # A new observation must not disturb anything else. The cross-reference
    # check runs at load time, so reaching this line already proves a lot.
    library, _ = flown
    assert len(library.vehicles) >= 10
    assert library.flight(14).has_flown
    result = analyse(library, "starship_v3")
    assert result.total_delta_v > 0


def test_the_flight_record_stays_in_order(flown):
    library, _ = flown
    numbers = [flight.number for flight in library.flights]
    assert numbers == sorted(numbers)


def test_an_observation_naming_an_unknown_vehicle_is_rejected(tmp_path: Path):
    """The guard that makes the promise safe rather than merely convenient."""
    data = tmp_path / "data"
    shutil.copytree(ROOT / "data", data)
    flights_file = data / "flights.yaml"
    flights = yaml.safe_load(flights_file.read_text())
    next(entry for entry in flights if entry["number"] == 14)["vehicle"] = "starship_v9"
    flights_file.write_text(yaml.safe_dump(flights, sort_keys=False))

    load.cache_clear()
    with pytest.raises(ValueError, match="unknown vehicle"):
        load(data)
    load.cache_clear()
