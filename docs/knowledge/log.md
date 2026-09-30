# Operating log

Append-only. One entry per ingest, query or lint pass, newest last.

Format: `## [YYYY-MM-DD] <operation> | <subject>`, so entries can be found by grep without parsing anything.

This is not a changelog for the pages themselves. Git already holds that. It is the record of *what was done to the knowledge base and why*, which git does not hold.

---

## [2026-08-16] ingest | Starship flights 12 and 13, Flight 14 plans

Captured three sources into `raw/`: Wikipedia's flight 12 and flight 13 articles, and reporting on Flight 14's planned mission, cross-checked against SpaceX's August earnings call.

Compiled four pages: `vehicles/starship-v3.md`, `engines/raptor-3.md`, `flights/flight-12.md`, `flights/flight-13.md`. The vehicle and engine pages were migrated from `docs/physics-reference.md` section 5 rather than researched fresh, to prove the format carries existing content before more is gathered.

**Found and corrected a real error.** `data/flights.yaml` recorded Flight 12 as `2026-05-01` with month precision. It flew 22 May 2026. The payload description said "22 Starlink V3 mass simulators"; it was 20 simulators plus 2 working satellites, which matters because it was the first Starship to deploy working hardware. Corrected in `3cf3139`.

**Recorded an unresolved source conflict.** Wikipedia's flight 12 article calls the two working satellites modified Starlink V2; its launch list calls them V3. Mass and count agree, so nothing computed here changes. Left as a disagreement in both the page and the library note rather than silently picking one.

**Noted a discrepancy already known but not written down.** Raptor 3 sea-level Isp is 327 s in the library, following the source article, against Wikipedia's 330 s for the Block 3 stack. About 1 %, inside the project's precision target, but it propagates into every delta-v from that engine.

## [2026-08-16] ingest | Flight 14 pre-registration

Pre-registered the model's Flight 14 prediction in `studies/flight-14-prediction/` before the flight, committed as `6d6acb4`. The falsifiable claim is the 296 to 298 t total reaching orbit, which moves by 0.8 % across a 135 t range of dry-mass assumptions, not the payload split, which moves by a factor of five.

## [2026-08-16] ingest | Vehicles, engines and the physics concepts

Added `vehicles/falcon-9.md`, `vehicles/super-heavy-v3.md`, `vehicles/ariane-6.md`, `vehicles/saturn-v.md`, `engines/merlin-1d.md` and `concepts/starlink-v3.md`, all migrated from `docs/physics-reference.md` section 5 and the library rather than researched fresh.

Then seven concept pages: the rocket equation, mass fractions, ascent losses, staging, reuse, propellant choices, and reentry with the scaling exponent.

**Corrected a scoping mistake.** The original rule was that a page earns its place only by backing an entry in `data/`. That produced an index of the library rather than a knowledge base, and left every piece of physics the app teaches unwritten. Concept pages carry no `feeds` and are none the worse for it; the schema already allowed this and nothing needed changing.

**Recorded a model limit prominently.** Ariane 64's page states that the computed payload runs about 50 % high because a serial model of a parallel burn always flatters the vehicle, and that the entry is trustworthy for the upper-stage comparison and not for payload. That limit was already in `tests/test_library_calibration.py`; it was not anywhere a reader would find it.

**Fixed a bug the ingest exposed.** An unquoted colon in a `description` broke YAML parsing, and the error named the offending line but not the file it was in. `Page.read` now wraps parse failures with the path.

## [2026-09-30] ingest | Flight 14, Spectrum, Zhuque-3 and Pallas-1

Reviewed all ten supplied URLs. Read the Starship preflight and Spectrum analyses across both listed Golem pages, and Zhuque-3 across all three. The latest Starship report lists one page. Captured source summaries with original and relevant inline links, rather than redistributing complete copyrighted articles. Saved matching summaries to the requested Downloads folder. heise and the gifted SPIEGEL article were readable by direct HTTP even though the web tool could not open them.

Independently read SpaceX's JavaScript-rendered Flight 14 recap in a browser and cross-checked its date against other reporting. Recorded the existing flight row as flown on September 28, with orbital delivery and all satellites deployed. The September 29 date supplied at ingest was not the launch date. SpaceX explains intentional booster propellant depletion and flight termination after the landing burn; reporting its destruction as an unplanned terminal failure would misrepresent the outcome. Planned timeline values were not copied into observed event fields.

**Unknown cargo mass stays unknown.** The operator does not publish the manifest mass. Historical unit-mass extrapolation and the newer rounded satellite estimate disagree; both remain conditional. `payload_t` stays null while `reached_orbit` becomes true. No dry mass, propulsion input, recovery reserve or golden number was retuned to match the reports.

**The central question survives, but the promised decisive measurement does not.** Wrote a separate [postflight study](../../studies/flight-14-comparison/finding.md), preserving the August prediction and script. Updated chapters 7 and 10, the README and live context: orbital delivery is established, maximum reusable payload is not. Conditional cargo estimates exceed the default heavy-ship scenario's ceiling, so the flight cannot be sold as confirmation of the article. A matched cargo/configuration measurement is needed before declaring the ceiling refuted.

