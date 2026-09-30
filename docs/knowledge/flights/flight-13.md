---
type: Flight
title: Starship Flight 13
description: First operational satellite deployment, and the relight used to infer total mass.
tags: [starship, flight-test, block-3, starlink]

sources:
  - id: spacex-propulsion
    resource: ../../../raw/2026-09-30-spacex-flight-13-propulsion-review.md
    title: SpaceX Flight 13 propulsion and deployment recap
    last_modified: 2026-09-30
  - id: heise-history
    resource: ../../../raw/2026-09-30-heise-starship-propulsion-research-notes.md
    title: Heise propulsion report and historical source links
    last_modified: 2026-09-30
  - id: wiki-f13
    resource: ../../../raw/2026-08-16-wikipedia-starship-flight-13.md
    title: Starship flight test 13
    last_modified: 2026-08-16

generated: { by: claude-opus-5, at: 2026-08-16T00:00:00Z }

status: stable
stale_after: 2027-01-31

provenance: published
feeds:
  - target: data/flights.yaml#13
    asserts:
      date: 2026-07-24
      payload_t: 34.1
      reached_orbit: false
---

# Flight 13

24 July 2026, 22:51 UTC. Booster 20 and Ship 40, both Block 3.

The most informative flight so far, for two unrelated reasons.

## What happened

| Event | Time |
|---|---|
| Max q | T+0:58 |
| Hot-staging and separation | T+2:21 |
| Ship engine cutoff | T+8:05 |
| Satellite deployment | T+16:40 to T+27:39 |
| Raptor in-space relight | T+38:58 |
| Splashdown | T+1:05:21 |

**Booster:** lost. Only 10 of its 13 engines relit for the landing burn, and it was destroyed on impact in the Gulf of Mexico.

**Ship:** recovered. It splashed down in the Indian Ocean and stayed intact and operational after tipping over, a first, which let the heat shield and engines be inspected by drone afterwards.

The [operator recap](../../../raw/2026-09-30-spacex-flight-13-propulsion-review.md) confirms a complete ascent burn on all ship engines and a successful in-space relight. The earlier ignition scrub reported by Heise happened before this flight; it is not an ascent failure on the completed mission. The booster's landing relights remained incomplete.

## Why it matters: inferring mass from the relight

The in-space relight at T+38:58 lasted about 14 seconds. Its duration and reported speed change support a mass inference under assumptions about engine performance and the velocity frame.

A burn of known duration consumes a calculable mass of propellant if its thrust and specific impulse are known. The rocket equation can then infer total mass if the velocity change is the engine-produced change in a consistent frame. Here, thrust and efficiency are assumed; an observed scalar speed change cannot independently establish the engine's contribution.

The article's inputs imply a post-burn total of **242 to 259 t**. This is a conditional inference, not an independent measurement. Inferring dry mass additionally requires a residual-propellant assumption and assumes no cargo remains aboard. The thrust/flow basis and inference limits are recorded in [physics-reference.md](../../physics-reference.md) section 3.2 and the [Starship V3 page](../vehicles/starship-v3.md).

## Why it matters: the satellite unit mass

20 operational Starlink V3 satellites massing 34,100 kg gives **1.705 t per unit**.

That average is arithmetically consistent with [Flight 12](flight-12.md)'s mixed payload total. It is not an independent current specification: shared assumptions, simulators and disputed satellite types limit the comparison. [Flight 14](flight-14.md)'s satellite count therefore does not establish its cargo mass. See the [unit-mass page](../concepts/starlink-v3.md) for the conditional estimates.

## Still not orbit

Like every flight before it, this one was placed deliberately short of orbital velocity, about 500 km/h below. At the time, no Starship had delivered a payload to orbit. [Flight 14](flight-14.md) subsequently did so; its unpublished cargo mass and unmatched recovery profile leave maximum reusable payload unresolved.
