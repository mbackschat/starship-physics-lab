---
type: Engine
title: Raptor 3
description: SpaceX's full-flow staged-combustion methalox engine, in its third generation.
tags: [raptor, spacex, methalox, engine]

sources:
  - id: physics-ref
    resource: ../../physics-reference.md
    title: Rocket Physics Reference, section 5.1
    last_modified: 2026-08-16
  - id: spacex-2024
    resource: https://www.spacex.com/vehicles/starship/
    title: SpaceX, Raptor specifications, August 2024
    last_modified: 2026-08-16
  - id: reuters-propulsion
    resource: ../../../raw/2026-09-30-reuters-starship-propulsion-research-notes.md
    title: Reuters reliability assessment, read through credited syndication
    last_modified: 2026-09-30
  - id: nasa-engine-tests
    resource: ../../../raw/2026-09-30-nasa-raptor-hls-tests.md
    title: NASA historical HLS engine tests
    last_modified: 2026-09-30
  - id: nasa-architecture
    resource: ../../../raw/2026-09-30-nasa-artemis-test-architecture.md
    title: NASA announced Artemis test architecture
    last_modified: 2026-09-30
  - id: spacex-propulsion
    resource: ../../../raw/2026-09-30-spacex-flight-14-propulsion-review.md
    title: SpaceX Flight 14 propulsion follow-up
    last_modified: 2026-09-30

generated: { by: claude-opus-5, at: 2026-08-16T00:00:00Z }

status: stable
stale_after: 2026-11-30

provenance: published
feeds:
  - target: data/engines.yaml#raptor_3
    asserts:
      thrust_sl_tf: 280.0
      thrust_vac_tf: 268.0
      isp_sl_s: 327.0
      isp_vac_s: 350.0
      mass_kg: 1525.0
      min_throttle: 0.40
  - data/engines.yaml#raptor_3_vacuum
---

# Raptor 3

Full-flow staged combustion, burning liquid methane and liquid oxygen. Two variants fly: a sea-level engine with a compact nozzle, and a vacuum engine whose nozzle is too large to run in atmosphere.

## What the library holds

| | Sea level | Vacuum |
|---|---:|---:|
| Thrust, sea level | 280 tf | not startable |
| Thrust, vacuum | 268 tf | see `data/engines.yaml` |
| Isp, sea level | 327 s | not applicable |
| Isp, vacuum | 350 s | higher, from the larger nozzle |
| Mass | 1,525 kg | |
| Minimum throttle | 40 % | |

Derived from the published Super Heavy Block 3 stack thrust of 80.8 MN across 33 engines.

## Two things worth knowing

**It flies throttled.** At liftoff Raptor 3 runs at roughly 250 tf, about 89 % of its 280 tf rating. Quoting the rating as if it were the liftoff thrust overstates a Super Heavy's thrust-to-weight ratio.

**Sources disagree on sea-level Isp by 3 seconds.** Wikipedia lists 330 s for the Block 3 stack; the source article uses 327 s, which is the Raptor 2 figure. The library takes 327 s, the conservative reading. Three seconds is about 1 %, comfortably inside this project's stated precision target, but it propagates into every delta-v computed from this engine and is worth knowing when a number lands 1 % from where a source says it should.

## Why specific impulse is in seconds

It is the same number in metric and US customary, which is exactly why engineers quote it that way, and why this project never converts it. See the glossary chapter.

## Flight evidence and lunar-mission relevance

[Flight 12](../flights/flight-12.md) and [Flight 14](../flights/flight-14.md) had ship vacuum-engine losses during ascent; [Flight 13](../flights/flight-13.md) completed its ship ascent on all engines. Ground scrubs, ascent shutdowns and failed relights are different observations. Counting them together would not establish a per-engine failure probability.

The [Reuters assessment](../../../raw/2026-09-30-reuters-starship-propulsion-research-notes.md) leaves isolated hardware failure versus a broader design problem unresolved. Heise draws on that reporting, so the two articles are not independent confirmation. Neither establishes a delay caused by Flight 14.

[NASA's historical tests](../../../raw/2026-09-30-nasa-raptor-hls-tests.md) explain the engineering relevance: HLS uses both Raptor variants, and long coasts require cold-start performance beyond a short orbital demonstration. Those tests predate the current flight configuration. NASA's [revised architecture](../../../raw/2026-09-30-nasa-artemis-test-architecture.md) includes Earth-orbit docking and integrated propulsion tests before the lunar landing.

**Model boundary:** this lab calculates performance under its engine assumptions; it does not simulate fault probabilities, component degradation, or HLS qualification. The reports add reliability evidence, not replacement thrust, specific-impulse or mass inputs.

## What would change this page

A published Raptor 3 specification from SpaceX with sea-level Isp stated directly, which would settle the 327 versus 330 question. Or Raptor 4, which is announced but has no figures attached.
