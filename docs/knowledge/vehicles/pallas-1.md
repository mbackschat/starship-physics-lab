---
type: Vehicle
title: Pallas-1
description: Galactic Energy's orbital kerolox launcher, with recovery still a development objective.
tags: [pallas-1, galactic-energy, kerolox, recovery]
sources:
  - id: ge-postflight
    resource: ../../../raw/2026-09-30-pallas1-postflight-sequence.md
    title: Galactic Energy postflight mission sequence
    last_modified: 2026-09-30
  - id: ge-pallas
    resource: ../../../raw/2026-09-30-galactic-energy-pallas1-debut.md
    title: Galactic Energy maiden-flight report and follow-up
    last_modified: 2026-09-30
  - id: ars-roundup
    resource: ../../../raw/2026-09-30-ars-rocket-report-pallas1-research-notes.md
    title: Ars Rocket Report before Pallas-1's debut
    last_modified: 2026-09-30
generated: {by: codex, at: 2026-09-30T00:00:00Z}
status: stable
stale_after: 2026-12-31
provenance: published
feeds:
- target: data/launch-examples.yaml#pallas1_debut
  asserts:
    date: 2026-09-01
    payload_t: null
    capacity_claims:
    - low_t: 5.0
      high_t: 7.0
      destination: LEO; altitude/inclination unspecified
      recovery: Not specified for this market-capability range
      variant: Pallas-1; optional upper-stage configuration not resolved by this claim
      source: https://www.galactic-energy.cn/index.php/En/Show/cid/24/aid/276
---

# Pallas-1

The August roundup's prospective debut is now historical. Galactic Energy's [September 4 report](https://www.galactic-energy.cn/index.php/En/Show/cid/24/aid/276) confirms orbital insertion on 1 September 2026 at 10:00 Beijing time. Its [September 22 follow-up](https://www.galactic-energy.cn/index.php/En/Show/cid/24/aid/277) places first-stage recovery in subsequent development steps. It has flown to orbit; booster recovery and repeated reuse remain intentions.

The baseline is a two-stage kerosene/oxygen rocket with seven CQ-50 engines on the first stage. The optional upper stage is a separate configuration. Here “parallel” engines means an engine cluster on one stage, not parallel burning of separate booster and core stages; it does not imply the library's `parallel_burn` modelling limit.

## Why it matters here

The operator's September 22 account describes satellite separation, upper-stage propellant management, pressurization and engine precooling associated with preparation for a second ignition, then passivation and deorbit. Preparation is not a report of an actual second engine firing. Upper-stage disposal also supplies no evidence of booster recovery.

**Include in the knowledge base; defer a simulation preset.** It adds a modern kerolox comparison to the methalox recovery candidates and avoids implying that all new reusable vehicles choose methane. However, the operator's gross mass and market payload claims do not supply the per-stage masses and efficiencies needed for calibration. The debut's cargo mass is not established by the reviewed operator report. Its feed supplies a dated launch reference snapshot; no calibrated vehicle preset is claimed, and recovery targets remain distinct from demonstrated capability.