**Corrected an interpretation of the model.** The near-constant total from a dry-mass sweep belongs to the solver's capacity boundary. It is not a guaranteed insertion mass for a lighter test load that can cut off early with unused propellant. Also removed the claim that historical satellite totals independently corroborate a current unit mass: shared assumptions and the mixed Flight 12 payload prevent that conclusion.

Compiled vehicle pages for [Spectrum](vehicles/spectrum.md), [Zhuque-3](vehicles/zhuque-3.md) and [Pallas-1](vehicles/pallas-1.md). Operator updates resolve heise's initial uncertainty over Spectrum payload deployment. Xinhua corroborates Zhuque-3's recovery and settles the Beijing/UTC date difference. Galactic Energy's postflight reports confirm Pallas-1's September debut, superseding the August launch-window report. All three matter to the knowledge base, but the reviewed sources lack supported stage masses and complete current performance/recovery frames for honest simulation presets. Gross mass and advertised cargo capacity cannot substitute for those inputs.

The roundups' funding announcements and other proposed launchers remain research candidates. Recovery is distinguished from reflight and routine reuse; current Zhuque-3 and the planned upgrade are kept separate. Follow-up work is documented in the [index](index.md), rather than inventing model data.

Following the user's request to retain and broaden the lab, made the original article one case study within a physics-and-launch-evidence purpose. Added [What a launch proves](concepts/launch-evidence.md), connecting the four launches to capacity, recovery and reflight, with an evidence watchlist for upcoming missions. The homepage now connects launch evidence to the fleet and recovery interactions and qualifies the modelled capacity boundary. The broader framing does not depend on declaring the still-open payload question obsolete.

## [2026-09-30] audit | Expanded source coverage and completed-launch scope

Preserved the initial summaries and added expanded source captures, bringing the detailed Downloads notes into the repository. Rechecked nine available article bodies, including both Starship preflight pages, both Spectrum pages and all three Zhuque-3 pages on Golem. The latest Golem Starship report lists one page. The SPIEGEL gift link has since exhausted access; retained earlier notes but cannot certify a fresh complete body audit. Coverage does not mean every reported claim has been independently verified.

Added six primary captures: LandSpace's Y2 report and current product specifications, Isar's first-flight investigation, ESA's Launcher Challenge contracts, Starlink V3 communications specifications and Galactic Energy's postflight sequence. Compiled their relevant facts into the vehicle, payload and flight pages. Corrected the interpretation of Spectrum's first-flight failure, kept Zhuque-3 engine variants and recovery frames distinct, and distinguished preparation for Pallas-1 second ignition from an observed firing. Satellite network performance does not establish cargo mass. Stage inputs and Flight 14's manifest remain unknown; no physics inputs or documented model outputs changed.

Removed the watchlist and upcoming-flight framing from the guide and homepage, following the explicit exclusion of schedule tracking. Completed launches remain dated teaching examples. No new simulator preset or schedule feature was added.

## [2026-09-30] compile | Completed-launch reference in the app

Added dated reference snapshots in [launch-examples.yaml](../../data/launch-examples.yaml) and connected them to the existing experiments. Referenced Starship flights resolve date, manifest, trajectory and stage outcomes from the existing flight row. Other completed vehicles remain reference examples without invented simulator presets. Sourced capability claims retain orbit, recovery mode and variant, including the unresolved frame behind Pallas-1's market range and the distinction between Zhuque-3 Y2 and current B-engine specifications. Updated page feeds to guard these snapshots. This is completed evidence, not a schedule.

## [2026-09-30] correction | Relight inference qualifications

Carried the assumptions already documented in [physics-reference.md](../physics-reference.md) section 3.2 through the [Flight 13 explanation](flights/flight-13.md) and chapter 6. Engine thrust, efficiency and the interpretation of velocity change affect the inferred total before any residual propellant is subtracted. No source was recaptured, no freshness date was extended, and no model input or result changed.

## [2026-09-30] ingest | Propulsion reliability and HLS evidence

Checked the new [Heise propulsion report and its links](../../raw/2026-09-30-heise-starship-propulsion-research-notes.md), followed its Reuters attribution through a credited syndication, and re-read the operator recaps for Flights 12–14. Added phase-specific context to those flight pages and [Raptor 3](engines/raptor-3.md), with NASA sources for historical cold-start testing and the announced Earth-orbit test architecture. The engine counts in Heise agree with the operator; successful later burns do not diagnose the ascent anomaly. Reuters and Heise share reporting rather than independently establish a cause. No confirmed anomaly-induced programme delay or replacement physics input emerged. The older linked report's first-deployment wording requires the orbital qualification. Kept the reliability gap explicit, preserved prior captures and freshness deadlines, and added no schedule tracking.

## [2026-09-30] correction | Propagate completed-flight qualifications

The broadened September 28–30 review found that [Starlink V3](concepts/starlink-v3.md)'s description and opening still implied count-to-mass measurement, while [Super Heavy](vehicles/super-heavy-v3.md)'s flight summary stopped before Flight 14 and presented tower return as demonstrated. Reconciled those summaries with the already captured evidence and corrected the [studies index](../../studies/README.md)'s description of the preserved prediction and the [article study](../../studies/article-verification/finding.md)'s unqualified orbital-mass interpretation. The [infographic record](../INFOGRAPHICS.md) now scopes its copy to modelled capacity and performance; raster replacement remains assigned to an external session. No library value, original capture or pre-registration changed.
