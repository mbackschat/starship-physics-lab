# Starship staging infographic

## How to use this file

This document separates three kinds of information so that a new rendering or a changed estimate does not erase the communication design that made the approved poster work.

| Layer | Changes when | Contents |
|---|---|---|
| Stable idea and visual design | The audience, teaching goal or visual concept changes | Audience question, takeaway, topology, focal mechanism, visual grammar and durable exclusions |
| Current physics input | A verified source, model result or provenance judgment changes | Dated source anchors, exact values, labels, relationships and accuracy locks |
| Generation record | A raster is generated, corrected or compressed | Compiled prompt, accepted output, dimensions, generation mode and QA corrections |

Update the narrowest layer that owns a change. After changing the physics input, recompile the prompt from the stable and current layers before regenerating the raster.

## Prerequisite

Regeneration, refinement or conversion requires mbackschat's [`infographic-bytebytego-style` skill](https://github.com/mbackschat/coding-setup/tree/main/skills/infographic-bytebytego-style) from the [`coding-setup` repository](https://github.com/mbackschat/coding-setup). Make the skill available to the generating agent before using this file; it owns content mapping, layout selection, prompt compilation, visual QA and deterministic WebP delivery.

This is an authoring-only dependency. It is not required to install, run, test, build or deploy Starship Physics Lab.

## Stable infographic brief

### Purpose

This document records the approved inputs for generating and refining the Starship staging poster. It is the regeneration source for the raster under `docs/images/`; it is not a second physics contract.

For the exact approved pixels, use the [full-resolution PNG master](images/starship-staging-infographic.png). Image generation is stochastic, so regeneration produces an equivalent poster rather than a pixel-identical copy.

### Audience and communication goal

The audience is spaceflight enthusiasts who understand that a rocket stages and that orbit requires speed, but who do not need to know the rocket equation before reading the poster.

The poster asks: **Why does Starship's payload depend so strongly on its staging split and uncertain ship mass?**

Ten-second takeaway: **Raptor is not the bottleneck. Starship stages early, so ship dry mass competes directly with payload.**

The reader should leave with three ideas:

1. Ship dry mass is contested, and each extra tonne displaces roughly one tonne of payload once orbital mass is fixed.
2. Super Heavy contributes an unusually small share of ideal delta-v, leaving the ship to do most of the work.
3. Reuse propellant is carried uphill and must remain visible in every mass composition.

### Visual contract

- Use case: `infographic-diagram`.
- Deliverables: a full-resolution PNG archival master, a full-dimension WebP delivery sibling, the existing deterministic 640-pixel PNG thumbnail and its WebP delivery sibling.
- Canvas: portrait, approximately 2:3, with one continuous white sheet, a thin rounded black outer border and six stacked sections.
- Header: large bold left-aligned title with a short colored vertical rule; no introductory paragraph.
- Section system: black pill-shaped headers, one job per panel and a clear top-to-bottom reading order.
- Illustration system: crisp vector-like educational graphics with flat fills, thick dark outlines, rounded panels, compact front-facing objects and almost no shading.
- Color: white or faintly tinted ground, black text and borders, restrained mint, sky blue, violet, warm yellow and coral accents with one semantic role per color inside a panel.
- Typography: clean sans-serif, short horizontal labels, visually strong numbers and smaller but legible assumptions and provenance.
- Comparison policy: align like quantities on shared baselines and end each comparison with one conclusion badge or bar.
- Durable exclusions: no ByteByteGo or SpaceX logo, watermark, copied illustration, gradient, blurred shadow, photorealism, glossy 3D art, decorative space scene, unsupported claim or loaded verdict.

The shared skill owns the reusable visual system. Do not copy it back into this repository as another local skill.

### Stable panel structure

