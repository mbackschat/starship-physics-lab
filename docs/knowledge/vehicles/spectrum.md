---
type: Vehicle
title: Spectrum
description: Isar Aerospace's orbital small launcher and a candidate awaiting model inputs.
tags: [spectrum, isar-aerospace, small-launcher, propane]
sources:
  - id: isar-f1-investigation
    resource: ../../../raw/2026-09-30-isar-first-flight-investigation.md
    title: Isar first-flight failure investigation
    last_modified: 2026-09-30
  - id: esa-contracts
    resource: ../../../raw/2026-09-30-esa-launcher-challenge.md
    title: ESA European Launcher Challenge contracts
    last_modified: 2026-09-30
  - id: isar-f2
    resource: ../../../raw/2026-09-30-isar-spectrum-flight-2.md
    title: Isar Aerospace mission updates
    last_modified: 2026-09-30
  - id: golem-spectrum
    resource: ../../../raw/2026-09-30-golem-spectrum-research-notes.md
    title: Spectrum qualification flight analysis, both pages
    last_modified: 2026-09-30
  - id: heise-spectrum
    resource: ../../../raw/2026-09-30-heise-spectrum-research-notes.md
    title: heise qualification launch report
    last_modified: 2026-09-30
  - id: br-spectrum
    resource: ../../../raw/2026-09-30-br-spectrum-research-notes.md
    title: BR24 Spectrum orbital flight report
    last_modified: 2026-09-30
generated: {by: codex, at: 2026-09-30T00:00:00Z}
status: stable
stale_after: 2026-12-31
provenance: published
feeds:
- target: data/launch-examples.yaml#spectrum_f2
  asserts:
    date: 2026-09-05
    payload_t: null
    capacity_claims:
    - low_t: 1.0
      destination: LEO; altitude/inclination unspecified
      recovery: Expendable
      variant: Spectrum
      source: https://www.esa.int/Enabling_Support/Space_Transportation/First_contracts_kick_off_European_Launcher_Challenge
---

# Spectrum

Spectrum reached orbit on its second flight from Andøya on 5 September 2026. Isar's [September 9 update](https://isaraerospace.com/mission-updates-overview) confirms release of all customer payloads. This resolves heise's earlier uncertainty about deployment; the reports describe different information cutoffs, not contrary outcomes.

Golem describes a two-stage expendable rocket using propane/oxygen and carbon-fiber structure. Its stated LEO and sun-synchronous capacities are operator capability claims, not the mass flown on the qualification mission. The second page discusses dedicated small-launch flexibility and possible future reuse; it does not establish a reusable Spectrum variant.

## First-flight failure and production claims

BR describes the first flight's ending as planned. Isar's [investigation](https://isaraerospace.com/news-ticker/first-test-flight-update) instead identifies unintended vent-valve opening and loss of attitude control during the roll manoeuvre; flight termination was then commanded about 30 seconds after launch. A deliberate safety response does not make the initiating malfunction intentional.

[ESA's contract announcement](https://www.esa.int/Enabling_Support/Space_Transportation/First_contracts_kick_off_European_Launcher_Challenge) supplies operator geometry and capacity claims, with payments conditional on milestones. The reported factory production capacity is not an observed launch cadence. Neither funding nor advertised payload establishes qualification-flight cargo mass.

## Modelling decision

**Include in the knowledge base; defer a simulation preset.** Spectrum adds a European small-launch example and a different propellant choice to the teaching material. Orbit insertion is now observed, making it more than a proposed launcher. Its mission niche also prevents treating every small rocket as a scaled-down competitor for bulk Starlink launches.

The reviewed sources do not provide a supported dry/propellant mass split for both stages, flight-average specific impulses or a measured qualification cargo mass. Filling those gaps just to reproduce an advertised payload would assume the answer. A preset needs those inputs and a stated reference orbit first. No vehicle preset is added. This page feeds the dated completed-launch reference snapshot, not a numerical vehicle model.
