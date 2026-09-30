"""Assess which parts of the pre-registration Flight 14 can currently test.

Run: uv run python studies/flight-14-comparison/run.py
Out: studies/flight-14-comparison/out/flight-14-comparison.{md,csv}
"""

from labbook import Col, Quantity, beside, save_data, save_table, table
from labbook.casestudy import ESTIMATES, payload_curve
from labbook.units import METRIC
from rocketry.library import load
from rocketry.vehicle import LEO_MISSION_DELTA_V

lib = load()
flight = lib.flight(14)
print(f"Flight {flight.number}: {flight.date}; reached orbit: {flight.reached_orbit}")
print(f"Cargo: {flight.payload_description}")
print(f"Trajectory: {flight.trajectory}")
print(f"Booster: {flight.booster_outcome}")
print(f"Ship: {flight.ship_outcome}")
print(f"Recorded cargo mass: {flight.payload_t}")

points = payload_curve(lib, flight.vehicle, [estimate.dry_mass_t for estimate in ESTIMATES])
rows = [
    {
        "label": estimate.label,
        "dry": point.dry_mass_t,
        "payload": point.payload_t,
        "in_orbit": point.mass_in_orbit_t,
    }
    for estimate, point in zip(ESTIMATES, points, strict=True)
]
report = table(
    rows,
    [
        Col("label", "Dry mass assumption"),
        Col("dry", "Ship dry mass", Quantity.MASS, digits=0),
        Col("payload", "Model cargo ceiling", Quantity.MASS, digits=1),
        Col("in_orbit", "Model mass at capacity", Quantity.MASS, digits=1),
    ],
    formatter=METRIC,
    title=f"Pre-registration assumptions reproduced at {LEO_MISSION_DELTA_V:,.0f} m/s",
)
print(report)
if flight.payload_t is None:
    print("\nNo measured cargo mass is available: no numerical observation-minus-model gap.")
print("The achieved orbit and splashdown profile are not a matched reusable-capacity test.")
print("Total insertion mass is unpublished; the pre-registered total cannot yet be scored.")
print("The mass-at-capacity result is not a prediction for arbitrary test loads or burn margins.")
print("The 100 t reusable-payload question remains unresolved.")

out = beside(__file__)
save_table(report, "flight-14-comparison", out_dir=out)
save_data(rows, "flight-14-comparison", out_dir=out)
