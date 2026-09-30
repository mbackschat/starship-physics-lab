# Does Flight 14 settle the project's payload question?

**No. It establishes orbital delivery, while maximum reusable payload remains unresolved.** Keep the project's specific question, “can Starship carry 100 tonnes?”, and replace the claim that its first orbital flight would automatically settle it. This assessment is dated 30 September 2026; the [16 August pre-registration](../flight-14-prediction/finding.md) and its script remain untouched.

## Observation and prediction

[SpaceX's operator recap](https://www.spacex.com/launches/starship-flight-14), read directly in a browser, confirms delivery of 26 Starlink V3 satellites on **28 September 2026**, followed by an early deorbit and splashdown. It gives no cargo mass or total mass at insertion. The [compiled flight record](../../docs/knowledge/flights/flight-14.md) records reported orbit details, revised recovery plans and source disagreements; `payload_t` stays null.

The model still reproduces its preflight cargo ceiling of about 37.7 t at the article's assumed 220 t ship dry mass and its 296–298 t total at the capacity boundary. Those are outputs for the library's fixed mission budget and recovery reserves. They are not measurements of Flight 14.

The historical satellite average would imply about 44.3 t delivered; Ars's rounded unit estimate would imply about 52 t. These estimates would exceed the default 220 t scenario's ceiling. **The flight therefore cannot be presented as confirming the article's 40 t ceiling.** If a cargo mass above that ceiling is established for a matched mission, the corresponding model assumptions must change. At present, the satellite masses, actual propellant loads, burn margins and return reserves are not established, and the reported low-inclination orbit is not a demonstrated match to the calibrated mission budget. Neither estimate is entered as a measured payload.

Likewise, a delivered test load below 100 t cannot disprove a 100 t capacity claim. A rocket can carry less than its limit. There is no source statement establishing that this was a maximum load; neither stage was recovered for reuse. Splashdown alone also does not imply that recovery propellant was omitted: SpaceX confirms boostback, deorbit and landing burns.

## What can be scored now

The operational milestone has been achieved: Starship reached orbit and released working satellites. The pre-registration's numerical cargo and total-insertion-mass comparisons remain unscored because the corresponding measured masses and matched flight assumptions are missing. That is an evidence gap, not a successful validation of the model.

One pre-registration interpretation needs correcting without rewriting the record: **the almost constant total is a solved capacity boundary, not a guaranteed total on every flight.** `payload_curve()` solves the maximum cargo meeting the chosen velocity budget with modelled reserves. A lighter test load can reach the mission target after less propellant consumption and retain additional propellant. Without actual propellant consumption, the same boundary does not predict its insertion mass. The “strong prediction” was phrased too broadly; this study records that limit openly.

A burn duration and scalar speed change in a news report also do not provide an independent weighing. The rocket equation needs engine-produced velocity change with a known thrust/flow history; changing orbital speed, coast effects and reference frames cannot silently be treated as that quantity. Do not use the reported insertion speed increment to manufacture a total mass or dry mass.

## Is the mission still relevant?

**Retain the payload and staging investigation as a case study within the broader physics lab.** Orbital flight answers whether the current vehicle can deliver cargo at all. Chapter 7 asks how much a specified reusable configuration can carry, and how the unknown dry mass changes that answer. The new outcome does not answer that question. The lab's wider purpose is to explain rockets and compare models with launch evidence, so it can grow beyond one article without abandoning this unresolved question.

Update the public framing to reflect observed orbital delivery and the limits of comparing it with capacity. Keep the reader's dry-mass slider, the range of outcomes and both article and operator claims. A future documented payload can rule out a modelled ceiling when its mission and configuration match; a low test load cannot validate a ceiling. A demonstrated 100 t on a comparable reusable mission would answer the immediate empirical question, while the teaching model would still explain its sensitivity to mass and staging.

The [launch evidence guide](../../docs/knowledge/concepts/launch-evidence.md) extends that approach to the completed Spectrum, Zhuque-3 and Pallas-1 flights. Add supported vehicle models as their inputs become available; do not infer missing stage masses merely to reproduce a provider's capacity claim. An upcoming-flight calendar is excluded from the project.

## Assumptions and reproduction

The calculation uses the existing library and the same 9,404 m/s mission budget as the pre-registration. No propulsion input, dry mass, recovery budget or golden number was changed to fit the news. Cargo estimates from satellite count are conditional, and no observed mass gap is computed while the library holds an unknown cargo mass.

```sh
uv run python studies/flight-14-comparison/run.py
```

The script prints the flight record and reproduces the model's capacity rows. It explicitly identifies the missing quantities instead of converting them to zero or claiming that the old prediction passed.
