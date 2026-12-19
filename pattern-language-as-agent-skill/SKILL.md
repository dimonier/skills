---
name: pattern-language-as-agent-skill
license: MIT
description: |
  Compacted runtime projection of the Pattern Language as Agent Skill (PLAS) LPF.
  Author and improve a Domain Principle Framework (DPF) or Local Practices Framework
  (LPF) directly in Agent-skill form (SKILL.md + references/). Use when creating,
  revising, or maintaining a DPF/LPF as a skill, or when the user mentions
  "pattern language as agent skill". Depends on fpf-core.
---

# Pattern Language as Agent Skill (PLAS) — compacted projection

**Depends on:** `fpf-core` (governing method FPF); `agent-skill-builder` (carrier mechanics); `episteme-compaction` (for `PLAS.CompactedProjection`)
**Bounded context:** authoring, using, and evolving a DPF or LPF whose sole carrier is an Agent skill
**Source & readiness:** representation of `pattern-language-as-agent-skill` (canonical carrier at `<project>/skills/`); readiness (collective): `source-faithful`

## When to load which pattern

| Situation | Load |
|---|---|
| Deciding whether and what to author as a DPF-skill (cold start) | `references/PLAS.EntryRoute.md` |
| Setting up the skill directory layout and the single-surface decision | `references/PLAS.SkillLayout.md` |
| Writing SKILL.md as a routing-only dispatcher | `references/PLAS.Dispatcher.md` |
| Writing one pattern body in references/ | `references/PLAS.PatternBody.md` |
| Recording a card's FPF dependencies (frontmatter) | `references/PLAS.GoverningCues.md` |
| Authoring a small FPF-grounded DPF whose `relations.md` is a hand-maintained single home (prose-graph carrier) | `references/PLAS.ProseGraphCarrier.md` |
| Naming the skill and PatternIDs | `references/PLAS.Naming.md` |
| Evaluating, improving, refreshing a DPF-skill | `references/PLAS.QualityAndRefresh.md` |
| Authoring a DPF-skill with no FPF dependency (self-sufficient variant) | `references/PLAS.SelfSufficient.md` |
| Authoring/evaluating a compacted (minified) runtime projection | `references/PLAS.CompactedProjection.md` |

## Carrier layer (delegated)

Before editing the carrier — or before claiming that a carrier check has passed — load
`agent-skill-builder`: skill anatomy → `ASB.SkillAnatomy`; the `name`/`description` trigger →
`ASB.TriggerDesign`; progressive disclosure → `ASB.ProgressiveDisclosure`; atomicity/splitting
→ `ASB.Atomicity`; weak-model admission → `ASB.QualityGate`; evolution/refresh →
`ASB.Evolution`. PLAS keeps only the DPF-specific qualifications of these rules.

## Navigation rule

First load `references/PLAS.EntryRoute.md` — it decides whether a DPF-skill is the right outcome and fixes the authoring scenario (FPF-grounded vs self-sufficient; from-scratch vs external-standard). Then `references/PLAS.SkillLayout.md` for the single-surface decision and directory layout, then the mechanics cards (`PLAS.Dispatcher` → `PLAS.PatternBody` → `PLAS.GoverningCues` → `PLAS.Naming`), closing with `PLAS.QualityAndRefresh`. The self-sufficient variant routes to `PLAS.SelfSufficient`; a deliberately minified carrier routes to `PLAS.CompactedProjection`; a small FPF-grounded DPF that hand-maintains `relations.md` routes to `PLAS.ProseGraphCarrier` (hard-bounded profile exception to the generated-graph norms).

## Lookup rules

- **Index first, then "no".** Before looking for a pattern, check `references/INDEX.md`. If the id is not listed there, the pattern does not exist — answer "no"; do not open files searching for it.
- **Read once.** Do not reopen a file you have already read — reuse its already-read content from your context.

## Single surface

`references/` is the canonical surface of this projection. No `assets/` monolith and no reader-facing publication form exists. `scripts/` carries the reference authoring payload — `build_relations.py`, `check_kitchen_free.py`, `check_frontmatter.py` as pinned copies of the full carrier's canonical scripts (copy them for a downstream full carrier; not a runtime reading surface). The dependency graph and provenance live in the canonical carrier (see Source & readiness above).

## Guardrails

When a judgment is ambiguous — dropping or widening source content, placing an attachment, renaming a marker, or any choice that could diverge from the owner's intent — **ask the owner before acting**. Deployment is owner-owned: the authoring agent edits only the repo carrier; the installed copy is synced exclusively by the owner.

## License and attribution

© 2026 Dmitry Ulanov. This skill is licensed under the MIT License (see `LICENSE`). Based on the First Principles Framework (FPF) by Anatoly Levenchuk, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). FPF patterns are supplied by `fpf-core`.
