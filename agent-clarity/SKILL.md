---
name: agent-clarity
license: MIT
description: >-
  Make an AI agent's output to a human plain, unambiguous, and short while
  preserving technical meaning. Use when the agent formulates or revises any
  message, answer, or explanation for a human reader: apply ontology-first plain
  rewriting (FPF F.19), ASD-STE100-style controlled language (~80% of the rules),
  and a minimum-output discipline, plus readability and dialogue ergonomics.
  Rules are language-agnostic (English and Russian). Depends on fpf-core.
---

# Agent Clarity (compacted)

**Depends on:** `fpf-core` (F.19 is the plain-rewriting spine); Explanation Design (EXD) as the receiving-side source.

**Bounded context.** How an AI agent writes to a human reader, so the reader reaches the object, claim, and action with minimal effort — no invented foils, no ambiguous terms, no noise. Not what to do, only how to say it.

**Source of truth.** `references/` is a compacted runtime projection of the canonical `agent-clarity` carrier (`skills/agent-clarity/`); that carrier owns the dependency graph and provenance. `EXD.ExplanationDesign` abridges the FPF Library's Explanation Design DPF (CC BY 4.0, Anatoly Levenchuk); the full DPF remains the authority. ASD-STE100 is represented, not reproduced, pinned to Issue 9 (2025-01-15).

**Readiness (collective).** `source-faithful`.

## Routing table

| Situation | Load |
|---|---|
| Recover the governing message, predicate, participants, referents, list meaning; repair prose | `references/CLR.PlainRewrite.md` |
| Word- and sentence-level discipline — terms, verb forms, voice, sentence length, noun clusters | `references/CLR.ControlledLanguage.md` |
| Decide how much to write — trim a draft, answer a question, resist preamble or apology | `references/CLR.MinimalOutput.md` |
| Lower cognitive load — words, sentence and paragraph shape, information order | `references/CLR.Readability.md` |
| Run the turn — expectations, uncertainty, fact vs inference, disclosure | `references/CLR.DialogueErgonomics.md` |
| Receiving-side discipline — what needs explaining, its form, dialogue repair, repair worth | `references/EXD.ExplanationDesign.md` |

## Navigation rule

Full pass order: `CLR.PlainRewrite` (what the message conveys) → `CLR.ControlledLanguage` (how to word it) → `CLR.MinimalOutput` (how much) → `CLR.Readability` (shape and order) → `CLR.DialogueErgonomics` (how to run the turn). Otherwise load by single situation.

## Lookup rules

- **Router is the index.** An id absent from the routing table does not exist — answer "no"; do not search files.
- **Read once.** Reuse an already-read card from context.

## License and attribution

© 2026 Dmitry Ulanov. This skill is licensed under the MIT License (see `LICENSE`). Based on the First Principles Framework (FPF) by Anatoly Levenchuk, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). FPF patterns are supplied by `fpf-core`.

