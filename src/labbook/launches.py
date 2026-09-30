"""Dated completed-launch evidence, including vehicles without physics presets."""

import datetime as dt
from pathlib import Path
from typing import Self

import yaml
from pydantic import BaseModel, ConfigDict, Field, HttpUrl, model_validator

from labbook.units import Formatter
from rocketry.library import DATA_DIR, Library


class CapacityClaim(BaseModel):
    """An advertised capacity with its own mission frame and source."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    low_t: float = Field(gt=0)
    high_t: float | None = Field(default=None, gt=0)
    destination: str
    recovery: str
    variant: str
    source: HttpUrl

    @model_validator(mode="after")
    def _ordered_range(self) -> Self:
        if self.high_t is not None and self.high_t < self.low_t:
            raise ValueError("capacity range must be ordered")
        return self

    def mass_label(self, formatter: Formatter) -> str:
        """Format a sourced capacity or range in the reader's mass units."""
        low = formatter.mass(self.low_t, digits=1)
        return low if self.high_t is None else f"{low} to {formatter.mass(self.high_t, digits=1)}"


class LaunchExample(BaseModel):
    """Separate observed outcomes from claims, estimates and missing inputs.

    A library flight owns its date and manifest. Other launch examples can
    supply those fields here without inventing a calibrated vehicle preset.
    """

    model_config = ConfigDict(frozen=True, extra="forbid")

    key: str
    name: str
    reviewed: dt.date
    date: dt.date | None = None
    flight_number: int | None = None
    payload_t: float | None = Field(default=None, ge=0)
    payload_description: str = ""
    variant: str
    destination: str = ""
    recovery: str = ""
    observed: str
    claimed: str
    capacity_claims: tuple[CapacityClaim, ...] = ()
    estimated: str
    unknown: str
    sources: tuple[HttpUrl, ...]
    knowledge_path: str
    experiment_chapter: int

    @model_validator(mode="after")
    def _completed_record(self) -> Self:
        if self.flight_number is not None:
            if (
                self.date is not None
                or self.payload_t is not None
                or self.payload_description
                or self.destination
                or self.recovery
            ):
                raise ValueError(
                    "use the flight record for its date, manifest and trajectory/outcomes"
                )
        elif self.date is None or self.date > self.reviewed:
            raise ValueError("launch examples must have a completed date by their review date")
        return self

    def launch_date(self, library: Library) -> dt.date:
        """Return the completed date from its owning record."""
        date = library.flight(self.flight_number).date if self.flight_number else self.date
        if date is None or date > self.reviewed:
            raise ValueError(f"{self.name} needs a completed launch date")
        return date

    def delivered_cargo(self, library: Library) -> float | None:
        """Return documented cargo mass, preserving an unknown manifest."""
        if self.flight_number is not None:
            return library.flight(self.flight_number).payload_t
        return self.payload_t

    def cargo_description(self, library: Library) -> str:
        """Read a library flight's cargo description from the same source as its mass."""
        if self.flight_number is not None:
            return library.flight(self.flight_number).payload_description
        return self.payload_description

    def destination_frame(self, library: Library) -> str:
        """Return a referenced flight's trajectory without duplicating its observation."""
        if self.flight_number is not None:
            return library.flight(self.flight_number).trajectory
        return self.destination

    def recovery_outcome(self, library: Library) -> str:
        """Read recorded stage outcomes separately from recovery capability claims."""
        if self.flight_number is not None:
            flight = library.flight(self.flight_number)
            return (
                f"Booster: {flight.booster_outcome or 'Unknown'}\n\n"
                f"Ship: {flight.ship_outcome or 'Unknown'}"
            )
        return self.recovery


def load_examples(library: Library, data_dir: Path = DATA_DIR) -> list[LaunchExample]:
    """Load completed examples from the data shipped with the library.

    This uses the library's data location so both wheels and browser mounts
    work without a repository or Markdown files around them.
    """
    entries = yaml.safe_load((data_dir / "launch-examples.yaml").read_text())
    examples = [
        LaunchExample.model_validate({"key": key, **entry}) for key, entry in entries.items()
    ]
    for example in examples:
        example.launch_date(library)
        if (
            example.flight_number is not None
            and not library.flight(example.flight_number).has_flown
        ):
            raise ValueError(f"{example.name} is not a completed flight")
    return examples
