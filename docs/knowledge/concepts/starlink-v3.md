---
type: Payload
title: Starlink V3
description: Historical satellite-mass estimates and the limits of converting counts into cargo mass.
tags: [starlink, spacex, payload, derived]

sources:
  - id: starlink-operator-specs
    resource: ../../../raw/2026-09-30-starlink-v3-operator-specifications.md
    title: Starlink Version 3 operator specifications
    last_modified: 2026-09-30
  - id: wiki-f12
    resource: ../../../raw/2026-08-16-wikipedia-starship-flight-12.md
    title: Starship flight test 12
    last_modified: 2026-08-16
  - id: wiki-f13
    resource: ../../../raw/2026-08-16-wikipedia-starship-flight-13.md
    title: Starship flight test 13
    last_modified: 2026-08-16
  - id: spacex-f14
    resource: ../../../raw/2026-09-30-spacex-flight-14-research-notes.md
    title: SpaceX Flight 14 operator recap
    last_modified: 2026-09-30
  - id: ars-f14
    resource: ../../../raw/2026-09-30-ars-starship-flight-14-research-notes.md
    title: Ars Technica Flight 14 report
    last_modified: 2026-09-30

generated: { by: claude-opus-5, at: 2026-08-16T00:00:00Z }

status: stable
stale_after: 2026-10-31

provenance: derived
feeds:
  - target: data/flights.yaml#12
    asserts: {payload_t: 37.5}
  - target: data/flights.yaml#13
    asserts: {payload_t: 34.1}
---

# Starlink V3

Starship delivers these satellites, but a satellite count needs a supported mass for the flown variant before it can establish delivered cargo mass.

## The unit mass is derived, not published

**1.705 t per satellite.** SpaceX has not published a figure, so this comes from division:

| Flight | Units | Total mass | Implied unit mass |
|---|---:|---:|---:|
| [13](../flights/flight-13.md) | 20 operational | 34,100 kg | **1.705 t** |
| [12](../flights/flight-12.md) | 22 (20 simulators + 2 working) | 37,500 kg | 1.705 t |

The quotients are consistent, but that does not establish independent weighing: the totals could share an underlying mass assumption. Flight 12 also carried simulators and working satellites of disputed type. This is an arithmetic consistency check, not a current satellite specification.

Marked `derived` rather than `published` for exactly this reason. It is arithmetic on published totals, not a specification.

## Why it matters more than it looks

**[Flight 14](../flights/flight-14.md) delivered 26 satellites to orbit.** Its operator recap does not state their mass. Reusing the historical average would imply about 44.3 t, while Ars's rounded estimate would imply about 52 t. Those are conditional estimates, not a measured manifest; the flight's `payload_t` remains null.

The earlier statement that satellite count alone would discriminate between dry-mass estimates was too strong. A known delivered mass gives a lower bound on capability; a lightly loaded test flight cannot establish maximum capability. The [postflight study](../../../studies/flight-14-comparison/finding.md) applies that distinction to the [pre-registration](../../../studies/flight-14-prediction/finding.md).

## Network capacity is a different quantity

The [operator specifications](https://starlink.com/ls/updates/starlink-version-3-satellites) advertise 1 Tbps downlink and 160 Gbps uplink per V3 satellite, with six 400 Gbps optical links. These are aggregate network capabilities, not speeds guaranteed to an individual terminal. The advertised roughly twentyfold capacity per Starship launch is a design comparison, not a measured outcome of Flight 14. The same page describes larger solar arrays, antennas and modem capability but supplies no satellite mass; communications performance cannot fill the manifest's missing mass field.

## What could invalidate the historical mass estimate

**A change in the satellite itself.** Revisions or variant differences would invalidate applying an earlier average to a later satellite count. Consistent historical quotients do not prove stable masses across flights or establish the current variant's mass.

Recheck the moment a flight reports a count and a mass that do not divide to 1.705.

## A source disagreement worth knowing

Wikipedia's Flight 12 article calls the two working satellites modified Starlink **V2**; its List of Starship launches calls them **V3**. The count and total mass agree in both, so nothing here changes, but if it were V2 then the 22-unit corroboration above is really 20 V3 simulators plus 2 of something else, and it is weaker than it looks. Recorded rather than resolved.
