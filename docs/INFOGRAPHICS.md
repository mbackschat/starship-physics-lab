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

Regeneration, refinement or conversion requires mbackschat's [`infographic-bytebytego-style` skill](https://github.com/mbackschat/coding-setup/tree/main/skills/infographic-bytebytego-style) from the [`coding-setup` repository](https://github.com/mbackschat/coding-setup). Make the skill available to the generating agent before using this file; it owns content mapping, layout selection, prompt compilation, visual QA and verified AVIF delivery.

This is an authoring-only dependency. It is not required to install, run, test, build or deploy Starship Physics Lab.

## Stable infographic brief

### Purpose

This document records the approved inputs for generating and refining the Starship staging poster. It is the regeneration source for the raster under `docs/images/`; it is not a second physics contract.

For the accepted September 30 pixels, use the [full-resolution PNG master](images/starship-staging-infographic.png). The PNG and AVIF now carry the September 30 copy below. Image generation is stochastic, so regeneration produces an equivalent poster rather than a pixel-identical copy.

### Audience and communication goal

The audience is spaceflight enthusiasts who understand that a rocket stages and that orbit requires speed, but who do not need to know the rocket equation before reading the poster.

The poster asks: **Why does Starship's payload depend so strongly on its staging split and uncertain ship mass?**

Ten-second takeaway: **In this performance model, staging and dry mass constrain payload. Engine reliability is outside the model.**

The reader should leave with three ideas:

1. Ship dry mass is contested, and each extra tonne displaces roughly one tonne of payload once orbital mass is fixed.
2. Super Heavy contributes an unusually small share of ideal delta-v, leaving the ship to do most of the work.
3. Reuse propellant is carried uphill and must remain visible in every mass composition.

### Visual contract

- Use case: `infographic-diagram`.
- Deliverables: a full-resolution PNG archival master and a full-dimension AVIF delivery sibling.
- Canvas: portrait, approximately 2:3, with one continuous white sheet, a thin rounded black outer border and six panels in two columns and three rows, matching the accepted raster.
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

