# Do the source article's numbers hold up?

**Question.** The project started from a German article arguing that Starship carries far less payload than SpaceX claims. Before building anything on it, does its arithmetic survive independent recomputation?

**Answer. Almost entirely. 61 of 64 checkable numbers reproduce within 2 %.** Three are wrong, none of which changes its conclusions.

| Correction | Article says | Correct value |
|---|---|---|
| C1 | Binary velocity constant 6.937, giving 2428 m/s | `g0 · ln2` = 6.798, giving 2380 m/s |
| C3 | Starship landing burn costs "about 30 t" | 22 to 25 t at any plausible Isp; 30 t is a padded reserve, not a calculation |
| C4 | Falcon 9 reaches 0.875 g at T+40 s against Starship's 0.69 g | 0.766 g against 0.704 g. The mechanism is real, the effect is a third the claimed size |

The model is also well calibrated, which matters more than any single number: its Starship stack totals 9404 m/s and its Falcon 9 cross-check 9258 m/s, both squarely inside the normal 9300 to 9600 m/s band for low Earth orbit.

**The payload result depends on an uncertain input: ship dry mass.** At modelled capacity, the chosen mission budget and recovery reserves put approximately 300 t in orbit. The split between vehicle, cargo and return propellant depends on the dry-mass assumption. This is not a guaranteed insertion mass for an arbitrary test load. The [September 30 postflight comparison](../flight-14-comparison/finding.md) corrects the earlier unqualified reading; the original pre-registration remains preserved.

**Reproduce.** `uv run python studies/article-verification/run.py`

**Full log.** [docs/physics-reference.md section 3](../../docs/physics-reference.md#3-verification-log) has the claim-by-claim table, [section 4](../../docs/physics-reference.md#4-corrections-and-caveats) the corrections in detail.
