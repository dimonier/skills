---
name: system-analysis
license: MIT
description: |
  System Analysis (DPF) — turn an agreed problem or requirement into a self-contained
  system-analysis artifact (as-is → structure separation → target solution → data model →
  contracts → flows → security → acceptance) that directly precedes implementation and can be
  used to accept and trace the result. Use when: verifying as-is against code and sources;
  repairing conflated terms; separating independent structures; comparing solution options with
  the price of choice; designing contracts; mapping trust boundaries and threats; building
  acceptance scenarios and requirement traceability. Depends on fpf-core; coordinates with
  dpf-business-analysis and dpf-systems-engineering.
  Also use when the request is phrased as «системный анализ» or «постановка задачи на
  разработку» — the same artifact layer, named in Russian.
---

# System Analysis — compacted runtime projection (router)

**Compacted runtime projection** of the `system-analysis` skill (`<project>/skills/system-analysis/`).
**Depends on:** `fpf-core` (governing method).
**Coordinates with:** `dpf-business-analysis` (the problem side), `dpf-systems-engineering` (the realization side).
**Bounded context:** system analysis — preparation of a self-contained analysis for an agreed problem or requirement, preceding implementation.
**Readiness (collective):** `source-faithful`.

> **Purpose:** from an agreed problem or requirement, produce a self-contained system analysis — "as-is → structure separation → target solution → data model → contracts → flows → security → acceptance" — that directly precedes implementation and can be used to accept and trace the result.
> **First move:** name the artifact layer the work needs and take the matching row of the routing table — the full run when the analysis starts from scratch, the single step when only one layer is missing.
> **Not this skill when:** a management problem must still be framed (enter `dpf-business-analysis`); the system must be brought into being (enter `dpf-systems-engineering`); the analysis artifact already exists and only has to be republished in another view, which is a publication task rather than analysis.

System analysis is invariant to the choice of carrier and stack (store, database, transport, harness); no body decides them. The artifact fixes no canonical statuses and creates no decisions or requirements — statuses and cards remain the business of the invoking project.

## Routing table

| Situation | Load |
|---|---|
| Run a full system analysis (19 steps) | `references/SA.AnalysisRun.md` |
| Separate independent structures (carrier/address/access/lifecycle) | `references/SA.StructureSplit.md` |
| Repair conflated terms or objects in the analysis | `references/SA.TerminologyRepair.md` |
| Verify as-is against code or source, not conjecture | `references/SA.AsIsVerification.md` |
| Compare solution options with the honest price of the choice | `references/SA.OptionComparison.md` |
| Design contracts (write/read/errors/idempotency/pagination) | `references/SA.ContractDesign.md` |
| Map threats, trust boundaries and compliance | `references/SA.SecurityMapping.md` |
| Build acceptance scenarios and requirement traceability | `references/SA.AcceptanceScenarios.md` |

## Navigation rule

The full run is the trunk: `SA.AnalysisRun` carries steps 1–19. Take a single-step body when only one artifact layer is needed; each names in its `Continues` slot the step of the run it belongs to.

## Lookup rules

- The router is the index together with `references/INDEX.md`. An id absent from both does not exist — answer "no such pattern" and do not search further.
- Read once. A body already read is not reopened.
- FPF grounding of each body is its `Grounding (FPF)` slot; local links are its `Continues` slot.

## Single surface

`references/` is the single surface of this projection; `SKILL.md` is routing-only. The runtime-normative consumer surface is `SKILL.md` plus the routed `references/SA.*.md` episteme block; `INDEX.md` is reference-only.

## License and attribution

© 2026 Dmitry Ulanov. This skill is licensed under the MIT License (see `LICENSE`). Based on the First Principles Framework (FPF) by Anatoly Levenchuk, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). FPF patterns are supplied by `fpf-core`.