## Current physics input — 2026-09-30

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
- [Flight 14 postflight comparison](../studies/flight-14-comparison/finding.md), especially the distinction between capacity and insertion mass
- [Raptor flight evidence and HLS relevance](knowledge/engines/raptor-3.md#flight-evidence-and-lunar-mission-relevance), separating performance from reliability

Run the `review-physics` workflow before changing any number or provenance label. Do not treat the 220 t ship dry mass as measured; it is contested and inferred under engine-performance, velocity-frame and residual-propellant assumptions.

The September 30 scoped review reran the golden, calibration and property checks, the article arithmetic script, the staging study and the postflight capacity calculation. The payload scenarios, staging optimum and three correction examples still reproduce at the displayed precision. No physics input changed.

| Claim group | Basis | Evidence status and scope |
|---|---|---|
| Orbital-mass compositions | [Postflight comparison](../studies/flight-14-comparison/finding.md), reproduced September 30 | Modelled capacity under a fixed mission budget and recovery reserves; not measured Flight 14 masses |
| Staging and recovery comparisons | [Physics reference](physics-reference.md), sections 3.3 and 3.7; [staging study](../studies/staging-split/finding.md), rerun September 30 | Conditional model results; the controlled sweep and redesign use different assumptions |
| Correction examples | [Physics reference](physics-reference.md), section 4; [arithmetic script](../studies/article-verification/run.py), rerun September 30 | Arithmetic checks of the source article, not certification of the vehicle or its assumptions |
| Engine conclusion | [Raptor evidence](knowledge/engines/raptor-3.md#flight-evidence-and-lunar-mission-relevance), September 30 | Performance-model scope only; reliability and HLS qualification are not simulated |

The old **61 / 64 within 2%** badge is not retained in the new copy. The cited script currently prints 68 comparisons and uses several tolerances; it does not reproduce that aggregate claim. Do not substitute its pass count as a new verification score. Resolving the older tally requires a separate audit of the claim inventory.

### Canvas and title

Title: **Why Starship's Payload Hinges on Staging**

Subtitle: **The rocket equation, one unknown mass, and a 2.2× payload gap**

### 1. The load-bearing unknown

Header: **THE LOAD-BEARING UNKNOWN**

Show one bar labelled **≈300 t at modelled capacity** and two aligned compositions:

- **220 t dry ship + ≈38 t recovery propellant → 38 t payload**
- **160 t dry ship + ≈28 t recovery propellant → 109 t payload**

Add a **CONTESTED** badge to the dry-mass assumption.

Add these two captions beside the compositions:

- **Fixed mission budget and recovery reserves.**
- **Model scenarios—not measured Flight 14 masses.**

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

Illustration lock: one tank represents 1 t. Use the same tank icon and visual scale in all groups, with exactly 1, 3, 7 and 15 separate tanks. Bottom-to-top rows are 1; 2 + 1; 4 + 3; and 5 + 4 + 3 + 2 + 1. Keep white gaps so every complete tank can be counted at README size.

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

Primary badge: **ARITHMETIC CHECKED · ASSUMPTIONS REMAIN**

Correction rows:

- **2,380 m/s, not 2,428**
- **22–25 t burn; 30 t is a padded reserve**
- **0.766 g vs 0.704 g at T+40 s**

Caption: **The corrections do not change the staging conclusion.**

### Conclusion and footer

Conclusion bar: **In this performance model, staging and dry mass constrain payload.**

Scope note: **Engine reliability is outside this model.**

Footer: **Source: Golem.de article + independent Starship Physics Lab model**

### Accuracy and tone locks

- Keep every unit attached to its value.
- Distinguish contested and modelled values from measurements.
- Orbital delivery alone does not establish maximum capacity. A documented load above a modelled ceiling can challenge it only on a comparable mission and configuration; a lower test load cannot confirm the ceiling or disprove a higher capacity claim.
- Keep performance conclusions conditional on the model; do not imply engine reliability or HLS readiness has been established.
- Do not reintroduce the unsupported aggregate verification badge.
- Do not reuse the source article's loaded verdicts.
- Do not add future-flight, cost or economic claims.
- Do not use ByteByteGo or SpaceX logos.

## Generation record

**Rendering status:** the September 30 copy edit and subsequent panel 2 tank correction are complete. The current PNG and AVIF show exactly 1, 3, 7 and 15 matching tank icons; the inherited pictogram-count limitation is resolved. Accepted text and the overall layout are preserved.

- Accepted archival master: [starship-staging-infographic.png](images/starship-staging-infographic.png)
- Accepted browser derivative: [starship-staging-infographic.avif](images/starship-staging-infographic.avif)
- September 2 generation mode (historical): built-in image generation, followed by one targeted correction.
- Accepted dimensions: 1024 × 1536 pixels for the PNG and AVIF.
- Current AVIF delivery: 112,320 bytes, quality 55, speed 0, YUV444, successful decode at the source dimensions and DSSIM 0.00495701, below the 0.006 quality ceiling and 150,000-byte delivery ceiling. Exact hashes and export details are in the tank-correction record below.
- Provenance: retain the PNG as the archival master; the AVIF derivative does not carry the PNG's embedded C2PA Content Credentials manifest and must be signed separately if derivative provenance becomes a requirement.
- QA history: the first render omitted recovery propellant from both orbital-mass compositions. The accepted correction added it so the visible parts agree with the ≈300 t total. Preserve that correction in every regeneration.

### Compiled regeneration prompt — 2026-09-30

Use the existing PNG as the visual reference. For a targeted edit, apply the exact copy changes in the external-session prompt below; this complete prompt is the content manifest for checking every panel.

```text
Use case: infographic-diagram
Asset type: portrait scientific and engineering infographic
Primary request: Create an original polished technical infographic explaining why Starship's payload depends on its staging split and uncertain ship dry mass, using a clean ByteByteGo-inspired information-design language without copying an existing poster or using the ByteByteGo or SpaceX logo, wordmark or watermark.
Audience: Spaceflight enthusiasts who understand staging and orbit but do not need prior knowledge of the rocket equation.
Ten-second takeaway: In this performance model, staging and dry mass constrain payload. Engine reliability is outside the model.
Exact title: "Why Starship's Payload Hinges on Staging"
Exact subtitle: "The rocket equation, one unknown mass, and a 2.2× payload gap"
Canvas and header: Portrait, approximately 2:3, high resolution, one continuous white sheet, thin rounded black outer border, large bold sans-serif title at top left with a short colored vertical rule, and six panels in two columns and three rows, matching the reference raster. Keep the opposite header corner clean.
Primary information structure: Use a sequential six-panel storyboard in two columns and three rows as the single dominant layout. Read left to right within each row, then top to bottom. Give every panel one mechanism, comparison, consequence or evidence job. Use black capsule headers, flat technical illustrations, thick dark outlines, rounded panels, short horizontal labels and generous white space.
Panel 1 exact content: Header "THE LOAD-BEARING UNKNOWN". One bar "≈300 t at modelled capacity". Add two legible captions beside the compositions: "Fixed mission budget and recovery reserves." and "Model scenarios—not measured Flight 14 masses." First composition "220 t dry ship + ≈38 t recovery propellant → 38 t payload". Second composition "160 t dry ship + ≈28 t recovery propellant → 109 t payload". Add a "CONTESTED" badge to the dry-mass assumption. Conclusion "Ship mass and cargo trade almost one for one." Align both compositions and keep recovery propellant visible so each adds to 296–297 t, rounded to ≈300 t.
Panel 2 exact content: Header "WHY SPEED GETS EXPENSIVE". Formula "Δv = vₑ · ln(m₀ / m_f)". Four equal speed steps with exactly 1, 3, 7 and 15 identical, separate tank icons: "1× → 1 t", "2× → 3 t", "3× → 7 t", "4× → 15 t". Bottom-to-top rows: 1; 2 + 1; 4 + 3; 5 + 4 + 3 + 2 + 1. One tank represents 1 t; keep the icon size consistent across groups and gaps visible at README size. Caption "Equal speed steps. Exponentially more propellant."
Panel 3 exact content: Header "STARSHIP STAGES EARLY". Compare aligned two-stage rockets: "STARSHIP V3", "2.28 : 1", "6,000 km/h" and "FALCON 9", "3.70 : 1", "8,000 km/h". Callout "Super Heavy: 30% of ideal Δv". Conclusion "The ship must do most of the work, and its mass competes with cargo."
Panel 4 exact content: Header "MOVE THE SPLIT, MOVE THE PAYLOAD". Draw one simple hump-shaped staging sweep from "6,000 km/h" to "16,000 km/h". Mark "6,000 km/h (current)" and "≈11,500 km/h (optimum)". Primary badge "2.2× PAYLOAD AT OPTIMUM". Secondary badge "10,000 km/h redesign: ≈110 t". Note "Controlled sweep and redesign use related, not identical, assumptions." Do not present the controlled sweep and redesign as the same calculation.
Panel 5 exact content: Header "REUSE IS PAID FOR UPHILL". Split "3,650 t propellant" into "3,320 t ascent" and "≈330 t return". Label the return path "1,800 m/s boostback" and "600 m/s landing". Beside it show a ship tank "≈38 t deorbit + landing".
Panel 6 exact content: Header "WHAT THE PROJECT VERIFIED". Primary badge "ARITHMETIC CHECKED · ASSUMPTIONS REMAIN". Correction rows "2,380 m/s, not 2,428", "22–25 t burn; 30 t is a padded reserve", and "0.766 g vs 0.704 g at T+40 s". Caption "The corrections do not change the staging conclusion."
Conclusion bar exact content: "In this performance model, staging and dry mass constrain payload." Add the visible scope note "Engine reliability is outside this model."
Footer exact content: "Source: Golem.de article + independent Starship Physics Lab model"
Visual language: Crisp vector-like educational graphics, white or faintly tinted ground, black text and borders, restrained mint, sky blue, violet, warm yellow and coral accents, flat fills, compact front-facing objects and almost no shading. Align like quantities and use one semantic role per color inside each panel. Make numbers stronger than their units and keep assumptions and provenance smaller but legible.
Accuracy locks: Keep every unit attached. Mark the 220 t dry mass as contested rather than measured. Keep modelled values distinct from measurements. Orbital delivery alone does not measure maximum capacity. A documented load above a modelled ceiling challenges it only for a comparable mission and configuration; a lower test load cannot confirm the ceiling or disprove a higher capacity claim. Do not imply engine reliability or HLS readiness has been established. Do not use the old aggregate verification tally. Do not add future-flight, cost or economic claims. Preserve recovery propellant in both orbital-mass compositions.
Avoid: no copied composition, logo, wordmark, watermark, gradients, blurred shadows, photorealism, glossy 3D art, decorative space scenery, unsupported claim, loaded verdict, tiny paragraph, invented label, duplicated text, random arrow or ambiguous connector.
```

### Original generation prompt — 2026-09-02 (historical)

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

### Accepted copy edit — 2026-09-30

This records the copy-edit acceptance at commit `e8ea523a26860bbd42e60db6fe7b9a82aeb5377e`; its measurements and illustration limitation are historical. The subsequent tank-correction record below owns the current file hashes and export measurements.

- Tool/mode: built-in `image_gen.imagegen`, reference-based editing with `transparent_background=false`; one initial edit and three focused corrections. The tool did not expose a model version or seed.
- Editing reference: the September 2 PNG at repository commit `98e0c3f7af1e1f7849f553254ec7dd5e057dfe53`, SHA-256 `8b98061dce1366786672bdfac6a31a28d2a8e138aa92dc2b0fe6a4f763b1e494`. Its exact pixels remain recoverable from Git history; the original prompt above is historical.
- Working references: candidates v1–v4 were kept locally in `/private/tmp/starship-infographic-qa/`; the built-in outputs also remain in `/Users/mbackschat/.codex/generated_images/01a0f20c-159a-7572-8e06-0fba198dca92/`. These scratch paths are session QA material, not portable repository dependencies.
- Accepted candidate: v4, copied unchanged into the PNG master after complete text, visual and reduced-size review. No programmatic retouching was used; ImageMagick crops and resized copies were inspection aids only.
- Accepted layout accommodation: panel 1 is slightly taller and panel 3 begins slightly lower to fit the two assumption captions at readable size. The opaque canvas, two-column/three-row topology, illustrations, palette, title, numerical labels, recovery reserves and CONTESTED badge remain.
- Previous export, retained as history: 96,791 bytes, DSSIM 0.00450725, SHA-256 `f9349f6c7acb421ba02d6292d834301962bc61cb9a950cc73b48e5df58cb6893`; these measurements describe the replaced September 2 AVIF.
- Copy-edit export (historical): default `web-compact`, quality 55, speed 0, YUV444, no scaling. The helper passed its byte ceiling, decode, dimension and DSSIM gates before replacing the stale sibling. A separate `avifdec` run confirmed 1024 × 1536, 8-bit YUV444 and no alpha; the decoded image was visually inspected at 830 px width.

| Accepted file | Dimensions | Bytes | SHA-256 | DSSIM against PNG |
|---|---|---:|---|---:|
| [PNG archival master](images/starship-staging-infographic.png) | 1024 × 1536, opaque | 1,874,116 | `74e474c05cccf6a655cfaf5b6acd4db9ac552d4471e39f67741db1a35571d6b5` | — |
| [AVIF browser derivative](images/starship-staging-infographic.avif) | 1024 × 1536, opaque | 109,740 | `d24d57ba88b3f23a29b723b869ddbbe646ee15e627bfd47e1a00993c165704c9` | 0.00483675 |

Exact export command, run from the repository root:

```sh
/Users/mbackschat/Projects/coding-setup/skills/infographic-bytebytego-style/scripts/png-to-avif --force docs/images/starship-staging-infographic.png
```

#### Actual QA

OCR used macOS Vision `VNRecognizeTextRequest` with accurate recognition, English (`en-US`) and language correction disabled, through a local Swift script. Tesseract was unavailable. Vision failed inside the sandbox but succeeded outside it. OCR was run on the original and every candidate; results were compared region by region with the September 30 manifest, resolving reading order, line wrapping and glyph recognition visually. Approximation signs were variously recognized as `~` or `=`, multiplication signs as `x`, Δ as `4` or `A`, subscripts as ordinary letters, dashes as hyphens, and the centered separator as `•`. These were checked against enlarged pixels rather than treated as proof of changed mathematical notation. Header-number circles and the B. label were also checked visually when OCR omitted them.

| Region | Observed result |
|---|---|
| Title, subtitle and section system | Exact wording, one title/subtitle and six numbered headers; two columns and three rows preserved. |
| Panel 1 | Modelled-capacity headline and both assumption captions present; 220/160 t dry ship, 38/109 t payload, ≈38/≈28 t recovery propellant and CONTESTED retained. Visible rounded compositions sum to 296/297 t. Both captions and the conclusion fit inside the expanded enclosure. |
| Panel 2 | Equation and 1×/2×/3×/4× → 1/3/7/15 t labels retained, including units and subscripts. Increasing tank illustrations preserved; see the inherited illustration limitation below. |
| Panel 3 | STARSHIP V3/FALCON 9, 2.28 : 1/3.70 : 1, 6,000/8,000 km/h, 30% of ideal Δv and the mass-versus-cargo conclusion retained. |
| Panel 4 | Hump curve, current/optimum markers, ≈11,500 km/h, all 6,000–16,000 axis labels, 2.2× badge and ≈110 t redesign retained. The controlled sweep and redesign assumption note remains legible and distinct. |
| Panel 5 | 3,650 t, 3,320 t and ≈330 t split, 1,800 m/s boostback, 600 m/s landing and ≈38 t ship reserve retained. Return-path connectors and recovery illustrations preserved. |
| Panel 6 | New arithmetic/assumptions badge present; old 61 / 64 and within-2% tally absent. All three correction rows, signs, units and check/warning icons checked at enlarged size. |
| Conclusion and footer | Exact conditional performance-model conclusion and engine-reliability scope note visible; source footer retained. |
| Relationships and identity | Mass labels remain paired with their colored keys; comparisons and stage-separation guides retain their meaning; chart markers and recovery connectors still terminate at the intended objects. No new semantic arrows, claim, logo or watermark. |
| Reduced-size reading | PNG inspected at 830 px (desktop README content width) and 640 px widths. Title, six headers, assumptions, conclusion, numerical values, units and small reserve/axis labels remain readable at these sizes. Decoded AVIF also inspected at 830 px. |

**Inherited illustration limitation at copy-edit acceptance (subsequently resolved):** the reference's tank pictograms were not literal counts for the last two ladder steps: the “3× → 7 t” group drew five tanks, and “4× → 15 t” drew fourteen. The requested numerical labels and equation were correct. Those illustrations were deliberately preserved under the copy-edit request's explicit constraint. The subsequent authorized tank correction below makes one tank consistently represent one tonne.

| Candidate | SHA-256 | QA disposition |
|---|---|---|
| v1 | `1ab839eb768a414ba83ac465bd5dc178ec8cee49c86f9be5576d2b3e361ef568` | Rejected: panel 1 conclusion crossed its enclosure. |
| v2 | `d53690a89d77f173b607d6bac80bbdd7b265be5f6f743ec1de5da25fccdb882d` | Rejected: enclosure repaired, but panel 6's 2,380 and 22–25 labels were damaged; OCR read “22-2u”. |
| v3 | `f04171cabe84966522b1487c504b972e91c5c0101444bedba0f3c0e7d16e2a4c` | Rejected: correction rows restored, but panel 1's enclosure regressed. |
| v4 | `74e474c05cccf6a655cfaf5b6acd4db9ac552d4471e39f67741db1a35571d6b5` | Accepted for the requested copy edit: enclosure and correction rows intact, full manifest rechecked; inherited pictogram limitation retained as required. |

#### Repository verification

The scoped `review-physics` run passed the golden checks (51 tests) and the calibration/property checks (38 tests), then reran the article arithmetic, postflight capacity and staging-split scripts. The postflight calculation reproduced 37.7/109.2 t cargo ceilings; the staging study reproduced the 11,480 km/h optimum and 2.2× ratio. No physics input or golden number changed.

Required checks passed: `uv run ruff check .`, `uv run mypy`, `uv run pytest` (646 passed, one freshness test deselected), and `uv run python deploy/acceptance.py --local` (all checks passed). After replacing the assets and updating this record, lint/types were rerun and `uv run pytest tests/test_agent_config.py` passed all 17 tests. `git diff --check` was also clean. The app itself did not change, so its screenshots were not regenerated.

Verification used `UV_CACHE_DIR=/private/tmp/starship-uv-cache` because the sandbox blocked the global UV cache. Checks requiring localhost, package downloads, Chrome or Vision ran outside the sandbox. The first browser run rendered every chapter and passed sharing/reload checks, but timed out at the existing 240-second boot deadline on `Completed_launches?launch=not-a-launch`. A retry with `PYTHONUNBUFFERED=1`, the same command and unchanged deadlines completed every check successfully; no application or acceptance-script workaround was introduced.

#### Submitted edit and correction prompts

The following are the actual submitted prompts, in order. Reference paths identify the exact local inputs used at submission; the hashes above identify their pixels.

Initial edit; reference = September 2 PNG:

```text
Use case: infographic-diagram. Edit target and sole visual reference: /Users/mbackschat/Projects/starship-physics-lab/docs/images/starship-staging-infographic.png. This is a narrow text correction to the supplied original poster, not a redesign.

Change only:
1. Panel 1, upper left: replace “≈300 t reaches orbit” with “≈300 t at modelled capacity”. Add the exact captions “Fixed mission budget and recovery reserves.” and “Model scenarios—not measured Flight 14 masses.” beside the two mass compositions. Wrap these sentences at a comfortably readable size. You may locally rearrange panel 1 spacing to accommodate them, but keep the two illustrated mass compositions and their conclusion.
2. Panel 6, lower right: replace the entire green badge “61 / 64 numbers reproduce within 2%” with the exact text “ARITHMETIC CHECKED · ASSUMPTIONS REMAIN”. Wrap across lines inside that same badge; remove the old tally completely. Keep all three correction rows and their icons.
3. Bottom black conclusion bar: replace the whole “Raptor is not the bottleneck. The staging split is. Dry mass decides the payload.” text with “In this performance model, staging and dry mass constrain payload.” Add “Engine reliability is outside this model.” in the same conclusion area. Wrap clearly in white text at readable size.

Preserve exactly:
- Opaque 1024 × 1536 portrait canvas, outer border, six panels in two columns and three rows, title, subtitle, numbered capsule headers, illustrations, connector endpoints, palette, icon family and all unaffected copy.
- Title “Why Starship's Payload Hinges on Staging”, subtitle “The rocket equation, one unknown mass, and a 2.2× payload gap”.
- Panel 1: CONTESTED badge; A. 220 t dry ship, 38 t payload, ≈38 t recovery propellant; B. 160 t dry ship, 109 t payload, ≈28 t recovery propellant. “Ship mass and cargo trade almost one for one.”
- Panel 2: Δv = vₑ · ln(m₀ / m_f); 1× → 1 t, 2× → 3 t, 3× → 7 t, 4× → 15 t; growing tank stacks. “Equal speed steps. Exponentially more propellant.”
- Panel 3: STARSHIP V3, 2.28 : 1, 6,000 km/h; FALCON 9, 3.70 : 1, 8,000 km/h; Super Heavy: 30% of ideal Δv. “The ship must do most of the work, and its mass competes with cargo.”
- Panel 4: hump-shaped sweep, axes and tick labels 6,000 through 16,000 km/h; 6,000 km/h (current); ≈11,500 km/h (optimum); 2.2× PAYLOAD AT OPTIMUM; 10,000 km/h redesign: ≈110 t. “Controlled sweep and redesign use related, not identical, assumptions.”
- Panel 5: 3,650 t propellant, 3,320 t ascent, ≈330 t return; 1,800 m/s boostback; 600 m/s landing; Starship tank ≈38 t deorbit + landing. Preserve dashed return-path arrows and both rocket illustrations.
- Panel 6 correction rows: “2,380 m/s, not 2,428”; “22–25 t burn; 30 t is a padded reserve”; “0.766 g vs 0.704 g at T+40 s”. “The corrections do not change the staging conclusion.”
- Footer “Source: Golem.de article + independent Starship Physics Lab model”.

Quality gates:
Exact wording, digits, punctuation, units and provenance qualifiers. Keep modelled capacity distinct from measured Flight 14 masses. Keep performance conclusions conditional on this model; reliability is outside it. Maintain all text and relationships in unaffected panels. No missing, duplicated or invented labels or semantic arrows. Added copy must be legible at README display size; avoid tiny footnotes. Preserve the flat educational infographic with dark outlines and restrained pastel accents. No new logos, watermark, decoration, numerical claims, future-flight, cost or economics content.
```

Correction 1; reference = candidate v1:

```text
Edit target: /private/tmp/starship-infographic-qa/candidate-v1.png. Use case: infographic-diagram. Correct ONLY the upper-left panel's enclosure: its yellow conclusion “Ship mass and cargo trade almost one for one.” currently straddles and falls below panel 1's rounded black bottom border. Extend panel 1's rounded enclosing border downward to contain that conclusion completely, ending just below the conclusion and just above panel 3. Remove the old horizontal bottom-border line that crosses behind the conclusion. Keep a visible white gutter between panel 1 and panel 3. Leave the caption boxes, all text and illustrations where they are; no copying or duplication. Keep all six panels, exact title, subtitle, values, units, CONTESTED badge, new model-scenario captions, ARITHMETIC CHECKED · ASSUMPTIONS REMAIN badge, conclusion and reliability note unchanged. Preserve 1024 × 1536 opaque canvas and every other pixel/content as closely as possible. Re-audit every panel for drift. No extra text, logos, arrows, objects or claims.
```

Correction 2; edit target = candidate v2, supporting reference = candidate v1:

```text
Use case: infographic-diagram. Edit target: /private/tmp/starship-infographic-qa/candidate-v2.png (first reference). Supporting reference: /private/tmp/starship-infographic-qa/candidate-v1.png (second reference), whose three white correction rows in lower-right panel 6 are clear and correct.

Change only panel 6:
- Restore the three white correction-row text labels from the supporting reference with clean legible exact copy: “2,380 m/s, not 2,428”; “22–25 t burn; 30 t is a padded reserve”; “0.766 g vs 0.704 g at T+40 s”. The first row must begin 2,380 (not 4,380), and the second must read 22–25 with both digits of 25 intact. Keep the green check, yellow warning triangle and green check icons.
- The green badge must read exactly “ARITHMETIC CHECKED · ASSUMPTIONS REMAIN”, using the small middle dot · (not a large bullet •). Keep its four-line layout.

Preserve all other text, graphics and borders of the first reference exactly: panel 1's expanded rounded enclosure containing the yellow conclusion, the clean white gutter before panel 3, both model captions and recovery reserves, CONTESTED, all panels 1–5, title/subtitle, staging chart, bottom performance-model conclusion and engine-reliability scope note, footer, palette and opaque 1024 × 1536 canvas. Do not move the borders or alter any other label or numerical claim. No extra text, arrows, logos or decorations. Recheck every label for accidental drift.
```

Correction 3; reference = candidate v3:

```text
Use case: infographic-diagram. Edit the supplied /private/tmp/starship-infographic-qa/candidate-v3.png. Make one geometry correction only. In the UPPER LEFT panel 1, the rounded black outer enclosure currently ends near y=585 and crosses the top of its yellow conclusion badge. Move ONLY that enclosure's bottom border down to y=618, below the yellow conclusion badge (which ends near y=613). Extend the enclosure's left/right black sides to meet the new bottom corners. Delete the obsolete horizontal border near y=585. The enclosure must contain its green capacity headline, both mass compositions, two yellow assumption-caption boxes AND the yellow “Ship mass and cargo trade almost one for one.” conclusion. Keep the white gap between this panel and the panel 3 enclosure (which begins near y=623).
Do not move or rewrite ANY text or illustration. This is only a rounded-border repair in the upper-left panel, not a regeneration. The first row's two panels can have different bottom heights to fit the added copy. Preserve panel 3's existing location and all remaining borders.
Preserve the entire lower-right panel 6 without modification, especially exact correction values “2,380 m/s, not 2,428”, “22–25 t burn; 30 t is a padded reserve”, and “0.766 g vs 0.704 g at T+40 s”, and its arithmetic badge. Preserve every other panel, all exact text, captions, units, numbers, CONTESTED, recovery propellant, arrows, title, subtitle, footer, bottom model-scope conclusion and reliability note. Opaque 1024 × 1536 canvas. No new content or artifacts.
```

### Accepted tank pictogram correction — 2026-09-30

- Scope: correct only panel 2's tank pictograms, preserve the accepted copy, numerical labels, other illustrations and six-panel layout, and remove the stray `+` before the preceding “Accepted copy edit” heading. No physics input, value or provenance label changed.
- Reference: PNG at commit `e8ea523a26860bbd42e60db6fe7b9a82aeb5377e`, SHA-256 `74e474c05cccf6a655cfaf5b6acd4db9ac552d4471e39f67741db1a35571d6b5`; its pixels remain recoverable from Git. A local reference and candidate are retained in `/private/tmp/starship-tank-qa/`.
- Tool/mode: built-in `image_gen.imagegen`, reference-based editing with `transparent_background=false`. One candidate was generated and accepted after QA; no further correction was needed. The tool did not expose a model version or seed. No programmatic retouching was used.
- Accepted PNG: copied unchanged from `exec-96407c4d-1829-4c8a-8783-26dfad6a3cc4.png` in `/Users/mbackschat/.codex/generated_images/01a0f20c-159a-7572-8e06-0fba198dca92/`.
- Export: the shared helper's default `web-compact` profile, quality 55, speed 0, YUV444, unchanged dimensions, successful decode and DSSIM 0.00495701. The output is 112,320 bytes, below the 150,000-byte ceiling; DSSIM is below 0.006. A separate `avifdec` run confirmed 1024 × 1536, 8-bit YUV444 and absent alpha.

| Current accepted file | Dimensions | Bytes | SHA-256 | DSSIM against PNG |
|---|---|---:|---|---:|
| [PNG archival master](images/starship-staging-infographic.png) | 1024 × 1536, opaque | 1,908,652 | `dd95df0ae9e393ae112cfa0dbf47e8605947aced07cf70344576e8271d086872` | — |
| [AVIF browser derivative](images/starship-staging-infographic.avif) | 1024 × 1536, opaque | 112,320 | `8a40d81f35ee0a39595b79b740edd52f32f321836a052a41b3bde73cff2d2779` | 0.00495701 |

Exact export command, run from the repository root:

```sh
/Users/mbackschat/Projects/coding-setup/skills/infographic-bytebytego-style/scripts/png-to-avif --force docs/images/starship-staging-infographic.png
```

#### Actual tank-count and preservation QA

Counts were verified visually in an enlarged panel 2 crop and then rechecked in the full poster at 1024 px, 830 px and 640 px widths. Every tank is complete and separated from its neighbors by visible white gaps. The same sky-blue cylindrical symbol, dark outline, oval top, internal seams and visual scale recur across all groups; quantity is encoded by count rather than icon size.

| Existing label | Rows observed, bottom to top | Count observed |
|---|---|---:|
| 1× → 1 t | 1 | 1 |
| 2× → 3 t | 2 + 1 | 3 |
| 3× → 7 t | 4 + 3 | 7 |
| 4× → 15 t | 5 + 4 + 3 + 2 + 1 | 15 |

The counts, matching icons and labels remain clear at both README review widths. The decoded AVIF was inspected again at 830 px and in an enlarged panel 2 crop; all four counts remained correct and the gaps stayed visible.

OCR used the same local macOS Vision `VNRecognizeTextRequest` method as the preceding copy edit: accurate English recognition with language correction disabled. The candidate's text was compared region by region against the September 30 manifest and the accepted reference, followed by a complete visual audit of the title, subtitle, six panels, conclusion and footer. An OCR-only “JUUUE” detection was located on the fifteen-tank group's bottom row and rejected visually as a false text detection. OCR's “prope lant” was checked in an enlarged panel 1 crop and confirmed to be the intact word “propellant”; omitted punctuation and the usual mathematical-glyph recognition differences were also resolved against the pixels.

All accepted text and numerical values were retained, including the two model-scenario captions, CONTESTED badge, both recovery reserves, staging sweep/redesign distinction, arithmetic badge, three correction examples, conditional performance-model conclusion and reliability note. Panel positions, other illustrations and connector meanings remain; no new label, claim, arrow, logo or watermark was added. The inherited five-versus-seven and fourteen-versus-fifteen illustration discrepancies are resolved. No unresolved QA limitation remains for this correction.

#### Tank-correction repository verification

Required checks passed for this correction: `uv run ruff check .`, `uv run mypy`, `uv run pytest` (646 passed, one freshness test deselected, 33.18 s) and `uv run python deploy/acceptance.py --local` (all checks passed). The browser run used `PYTHONUNBUFFERED=1` and completed without a retry or changed deadline. Verification retained `UV_CACHE_DIR=/private/tmp/starship-uv-cache` and outside-sandbox access for the required localhost, package and browser operations. After updating the record, lint/types and the agent-configuration checks were rerun; `git diff --check` was clean. No application code or physics input changed.

#### Actual submitted tank edit prompt

```text
Use case: infographic-diagram. Edit target and sole reference: /Users/mbackschat/Projects/starship-physics-lab/docs/images/starship-staging-infographic.png, the accepted 1024 × 1536 Starship infographic.

Correct ONLY the blue tank pictograms in panel 2 (upper right), in the area below the four existing labels and above their black baselines. Each tank represents exactly one tonne. Use ONE identical small sky-blue cylindrical tank icon, with the same height, width, dark outline, oval top and internal seams, repeated throughout all four groups. Keep each icon separate with white gaps; no overlapping, merged, hidden or partial tanks. Approximately 20 × 26 pixels per tank leaves enough space for all groups and keeps their counts clear.

Exact group counts and arrangements, left to right:
- Under unchanged label “1× → 1 t”: exactly ONE tank, one bottom-row tank.
- Under unchanged label “2× → 3 t”: exactly THREE tanks, two in the bottom row and one centered above.
- Under unchanged label “3× → 7 t”: exactly SEVEN tanks, four in the bottom row and three centered above. Count 4 + 3 = 7.
- Under unchanged label “4× → 15 t”: exactly FIFTEEN tanks in five centered rows: five bottom, four above, three above, two above, one at the top. Count 5 + 4 + 3 + 2 + 1 = 15.
Align the bottom of each group to the existing shared baselines near y=505. Keep every tank below the labels near y=329. Use the same icon dimensions in all groups, so tank count carries the comparison rather than tank size. Keep the existing dashed group dividers, baselines and surrounding white space.

Preserve exactly ALL accepted text, numerical labels, units, equations, captions, badges and typography everywhere. Do not rewrite any text, even in panel 2. Preserve panel 2 header “WHY SPEED GETS EXPENSIVE”, Δv = vₑ · ln(m₀ / m_f), labels 1× → 1 t, 2× → 3 t, 3× → 7 t, 4× → 15 t, and caption “Equal speed steps. Exponentially more propellant.” Preserve all other illustrations, all other panels, the repaired panel 1 border and its captions, CONTESTED, all recovery reserves, staging chart and all its markers and labels, panel 6's ARITHMETIC CHECKED · ASSUMPTIONS REMAIN badge and correction rows, bottom performance-model conclusion and engine-reliability note, title, subtitle and footer. Preserve the six-panel layout, positions and opaque 1024 × 1536 canvas, palette and outer border.

Quality gates: visually count exactly 1, 3, 7 and 15 complete IDENTICAL tank icons, in the specified rows. Make the icons and white gaps clear at 830 px and 640 px README display widths. No changes outside the pictograms, no new text, claims, arrows, logos or decorations.
```

### External-session update prompt — 2026-09-30 (executed)

```text
Update the Starship staging infographic in this repository. Read AGENTS.md and docs/INFOGRAPHICS.md, and use the shared infographic-bytebytego-style skill at /Users/mbackschat/Projects/coding-setup/skills/infographic-bytebytego-style/SKILL.md (resolve its installed location if different).

Use docs/images/starship-staging-infographic.png as the editing reference. The September 30 compiled prompt in docs/INFOGRAPHICS.md is the current copy manifest; the September 2 prompt is historical. Physics inputs are unchanged. The golden/calibration/property checks and source studies were rerun for this text revision.

Use the image-generation editing tool to change only this visible copy:
1. Panel 1: replace “≈300 t reaches orbit” with “≈300 t at modelled capacity”. Add “Fixed mission budget and recovery reserves.” and “Model scenarios—not measured Flight 14 masses.” next to the compositions.
2. Panel 6: replace the complete “61 / 64 numbers reproduce within 2%” badge with “ARITHMETIC CHECKED · ASSUMPTIONS REMAIN”. Keep the three correction examples.
3. Bottom conclusion: replace the complete “Raptor is not the bottleneck…” statement with “In this performance model, staging and dry mass constrain payload.” Add “Engine reliability is outside this model.”

Preserve the 1024 × 1536 opaque canvas, two-column/three-row panel layout, title, palette, illustrations, every other value and unit, the CONTESTED badge, recovery propellant in both compositions, and the distinction between the staging sweep and the redesign. Wrap the added copy legibly; do not shrink it into unreadable footnotes or alter numerical claims to make space.

Create a candidate PNG first. Compare every panel against the current manifest, using OCR plus visual inspection where available, and check README-size legibility. Correct any drift before accepting it. Replacement of the existing PNG and AVIF is authorized after QA; do not merely recompress the old artwork.

After accepting the edited PNG, replace docs/images/starship-staging-infographic.png and regenerate its sibling with the shared helper:
/Users/mbackschat/Projects/coding-setup/skills/infographic-bytebytego-style/scripts/png-to-avif --force docs/images/starship-staging-infographic.png

Keep the default web-compact profile: unchanged dimensions, quality 55, speed 0, YUV444, successful decode, DSSIM ≤ 0.006 and AVIF ≤ 150,000 bytes. Report a failed gate or missing tool; do not silently downscale or change profiles.

Update docs/INFOGRAPHICS.md with the actual submitted edit prompt, accepted file hashes, generation details, OCR/visual QA, exact export command, dimensions, bytes and DSSIM. Preserve historical provenance, mark the pending rendering complete only after acceptance, and replace obsolete current measurements. Run the repository's required checks before committing; do not push. Return the PNG and AVIF paths and any unresolved limitation.
```

### Stable regeneration and refinement procedure

1. Run `review-physics` before changing any factual value or provenance label.
2. Regenerate from the complete compiled prompt; do not ask image generation to read source documents or infer missing physics.
3. Save new candidates non-destructively with a `-v2`, `-v3` suffix unless replacement was explicitly requested.
4. Inspect the full-size raster and its README-size rendering for every label, number, unit, equation, proportion, arrow, section order and conclusion.
5. Refine one defect at a time and preserve the canvas, layout, palette, icon family, title placement and unaffected content.
6. Accept the PNG as the archival master only after the complete poster passes QA, then let the shared skill create and verify its AVIF sibling.

### Current acceptance checklist

Checked for the September 30 copy edit and subsequent tank correction. The inherited tank-pictogram discrepancy is resolved; the remaining copy, numerical labels, other illustrations and overall layout have been rechecked.

- [x] The title, subtitle and six panel headers are exact and appear once.
- [x] Every numerical label retains its unit, sign and provenance status.
- [x] Panel 2 depicts exactly 1, 3, 7 and 15 matching, separate tanks; the counts remain clear at README size.
- [x] Both orbital-mass compositions include recovery propellant and agree with the ≈300 t headline.
- [x] The headline says "at modelled capacity" and both assumption captions remain legible beside the compositions.
- [x] The conclusion is limited to the performance model, and the engine-reliability scope note is visible.
- [x] Panel 6 uses "ARITHMETIC CHECKED · ASSUMPTIONS REMAIN"; the old aggregate tally is absent.
- [x] The controlled staging sweep and 10,000 km/h redesign remain visibly distinct calculations.
- [x] The poster reports article confirmations and corrections together without loaded language.
- [x] The conclusion, units and smallest labels remain legible at README display size.
- [x] No unauthorized logo, watermark, copied illustration or new unsupported claim appears.
- [x] The AVIF sibling decodes, preserves the PNG dimensions, has DSSIM no greater than 0.006 and is no larger than 150,000 bytes.
