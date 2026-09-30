<img src="assets/logo.svg" alt="" align="right" height="150">

# Starship Physics Lab

### Understand Starship. Then build a better one.

**Rocket science, minus the reputation.** Almost everything that matters follows from one equation written down in 1903, and one uncomfortable fact: the propellant you need grows *exponentially* with the speed you want.

## Why this exists

This lab explains rocket physics through models you can change and launches you can compare with them. Explore staging, propulsion, ascent losses and recovery; separate what a flight demonstrated from a vehicle's advertised limits. Starship's payload is one worked case study within that broader investigation.

It began with [an article on Golem.de](https://www.golem.de/news/spacex-wie-das-starship-den-kampf-gegen-die-physik-verliert-2608-211916.html) arguing that Starship carries far less payload than SpaceX claims. Recomputing its numbers produced a model, and the useful part became watching an answer move when you change an assumption.

**The question remains relevant after Flight 14.** On 28 September 2026 Starship delivered satellites to orbit for the first time. SpaceX has not published their total cargo mass, and neither stage returned for reuse, so this does not settle whether the reusable configuration can carry 100 tonnes. The [postflight comparison](studies/flight-14-comparison/finding.md) separates that milestone from maximum capacity and assesses the preserved [August prediction](studies/flight-14-prediction/finding.md).

This is not a lecture with sliders bolted on. Every model result runs through a tested physics engine. Move an input and watch it propagate; launch observations and capability claims retain their sources and qualifications.

The [launch evidence guide](docs/knowledge/concepts/launch-evidence.md) connects completed Starship, Spectrum, Zhuque-3 and Pallas-1 flights to the physics and explains how to compare observations with models. Their [vehicle records](docs/knowledge/index.md) broaden the reference material; simulation presets require supported stage inputs and a comparable mission before their outputs can be trusted. Launch examples are dated snapshots, with no upcoming-flight calendar to maintain.

This infographic condenses the article's argument and the independent review into one path, from the rocket equation to the unresolved payload question.

For the full background and analysis, read the [physics reference](docs/physics-reference.md); for interactive exploration, [open the lab](https://mbackschat.github.io/starship-physics-lab/).

[![Why Starship's payload hinges on staging](docs/images/starship-staging-infographic.avif)](docs/images/starship-staging-infographic.avif)

[How to reproduce this infographic](docs/INFOGRAPHICS.md)

*Click the infographic for the full-resolution version.*

## Put the rocket equation in your hands

[![Open Starship Physics Lab and explore the model](docs/images/open-starship-physics-lab.svg)](https://mbackschat.github.io/starship-physics-lab/)

No install, no sign-up, no server. The whole thing runs in your browser.

[![The launch simulator](docs/images/launch.png)](https://mbackschat.github.io/starship-physics-lab/)

*The launch simulator. Pick a rocket, choose how hard to pitch it over, and watch where its velocity actually goes: a Falcon 9's engines produce 9,669 m/s, but only 7,832 m/s of that ever becomes speed. Gravity takes 16 %, steering 3 %, air 0.2 %. Fly it badly and it crashes, and the page tells you why.*

[![The staging split](docs/images/stages.png)](https://mbackschat.github.io/starship-physics-lab/)

*Chapter 4. The same 5,850 tonne rocket every time; only the speed at which the two stages separate changes. The payload optimum sits near 11,500 km/h. Starship separates at 6,000 km/h, which costs it 69 tonnes.*

[![The payload question](docs/images/payload-question.png)](https://mbackschat.github.io/starship-physics-lab/)

*Chapter 7, the one the app was built for. At modelled capacity, the dotted line is the mass reaching orbit under the chosen mission budget and reserves: it barely moves. The falling line is how much of that is cargo. Every published estimate of Starship's empty weight is marked, and they disagree by enough to change the answer from 37 tonnes to 180. The app hands you the slider rather than a verdict.*

## What you can work out for yourself

- **Why going fast is so expensive.** One tonne of rocket needs 1, 3, 7 then 15 tonnes of propellant for 1x, 2x, 3x and 4x the speed. The speed climbs in equal steps; the propellant doubles every time.
- **How little of a rocket is cargo.** Under 1 % of what leaves the pad. That is not a design failure, it is what the equation demands.
- **Where a launch's velocity goes.** Roughly a fifth never becomes speed at all.
- **What reuse costs.** Super Heavy carries 330 tonnes of propellant to orbit purely so it can come home again.
- **Whether Starship can carry 100 tonnes.** At capacity, the model puts about 300 t in orbit under its chosen mission budget and recovery reserves. Whether 40 t or 100 t of that is cargo depends on the ship's unpublished dry mass. The app hands you that slider rather than the answer.
- **How residual fuel changes a weight estimate.** Split the inferred post-burn mass into dry vehicle and remaining propellant, with a worked equation and a chart that keeps the total fixed. Impossible assumptions explain what to change.
- **How every rocket here compares side by side.** Scan the compact capacity comparison, then select a vehicle for its reference orbit and each stage's recovery assumptions. The simulated ascent carries the claimed load; its path is distinct from the capacity calculation.
- **What a completed launch demonstrates.** Choose a dated launch example, inspect its observed outcome, sourced capability claims and missing inputs, then share the URL to that example or open the related experiment. A vehicle can have an evidence record before it has enough inputs for a simulator preset.

Units switch between metric and US customary anywhere, in the app and in generated reports.

[![The sandbox](docs/images/sandbox.png)](https://mbackschat.github.io/starship-physics-lab/)

*Chapter 9. Reshape either stage, choose how the booster comes home, and get scored against Falcon 9, Saturn V and New Glenn on the fairest single measure: how much of what left the pad turned out to be useful.*

## Where the numbers come from

Every number in the article is recomputed here independently: **61 of 64 checkable numbers reproduce within 2 %**, and the three that do not are recorded as corrections rather than quietly fixed.

Its central claim is rebuilt from scratch rather than taken on trust. Sweeping the staging speed on the same 5,850 t rocket puts the payload optimum near 11,500 km/h against the 6,000 km/h Starship actually flies, **worth roughly 2.2x the payload**.

The full verification log, the corrections and the sources are in [docs/physics-reference.md](docs/physics-reference.md).

Nothing here asserts a verdict. Chapters 1 to 5 teach the mechanics with no agenda; the Starship case study shows its uncertainty and lets you reach your own conclusion. Every number in the library is labelled **published**, **estimated** or **contested**, and the contested one is the one the whole argument turns on.

## Also a workbench

The app is one consumer of the physics core. A person, or a coding agent, is the other. Ask a question, get a table, a chart and a CSV:

```python
from labbook import Col, Quantity, table
from labbook.units import US                 # or METRIC
from rocketry.library import load
from rocketry.vehicle import analyse

lib = load()
rows = [analyse(lib, k) for k in ("starship_v3", "falcon9_droneship")]
print(table(rows, [
    Col("name", "Vehicle"),
    Col("total_delta_v", "Ideal delta-v", Quantity.VELOCITY),
    Col("payload_t", "Payload", Quantity.MASS, digits=1),
], formatter=US))
```

Each investigation lives in [`studies/`](studies/), one folder holding the script, the written finding and its figures, so understanding accumulates in the repository instead of evaporating in a chat log.

### Installing it

Install the current release into a `uv` project:

```sh
uv add "starship-physics-lab @ https://github.com/mbackschat/starship-physics-lab/releases/download/v0.1.0/starship_physics_lab-0.1.0-py3-none-any.whl"
```

The distribution provides both `rocketry` and `labbook`, including the rocket data needed by `load()`. It needs Python 3.12 or newer, and brings `pydantic`, `pyyaml`, `plotly` and `streamlit` with it. Importing `rocketry` touches none of those last two: the physics core depends only on `pydantic` and `pyyaml`, which is the same rule the app is built on, stated in packaging terms.

## The sources are kept, and they are held to

`studies/` is what the project **worked out**. [`docs/knowledge/`](docs/knowledge/) is what it **looked up**: compiled pages on the vehicles, engines, flights and concepts, each citing dated captures in [`raw/`](raw/) that are never edited, so recapturing a source later shows exactly which numbers moved.

The [completed-launch evidence data](data/launch-examples.yaml) keeps dated outcomes, sourced capacity claims and missing inputs available independently of calibrated vehicle presets. Referenced library flights retain ownership of their manifest and outcomes.

The part that makes this worth keeping rather than bookmarking: a page states the values it stands behind, and **the test suite fails if the rocket library disagrees with them**, naming the field and both numbers. If an operator restates a figure and only one of the two places is updated, the build goes red. Every page also carries an expiry date, and a weekly job files a single GitHub issue listing whatever is due a recheck, closing it again when nothing is.

The schema is [Open Knowledge Format](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md) with two extensions; the design and the reasoning are in [docs/knowledge-base.md](docs/knowledge-base.md).

## How it runs in a browser

GitHub Pages serves static files, and browsers only execute JavaScript and WebAssembly. Python works because **[Pyodide](https://pyodide.org) is CPython itself compiled to WebAssembly**, and [stlite](https://github.com/whitphx/stlite) packages Streamlit for it. Your browser downloads the interpreter once, then runs the very same `.py` files that run locally. Nothing is sent anywhere.

That imposes one useful discipline: every runtime dependency is a wheel the reader has to download, so there are four. The standard atmosphere is forty lines and the integrator is hand-written RK4, rather than pulling in `scipy` for either, which keeps about 15 MB out of the bundle.

It also costs one piece of plumbing. Streamlit writes the current chapter into the address bar, but a static host has no route for those paths and the browser runtime never shows the path to Python: it reports its own mount point as the URL and forwards only the query string. So the build writes its page twice, as `index.html` and as the `404.html` that answers every unmatched path, and that page moves the chapter out of the path and into the query string before Python starts. Without it, every link the app produces answers with GitHub's error page: reload a chapter, bookmark one, or share one, and it dies.

## Layout

```
src/rocketry/   physics core. SI throughout. no UI dependencies. fully tested
src/labbook/    presentation: units, palette, tables, charts, drawings, export
app/            Streamlit front end, thin glue over the two above
data/           the rocket library as editable YAML, every entry sourced
assets/         the mark, as a plain SVG file
studies/        one folder per question: script, finding, figures
raw/            captured sources, text only, dated, never edited
docs/knowledge/ compiled reference pages that cite them
deploy/         static site build, browser acceptance checks, screenshots
```

Two rules that do not bend:

1. `src/rocketry/` never imports Streamlit, Plotly, pandas or `labbook`.
2. `src/rocketry/` is SI throughout. Units convert once, at the edge. A unit bug can change a label but never a result.

A vehicle also declares what the model *cannot* represent about it. Ariane 64 and the Space Shuttle fire their boosters alongside the core, and walking a stack one stage at a time always flatters such a vehicle, so their rows say so and their agreement with a published payload is not counted as evidence.

## Development

```sh
uv sync                                          # install
uv run pytest                                    # the whole suite
uv run ruff check . && uv run mypy               # lint and types, both stay clean
uv run streamlit run app/Home.py                 # the app, locally

uv run python studies/staging-split/run.py       # answer a question
uv run python deploy/build.py                    # build the static site
uv run playwright install chromium               # once, for the browser checks
uv run python deploy/acceptance.py --local       # drive the built site in a browser
uv run python deploy/screenshot.py               # refresh the README images
uv build                                         # the wheel and sdist a release attaches to its tag
```

`deploy/acceptance.py --local` serves the built site the way GitHub Pages does and drives it in a real browser. Drop `--local` to run the same checks against the deployed site. It is the only check that sees what a reader sees, so run it before trusting a green test suite about anything user-facing.

## License

MIT, in [LICENSE](LICENSE). The article this project checks is not covered by it and is not redistributed here.

## Provenance

The source article is ["SpaceX: Wie das Starship den Kampf gegen die Physik verliert"](https://www.golem.de/news/spacex-wie-das-starship-den-kampf-gegen-die-physik-verliert-2608-211916.html), Golem.de, 14 August 2026. It is not redistributed here, only cited by link, and every number taken from it is verified independently. See [docs/physics-reference.md](docs/physics-reference.md) section 3 for the claim-by-claim log and section 10 for sources.
