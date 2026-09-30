---
type: Vehicle
title: Zhuque-3
description: An orbital methalox launcher with demonstrated downrange recovery and unresolved calibration inputs.
tags: [zhuque-3, landspace, methalox, recovery]
sources:
  - id: landspace-y2
    resource: ../../../raw/2026-09-30-landspace-zhuque3-y2.md
    title: LandSpace Zhuque-3 Y2 mission report
    last_modified: 2026-09-30
  - id: landspace-products
    resource: ../../../raw/2026-09-30-landspace-product-specifications.md
    title: LandSpace current product specifications
    last_modified: 2026-09-30
  - id: xinhua-zq3
    resource: ../../../raw/2026-09-30-xinhua-zhuque3-y2.md
    title: Xinhua Zhuque-3 Y2 launch and recovery report
    last_modified: 2026-09-30
  - id: golem-zq3
    resource: ../../../raw/2026-09-30-golem-zhuque3-research-notes.md
    title: Golem Zhuque-3 analysis, all three pages
    last_modified: 2026-09-30
  - id: ars-reuse
    resource: ../../../raw/2026-09-30-ars-chinese-reuse-research-notes.md
    title: Ars Technica Chinese booster recovery report
    last_modified: 2026-09-30
generated: {by: codex, at: 2026-09-30T00:00:00Z}
status: stable
stale_after: 2026-11-30
provenance: published
feeds:
- target: data/launch-examples.yaml#zhuque3_y2
  asserts:
    date: 2026-08-19
    payload_t: null
    capacity_claims:
    - low_t: 21.3
      destination: 450 km LEO; inclination unspecified
      recovery: Expendable
      variant: Current B-engine product configuration
      source: https://www.landspace.com/product.html?mao=1
    - low_t: 18.3
      destination: 450 km LEO; inclination unspecified
      recovery: Downrange landing
      variant: Current B-engine product configuration
      source: https://www.landspace.com/product.html?mao=1
    - low_t: 12.5
      destination: 450 km LEO; inclination unspecified
      recovery: Return to launch site
      variant: Current B-engine product configuration
      source: https://www.landspace.com/product.html?mao=1
---

# Zhuque-3

[Xinhua](https://english.news.cn/20260819/ffd1899a335a4819b4bb87e12443d4f1/c.html) reports orbital delivery of Honghu-03 and a successful first-stage landing on land. Liftoff was 19 August 2026 in Beijing time, corresponding to the previous UTC date. Date differences between Chinese and American reports should not be treated as different launches.

The flown launcher uses methane/oxygen and stainless-steel stages. Its downrange landing makes it relevant to the project's recovery-budget comparison. A recovered booster is evidence for recovery; inspection, reflight and routine economical reuse are further claims requiring their own evidence.

## Keep the configurations distinct

The current Zhuque-3 and the proposed Zhuque-3E do not share all performance specifications. Golem's current gross-mass reports disagree, and some vacuum-engine performance is explicitly estimated. Advertised payload also depends on whether recovery is downrange, back at the launch site, or omitted. Do not combine an upgrade's payload claim with today's engine and stage specifications.

All three Golem pages were read, including the engine and nozzle discussion. Their proposed cost and durability advantages over Falcon 9 remain assessments rather than measured fleet economics.

The [current manufacturer product page](https://www.landspace.com/product.html?mao=1) names TQ-12B/TQ-15B engines and a 450 km reference orbit, advertising 21.3 t expendable, 18.3 t with downrange recovery and 12.5 t with return to launch site. Those are configuration-specific claims, not the mass delivered by Y2 or specifications automatically applicable to its A-series engines. Ars's roughly 8 t current recovered-capacity description and Golem's roughly 13–14 t do not establish the same recovery/orbit frame. Their differing current gross masses also remain unresolved.

LandSpace's separate TQ-12A listing gives 293 s sea-level specific impulse versus Golem's 292 s; the difference may reflect rounding or configuration, but the reviewed material does not settle it. Estimates for vacuum performance must retain their qualification.

A landing-engine thrust balance constrains the total mass being supported, including residual propellant. It does not independently determine dry mass. Golem's hover-based mass discussion therefore cannot supply the missing stage dry mass without a residual-propellant estimate.

The [operator Y2 report](https://www.landspace.com/news-detail.html?itemid=76) confirms deployment of Honghu-03 and the completed landing sequence, including powered reentry and landing-leg deployment. It reports changes to return control, thermal protection and landing-engine operation following the first mission. These are useful recovery evidence; they establish neither reflight nor satellite mass.

## Why it matters here

**Include in the knowledge base; prioritize further research before a simulation preset.** It is a useful comparison for methalox propulsion, steel structures and the cost of downrange versus launch-site recovery. The sources lack a supported stage dry/propellant mass split, a current complete engine-performance set and the mass of the satellite actually flown. Its feed supplies a dated launch reference snapshot. A numerical vehicle-model feed awaits those inputs and a comparable mission frame.
