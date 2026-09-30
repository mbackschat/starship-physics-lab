# Knowledge Base: Plan

Open work only, for the knowledge base described in [knowledge-base.md](knowledge-base.md).

**Completed items are deleted from this file, not ticked and kept.** The previous build plan died of the opposite habit: it accumulated finished milestones until two thirds of it described a project that no longer existed, and an agent reading it was actively misled. Git history is the record of what was done. This file is only the record of what is not.

When everything here is gone, delete the file.

Phase numbers are stable identifiers, not positions. A completed phase is removed and the rest keep their numbers, so a reference to "Phase 2" elsewhere does not rot.

---

## Corpus backlog

Pages worth writing are listed in [docs/knowledge/index.md](knowledge/index.md) under "Not yet covered", so the gap list sits beside the pages themselves rather than here.

## Phase 4: close the loop on Flight 14

The flight has happened and the [postflight study](../studies/flight-14-comparison/finding.md) records what can be assessed. Numerical validation remains open because cargo mass, total insertion mass and matched flight assumptions are unpublished.

- [ ] Source the current satellite cargo mass and actual insertion mass, if published.
- [ ] Establish the actual propellant loads, mission budget and return reserves before comparing with the pre-registered capacity boundary.
- [ ] Score the numerical prediction against those matched observations, then revise the model or case study if contradicted.

---

## Decided against, with the condition that would reopen it

Recorded so they are not re-litigated, and so it is clear what would change the answer.

| Rejected | Reopen if |
|---|---|
| Numeric confidence scores, 0.0 to 1.0 | Never. Categorical provenance with a named source is auditable; a float is not. |
| Vector or graph retrieval | The corpus approaches 200 pages and grep starts missing things. |
| OKF `Attested Computation` for golden numbers | OKF reaches 1.0. |
| Separate repository plus git submodule | A second project genuinely needs this knowledge base, or `raw/` exceeds a few hundred megabytes despite the text-only rule. |
| Installing a packaged LLM-wiki plugin | Never, while this project's schema is stricter than the packaged ones. |
| Separate `ingest`, `query` and `lint` skills | Never. They shared one schema, so three skills meant three copies of it. Lint became a single `pytest` invocation and needed no skill at all. One `knowledge-base` skill covers both real operations. |
