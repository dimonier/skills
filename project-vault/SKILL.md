---
name: project-vault
license: MIT
description: >-
  Maintains project state in a markdown vault: a single decision card carrying
  decisions, questions, risks, contradictions as status-based positions
  (open/proposed/accepted). Governs working tracks as the mandatory container for
  work. Use after meetings, decisions; inbox/post; vault init, migration.
---

# Project Vault — Compacted Runtime Projection (LPF)

**Depends on:** `fpf-core` (governing method FPF)
**Bounded context:** managing project state and working tracks in a markdown vault (owner + AI assistant)
**Form & readiness:** compacted runtime projection; bodies are `episteme` blocks (F3 hybrid) with no per-card frontmatter and an in-block `Grounding (FPF)` slot; readiness (collective): `source-faithful`

## When to load which pattern

| Situation | Load |
|---|---|
| Understand the vault schema: entities, directories, ID allocation, discovery | `references/PV.VaultSchema.md` |
| Process the inbox (transcripts, PDFs, articles, research) | `references/PV.Inbox.md` |
| Update state from a meeting transcript / dialog news / repo working doc (DEC card, open/proposed/accepted) | `references/PV.StateUpdate.md` |
| Bind an external study/article/report two-way | `references/PV.ExternalResearch.md` |
| Manage tracks / continue work in a track | `references/PV.Track.md` |
| Create a track-bound artifact | `references/PV.Artifact.md` |
| Record a substantive step (WRK) | `references/PV.WorkRecord.md` |
| Initialize a new vault (scaffold copy, inbox + post channels) | `references/PV.Init.md` |
| Migrate an old vault (retire legacy kinds / directories into DEC card + artifacts) | `references/PV.Migration.md` |
| Send outgoing feedback / a proposal to another project (its declared `project_id` — the value of the `project_id: <kebab-id>` line of the root `AGENTS.md`; no fallback — no line means no address in the channel, see `PV.Post`) | `references/PV.Post.md` |

## Navigation rule

Several usage scenarios — enter per use-case (there is no single linear chain):

- **Update the vault after a meeting/briefing** → `PV.StateUpdate` (as needed
  `PV.VaultSchema` for the schema, `PV.Track` for new signals).
- **Intake** → `PV.Inbox`; route onward to `PV.StateUpdate` / `PV.ExternalResearch`
  / `PV.Track`.
- **Productive work in a track** → `PV.Track`; record steps via `PV.WorkRecord`,
  artifacts via `PV.Artifact`.
- **Initialize a vault** → `PV.Init`.
- **Migrate an old vault** → `PV.Migration`.
- **Send feedback to another project** → `PV.Post`; the recipient processes
  it as a normal `PV.Inbox` arrival.

## Lookup rules

- **Index first, then "no".** Before looking for a pattern, check `references/INDEX.md`. If the id is not listed there, the pattern does not exist — answer "no"; do not open files searching for it.
- **Read once.** Do not reopen a file you have already read — reuse its already-read content from your context.

## Single surface

`references/` is the canonical surface of this projection (no monolith, no reader-facing form). The runtime-normative consumer surface is `SKILL.md` (routing + collective readiness) + the routed `references/PV.*.md` episteme block; `INDEX.md` is reference-only.

## Guardrails

When a judgment is ambiguous (a decision's status, material binding, a
risk/contradiction wording, any action that may diverge from the owner's intent) —
**ask the owner, do not decide silently**. The remaining constraints are in the
`Checks` slot of each `references/PV.*.md`.

## License and attribution

© 2026 Dmitry Ulanov. This skill is licensed under the MIT License (see `LICENSE`). Based on the First Principles Framework (FPF) by Anatoly Levenchuk, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). FPF patterns are supplied by `fpf-core`.
