---
type: Flight
title: Starship Flight 14
description: First orbital satellite delivery, with unpublished cargo mass and no recovered stages.
tags: [starship, flight-test, block-3, starlink, orbital]
sources:
  - id: spacex-f14
    resource: ../../../raw/2026-09-30-spacex-flight-14-research-notes.md
    title: SpaceX Flight 14 operator recap
    last_modified: 2026-09-30
  - id: golem-f14
    resource: ../../../raw/2026-09-30-golem-starship-flight-14-research-notes.md
    title: Golem Flight 14 report and evening update
    last_modified: 2026-09-30
  - id: ars-f14
    resource: ../../../raw/2026-09-30-ars-starship-flight-14-research-notes.md
    title: Ars Technica orbital delivery report
    last_modified: 2026-09-30
  - id: golem-plan
    resource: ../../../raw/2026-09-30-golem-starship-preflight-research-notes.md
    title: Revised preflight plan, both pages
    last_modified: 2026-09-30
  - id: spiegel-f14
    resource: ../../../raw/2026-09-30-spiegel-starship-falcon9-research-notes.md
    title: SPIEGEL analysis of orbital delivery and Falcon 9 transition
    last_modified: 2026-09-30
  - id: spacex-propulsion
    resource: ../../../raw/2026-09-30-spacex-flight-14-propulsion-review.md
    title: SpaceX phase-specific propulsion follow-up
    last_modified: 2026-09-30
  - id: heise-propulsion
    resource: ../../../raw/2026-09-30-heise-starship-propulsion-research-notes.md
    title: Heise propulsion report and checked source links
    last_modified: 2026-09-30
generated: {by: codex, at: 2026-09-30T00:00:00Z}
status: stable
stale_after: 2026-10-31
provenance: published
feeds:
  - target: data/launch-examples.yaml#starship_f14
    asserts:
      flight_number: 14
  - target: data/flights.yaml#14
    asserts:
      date: 2026-09-28
      date_precision: day
      payload_t: null
      payload_description: 26 operational Starlink V3 satellites; total cargo mass unpublished
      reached_orbit: true
      trajectory: low Earth orbit, reported approximately 262 x 275 km at about 30 degrees
      max_velocity_kmh: null
      provenance: published
---

# Flight 14

**Starship delivered satellites to orbit for the first time on 28 September 2026.** SpaceX's [operator recap](https://www.spacex.com/launches/starship-flight-14), read directly in a browser, confirms the date and deployment of all 26 Starlink V3 satellites. The September 29 date supplied during ingest does not match the launch date. B21 and S41 were the flown vehicles.

## What flew

Both stages were scheduled to splash down; the earlier tower-catch intention in the August capture was superseded. The ship lost a vacuum engine during ascent, compensated with a longer burn of its other engines, and reached orbit after a separate sea-level-engine relight. It later deorbited early and splashed down north of Hawaii. It broke apart after splashdown; no stage returned for reuse.

The recap confirms contact with all deployed satellites through optical links, ground antennas and user terminals. Checkout and orbit raising precede customer operations: deployment and contact do not by themselves establish completed commissioning. The shortened coast also means the original long-duration mission plan was not fully flown.

SpaceX says the booster exhausted its main-tank oxygen during the planned boostback test and deliberately activated flight termination after landing-burn shutdown. Its destruction must not be described as evidence of an unplanned terminal failure. The recap distinguishes engines that shut down during ascent from engines that did not relight; secondary reports' simple failure counts obscure that distinction.

The [propulsion follow-up](../../../raw/2026-09-30-spacex-flight-14-propulsion-review.md) confirms that controllers assessed the sea-level engines as healthy before orbital insertion. The failed ascent engine was a vacuum variant. Successful subsequent burns do not resolve that failure's cause. Heise's lunar-mission discussion adds [reliability context](../engines/raptor-3.md#flight-evidence-and-lunar-mission-relevance), rather than a new measured capacity or a confirmed programme delay.

Golem reports an approximately 262 × 275 km orbit reaching latitudes near 30°; Ars gives about 276 km altitude. Their insertion-burn durations differ slightly. Keep these as approximate reporting rather than exact orbital elements or measured thrust histories. SpaceX's page still lists the original approximate timeline, including the long coast that was curtailed: planned event times are not observed telemetry.

## What remains unmeasured

**SpaceX's recap supplies a satellite count, not a cargo mass.** Applying the historical [Starlink V3 unit estimate](../concepts/starlink-v3.md) would give about 44.3 t. Ars's rounded unit estimate would instead imply about 52 t. Neither establishes the current satellites' mass, nor that this was a maximum load. `payload_t` therefore remains null while `reached_orbit` is true; a successful flight does not make every field known.

These conditional masses exceed the model's default capacity at the article's dry-mass assumption. That is a reason to investigate the mass, orbit, propellant loads and recovery reserves, rather than describe the flight as confirming the article or silently retune the library. The [separate postflight study](../../../studies/flight-14-comparison/finding.md) assesses the August prediction without rewriting it.

The specific question in chapter 7 remains unresolved: **can the modelled reusable Block 3 configuration carry 100 t?** Orbital delivery has now been established, but its maximum reusable cargo capacity and the ship's dry mass have not.

The completed-launch reference page reads the date, manifest, trajectory and stage outcomes from this flight's existing data row. Its dated contextual claims remain separate from modelled capacity.