| Panel | Job | Conclusion |
|---|---|---|
| 1. The load-bearing unknown | Compare orbital-mass compositions under two ship dry-mass assumptions | Ship mass and cargo trade almost one for one |
| 2. Why speed gets expensive | Introduce the exponential cost behind the rocket equation | Equal speed steps need exponentially more propellant |
| 3. Starship stages early | Compare the staging split with Falcon 9 | The ship must do most of the work |
| 4. Move the split, move the payload | Show the controlled staging sweep and the separate redesign result | Payload rises when more velocity moves to the booster |
| 5. Reuse is paid for uphill | Keep booster and ship recovery propellant visible | Recovery reserves consume ascent mass |
| 6. What the project verified | Report confirmations and corrections together | Corrections do not change the staging conclusion |

## Current physics input — 2026-09-02

### Verification sources

The exact copy below was checked against:

- [Physics reference](physics-reference.md)
- [Article verification study](../studies/article-verification/finding.md)
- [Staging split study](../studies/staging-split/finding.md)
- [Starship V3 knowledge page](knowledge/vehicles/starship-v3.md)
- [Super Heavy V3 knowledge page](knowledge/vehicles/super-heavy-v3.md)
- [Rocket equation knowledge page](knowledge/concepts/the-rocket-equation.md)
- [Staging knowledge page](knowledge/concepts/staging.md)
- [Reuse knowledge page](knowledge/concepts/reuse.md)

Run the `review-physics` workflow before changing any number. Do not treat the 220 t ship dry mass as measured; it is contested and reconstructed from Flight 13.

### Canvas and title

Title: **Why Starship's Payload Hinges on Staging**

Subtitle: **The rocket equation, one unknown mass, and a 2.2× payload gap**

### 1. The load-bearing unknown

Header: **THE LOAD-BEARING UNKNOWN**

Show one bar labelled **≈300 t reaches orbit** and two aligned compositions:

- **220 t dry ship + ≈38 t recovery propellant → 38 t payload**
- **160 t dry ship + ≈28 t recovery propellant → 109 t payload**

Add a **CONTESTED** badge to the dry-mass assumption.

Conclusion: **Ship mass and cargo trade almost one for one.**

The compositions total 296 to 297 t, rounded to ≈300 t in the headline. Do not omit recovery propellant, because the visible parts would no longer add to the total.

### 2. Why speed gets expensive

Header: **WHY SPEED GETS EXPENSIVE**

Show `Δv = vₑ · ln(m₀ / m_f)` beside four equal speed steps with exponentially growing propellant blocks:

- **1× → 1 t**
- **2× → 3 t**
- **3× → 7 t**
- **4× → 15 t**

Caption: **Equal speed steps. Exponentially more propellant.**

### 3. Starship stages early

Header: **STARSHIP STAGES EARLY**

Compare aligned two-stage rockets:

- **STARSHIP V3**, **2.28 : 1**, **6,000 km/h**
- **FALCON 9**, **3.70 : 1**, **8,000 km/h**

Callout: **Super Heavy: 30% of ideal Δv**

Conclusion: **The ship must do most of the work, and its mass competes with cargo.**

### 4. Move the split, move the payload

Header: **MOVE THE SPLIT, MOVE THE PAYLOAD**

Draw a simple hump-shaped staging sweep from **6,000 km/h** to **16,000 km/h**. Mark **6,000 km/h (current)** and **≈11,500 km/h (optimum)**.

Primary badge: **2.2× PAYLOAD AT OPTIMUM**

Secondary badge: **10,000 km/h redesign: ≈110 t**

Note: **Controlled sweep and redesign use related, not identical, assumptions.**

The 2.2× result comes from the controlled staging study. The ≈110 t result is the article's redesign reproduced independently. Do not present them as the same calculation.

### 5. Reuse is paid for uphill

Header: **REUSE IS PAID FOR UPHILL**

Split **3,650 t propellant** into **3,320 t ascent** and **≈330 t return**. Label the return path **1,800 m/s boostback** and **600 m/s landing**. Beside it, show a ship tank labelled **≈38 t deorbit + landing**.

### 6. What the project verified

Header: **WHAT THE PROJECT VERIFIED**

Primary badge: **61 / 64 numbers reproduce within 2%**

Correction rows:

- **2,380 m/s, not 2,428**
- **22–25 t burn; 30 t is a padded reserve**
- **0.766 g vs 0.704 g at T+40 s**

Caption: **The corrections do not change the staging conclusion.**

### Conclusion and footer

Conclusion bar: **Raptor is not the bottleneck. The staging split is. Dry mass decides the payload.**

Footer: **Source: Golem.de article + independent Starship Physics Lab model**

### Accuracy and tone locks

- Keep every unit attached to its value.
- Distinguish contested and modelled values from measurements.
- Do not say the 100 t claim is disproved before an orbital payload flight measures it directly.
- Do not reuse the source article's loaded verdicts.
- Do not add future-flight, cost or economic claims.
- Do not use ByteByteGo or SpaceX logos.

## Generation record

- Accepted archival master: [starship-staging-infographic.png](images/starship-staging-infographic.png)
- Accepted browser derivative: [starship-staging-infographic.webp](images/starship-staging-infographic.webp)
- README thumbnail source: [starship-staging-infographic-640w.png](images/starship-staging-infographic-640w.png)
- README delivery thumbnail: [starship-staging-infographic-640w.webp](images/starship-staging-infographic-640w.webp)
- Generation mode: built-in image generation, followed by one targeted correction.
- Accepted dimensions: 1024 × 1536 pixels for the PNG and WebP.
- WebP delivery: the 1024 × 1536 derivative is 196,344 bytes and the 640 × 960 thumbnail is 143,656 bytes. Both were generated through the shared skill's deterministic 200,000-byte target, decoded at their source dimensions and verified below its 260,000-byte ceiling.
- Provenance: retain the PNG as the archival master; the WebP derivative does not carry the PNG's embedded C2PA Content Credentials manifest and must be signed separately if derivative provenance becomes a requirement.
- QA history: the first render omitted recovery propellant from both orbital-mass compositions. The accepted correction added it so the visible parts agree with the ≈300 t total. Preserve that correction in every regeneration.

### Compiled regeneration prompt — 2026-09-02

```text
Use case: infographic-diagram
Asset type: portrait scientific and engineering infographic
Primary request: Create an original polished technical infographic explaining why Starship's payload depends on its staging split and uncertain ship dry mass, using a clean ByteByteGo-inspired information-design language without copying an existing poster or using the ByteByteGo or SpaceX logo, wordmark or watermark.
Audience: Spaceflight enthusiasts who understand staging and orbit but do not need prior knowledge of the rocket equation.
Ten-second takeaway: Raptor is not the bottleneck. Starship stages early, so ship dry mass competes directly with payload.
Exact title: "Why Starship's Payload Hinges on Staging"
Exact subtitle: "The rocket equation, one unknown mass, and a 2.2× payload gap"
Canvas and header: Portrait, approximately 2:3, high resolution, one continuous white sheet, thin rounded black outer border, large bold sans-serif title at top left with a short colored vertical rule, and six stacked sections. Keep the opposite header corner clean.
Primary information structure: Use a sequential six-panel storyboard as the single dominant layout. Read top to bottom. Give every panel one mechanism, comparison, consequence or evidence job. Use black capsule headers, flat technical illustrations, thick dark outlines, rounded panels, short horizontal labels and generous white space.
Panel 1 exact content: Header "THE LOAD-BEARING UNKNOWN". One bar "≈300 t reaches orbit". First composition "220 t dry ship + ≈38 t recovery propellant → 38 t payload". Second composition "160 t dry ship + ≈28 t recovery propellant → 109 t payload". Add a "CONTESTED" badge to the dry-mass assumption. Conclusion "Ship mass and cargo trade almost one for one." Align both compositions and keep recovery propellant visible so each adds to 296–297 t, rounded to ≈300 t.
Panel 2 exact content: Header "WHY SPEED GETS EXPENSIVE". Formula "Δv = vₑ · ln(m₀ / m_f)". Four equal speed steps with exponentially growing propellant blocks: "1× → 1 t", "2× → 3 t", "3× → 7 t", "4× → 15 t". Caption "Equal speed steps. Exponentially more propellant."
Panel 3 exact content: Header "STARSHIP STAGES EARLY". Compare aligned two-stage rockets: "STARSHIP V3", "2.28 : 1", "6,000 km/h" and "FALCON 9", "3.70 : 1", "8,000 km/h". Callout "Super Heavy: 30% of ideal Δv". Conclusion "The ship must do most of the work, and its mass competes with cargo."
Panel 4 exact content: Header "MOVE THE SPLIT, MOVE THE PAYLOAD". Draw one simple hump-shaped staging sweep from "6,000 km/h" to "16,000 km/h". Mark "6,000 km/h (current)" and "≈11,500 km/h (optimum)". Primary badge "2.2× PAYLOAD AT OPTIMUM". Secondary badge "10,000 km/h redesign: ≈110 t". Note "Controlled sweep and redesign use related, not identical, assumptions." Do not present the controlled sweep and redesign as the same calculation.
Panel 5 exact content: Header "REUSE IS PAID FOR UPHILL". Split "3,650 t propellant" into "3,320 t ascent" and "≈330 t return". Label the return path "1,800 m/s boostback" and "600 m/s landing". Beside it show a ship tank "≈38 t deorbit + landing".
Panel 6 exact content: Header "WHAT THE PROJECT VERIFIED". Primary badge "61 / 64 numbers reproduce within 2%". Correction rows "2,380 m/s, not 2,428", "22–25 t burn; 30 t is a padded reserve", and "0.766 g vs 0.704 g at T+40 s". Caption "The corrections do not change the staging conclusion."
Conclusion bar exact content: "Raptor is not the bottleneck. The staging split is. Dry mass decides the payload."
Footer exact content: "Source: Golem.de article + independent Starship Physics Lab model"
Visual language: Crisp vector-like educational graphics, white or faintly tinted ground, black text and borders, restrained mint, sky blue, violet, warm yellow and coral accents, flat fills, compact front-facing objects and almost no shading. Align like quantities and use one semantic role per color inside each panel. Make numbers stronger than their units and keep assumptions and provenance smaller but legible.
Accuracy locks: Keep every unit attached. Mark the 220 t dry mass as contested rather than measured. Keep modelled values distinct from measurements. Do not claim that the 100 t payload is disproved before an orbital payload flight measures it directly. Do not add future-flight, cost or economic claims. Preserve recovery propellant in both orbital-mass compositions.
Avoid: no copied composition, logo, wordmark, watermark, gradients, blurred shadows, photorealism, glossy 3D art, decorative space scenery, unsupported claim, loaded verdict, tiny paragraph, invented label, duplicated text, random arrow or ambiguous connector.
```

### Stable regeneration and refinement procedure

1. Run `review-physics` before changing any factual value or provenance label.
2. Regenerate from the complete compiled prompt; do not ask image generation to read source documents or infer missing physics.
3. Save new candidates non-destructively with a `-v2`, `-v3` suffix unless replacement was explicitly requested.
4. Inspect the full-size raster and thumbnail for every label, number, unit, equation, proportion, arrow, section order and conclusion.
5. Refine one defect at a time and preserve the canvas, layout, palette, icon family, title placement and unaffected content.
6. Accept the PNG as the archival master only after the complete poster passes QA, then let the shared skill create and verify its WebP sibling deterministically.

### Current acceptance checklist

- [ ] The title, subtitle and six panel headers are exact and appear once.
- [ ] Every number retains its unit, sign and provenance status.
- [ ] Both orbital-mass compositions include recovery propellant and agree with the ≈300 t headline.
- [ ] The controlled staging sweep and 10,000 km/h redesign remain visibly distinct calculations.
- [ ] The poster reports article confirmations and corrections together without loaded language.
- [ ] The conclusion, units and smallest labels remain legible at README display size.
- [ ] No unauthorized logo, watermark, copied illustration or unsupported claim appears.
- [ ] The WebP sibling decodes, preserves the PNG dimensions and is no larger than 260,000 bytes.
