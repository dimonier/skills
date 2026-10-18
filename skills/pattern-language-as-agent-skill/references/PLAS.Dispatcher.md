---
id: PLAS.Dispatcher
title: "SKILL.md as routing-only dispatcher with a trigger description"
status: stable
keywords: [dispatcher, SKILL.md, description, trigger, routing]
dependencies:
  builds_on:
    - E.4.DPF
    - E.11
  coordinates_with:
    - E.11.PFP
  specializes:
    - PLAS.SkillLayout
---

## PLAS.Dispatcher - SKILL.md as routing-only dispatcher with a trigger description

> **Trigger:** When writing or revising the `SKILL.md` of a DPF-skill.
> **Skill dependencies:**
>   → agent-skill-builder (description trigger, progressive disclosure)

---

### PLAS.Dispatcher:1 - Problem frame

Use this pattern to write `SKILL.md` so the agent loads the right reference in one
hop and never pulls subject knowledge out of the dispatcher itself.

### PLAS.Dispatcher:2 - Problem

Failures recur: a `SKILL.md` that teaches the domain (reproducing the monolith), a
`description` that is too short to trigger ("Runs tests") or too long to be cheap
(300+ chars), a `description` with a bare `:` that breaks the YAML frontmatter, and
a single linear navigation rule that cannot serve a multi-use-case skill. All break
progressive disclosure or load.

### PLAS.Dispatcher:3 - Forces

| Force | Settlement |
|---|---|
| Trigger precision vs token cost | `description` names WHAT + WHEN + dependency, ~100–300 chars. |
| Routing vs teaching | `SKILL.md` body is a routing table; subject knowledge lives in `references/`. |
| Human vs agent reader | `SKILL.md` addresses the agent; there is no `E.11.PFP` reader form. |
| Single chain vs multi-use | A linear navigation rule holds for one dominant chain; several use-cases get named entry paths instead. |
| Machine parse vs prose | The `description` must stay YAML-safe (block scalar or quotes on `:` + space). |

### PLAS.Dispatcher:4 - Solution

1. **Frontmatter.** `name` (kebab-case, see `PLAS.Naming`) and `description`
   stating WHAT the skill does, WHEN to use it, and key dependencies
   (`agent-skill-builder` description trigger). The `description` must be
   **YAML-safe**: use a block scalar (`|`/`>`) or quotes whenever the text
   contains a `:` followed by a space or other significant YAML characters, or
   the whole frontmatter fails to parse. A **quantitative** claim in
   `description` (token saving, speed-up, size reduction, …) must be **measured and
   qualified** — name the text class/corpus and the measurement source — or be stated
   qualitatively; an unqualified figure over-promises exactly on the classes where it
   was not reproduced.
2. **Bounded context (+ optional bounded lexicon).** One short line naming the
   domain/use frame. An **optional** size-bounded **lexicon** block may sit in
   `SKILL.md` as **context** (not subject knowledge): a two-column terms table
   «how not to say → how to say» (`Anti-pattern → Repair`-style, failure-first) of
   **terms only** — no rules, no "why", no traceable pointers to `req-*`/sources
   (those are pattern content and belong in `references/`). Hard ceiling ≈15 lines /
   one screen; when it grows or any "why"/rule appears, the terms move to
   `references/<DPF>.Glossary.md` (a non-pattern reference — cf. `BLG.QLReference`)
   and `SKILL.md` keeps a one-line pointer.
3. **Routing table.** One row per pattern card: situation → `references/X.md`. No
   subject knowledge in the cells beyond enough to route. The table is strictly
   "situation → pattern" (many-to-many, primary entry per use-case); columns for
   dependencies, cues, or edition are forbidden — FPF dependencies live in each
   card's frontmatter (`PLAS.GoverningCues`) and the intra-LPF map in `relations.md`.
4. **Navigation rule (only when a single chain dominates).** Name the first card
   to load (the entry card), then the order of the rest. A linear navigation rule
   is valid only when one dominant reading chain exists. When the skill serves
   several use-cases, drop the single linear rule and instead name each use-case's
   entry path in the routing table (e.g. "verify → all `CC-*`", "configure → flags
   + sampling + stack"), keeping the `description` promises consistent with those
   paths.
5. **Single-surface note.** State that `references/` is canonical and no monolith
   exists (`PLAS.SkillLayout`).
6. **Lookup rules.** Two cheap directives that bound expensive reads, stated in
   `SKILL.md` — write them as imperatives (what to do / what not to do), never as
   passive descriptions of state (`PLAS.PatternBody:4` item 10):
   - **Index-first ("no"):** before looking for a pattern, check `INDEX.md`; if an
     id is absent from the index, the pattern does not exist — answer "no"; do not
     open files in search of it.
   - **Read-once:** do not reopen a file you have already read — reuse its
     already-read content from your context.

### PLAS.Dispatcher:5 - Archetypal Grounding

**Show.** `pattern-language-as-agent-skill/SKILL.md`: the routing table maps nine situations to nine
references, the navigation rule starts at `PLAS.EntryRoute`, the lookup rules
(index-first "no", read-once) close the routing, and no pattern body content
appears in `SKILL.md`.

### PLAS.Dispatcher:6 - Bias-Annotation

The routing table is easy to bloat: one "helpful" sentence of subject knowledge
per row silently turns the dispatcher into a teaching surface. A `description`
tuned too short ("Runs tests") or too long (300+ chars of narrative) both break
triggering; the bias is toward either under-specifying or over-narrating the
trigger. A quantitative promise ("~65% savings") is the same bias in numeric form —
it states an effect without a measurement or its text class.

### PLAS.Dispatcher:7 - Conformance Checklist

| ID | Requirement |
|---|---|
| CC-DS.1 | `description` names WHAT + WHEN; it is the load trigger, not a summary. |
| CC-DS.2 | `SKILL.md` body is routing-only; no pattern-body content. |
| CC-DS.3 | Every reference in `references/` appears in the routing table or INDEX. |
| CC-DS.4 | The single-surface decision is stated. |
| CC-DS.5 | `description` is YAML-safe (block scalar or quotes when it contains `:` + space or other significant characters). |
| CC-DS.6 | The routing table is strictly "situation → pattern"; no dependency/edition columns. |
| CC-DS.7 | A linear navigation rule is used only for a single dominant chain; multi-use-case skills name one entry path per use-case, consistent with `description`. |
| CC-DS.8 | A quantitative claim in `description` is measured and qualified (text class/corpus + source), or stated qualitatively; an unqualified figure is not used. |
| CC-DS.9 | A lexicon block in `SKILL.md` (when present) is terms-only, failure-first, size-capped, and carries a move-out trigger; it is `context`, not subject knowledge. |
| CC-DS.10 | `SKILL.md` states the index-first rule: before looking for a pattern, check `INDEX.md`; an id absent from the index means the pattern does not exist — answer "no", do not open files. |
| CC-DS.11 | `SKILL.md` states the read-once rule as an imperative: do not reopen a file you have already read — reuse its already-read content from your context. |

### PLAS.Dispatcher:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
|---|---|
| Domain knowledge in SKILL.md | Move rules/why/summary/tracing to `references/`; keep routing. A terms-only lexicon block, bounded (item 2), is `context`, not domain knowledge. |
| "Runs tests"-style name/description | Name WHAT + WHEN + dependency. |
| SKILL.md duplicating INDEX | Routing table points to references; INDEX lists bodies once. |
| Dependency/edition columns in the routing table | Keep "situation → pattern"; move dependencies to `relations.md`. |
| One linear chain for several use-cases | Name one entry path per use-case. |
| `description` breaking YAML (bare `:` + space) | Use a block scalar (`|`/`>`) or quotes. |
| Unqualified quantitative claim in `description` ("~65% savings") | State corpus/class + measurement source, or make it qualitative. |
| Repeated reads of the same file / grepping the whole catalogue for a non-existent id | State the two lookup rules in `SKILL.md` (index-first "no", read-once); keep the routing table and `INDEX.md` in sync. |

### PLAS.Dispatcher:9 - Consequences

A routing-only `SKILL.md` gives cheap, one-hop loading and keeps the `description`
a cheap trigger, but it moves all subject knowledge into `references/` and
requires the routing table and `INDEX.md` to stay in sync when bodies are added or
renamed. A YAML-unsafe `description` breaks the load entirely, and a single linear
navigation rule breaks for multi-use-case skills. The lookup rules (index-first
"no", read-once) bound re-read and nonexistent-id search cost, but the index-first
"no" is only as correct as `INDEX.md`'s sync with the bodies.

### PLAS.Dispatcher:10 - Rationale

Progressive disclosure (`agent-skill-builder`) requires the dispatcher to route,
not teach; `E.11`/`E.11.PFP` reader-facing content is out of scope for an
agent-only skill, so `SKILL.md` addresses the agent alone and every subject claim
lives in the body it routes to.

### PLAS.Dispatcher:11 - SoTA-Echoing

| Source line | Adopt/adapt/reject | Locus in this card | Boundary |
|---|---|---|---|
| `agent-skill-builder` "Description is the trigger" (WHAT + WHEN, ~300-char ceiling) | Adopt | `SKILL.md` description states WHAT + WHEN and stays YAML-safe; the routing table is the body | Reopen when the description-trigger guidance changes |
| `agent-skill-builder` progressive disclosure | Adopt | `SKILL.md` stays routing-only; bodies load on demand | Reopen when the loading model changes |
| `skill-creator` "Prefer using the imperative form in instructions" + feedback from a crafted skill (a passive lookup rule read as a state description) | Adopt | Item 6: lookup rules are written as imperatives (do not reopen a read file; reuse its content) | Reopen when the imperative-form convention changes |
| FPF `E.11` practical entry | Adopt | Each table row maps a situation to its card | Reopen on FPF `E.11` revision |

Best-known line: description-triggered, routing-only dispatcher. Rejected rival: "SKILL.md as
mini-monolith" (the Mega-Skill anti-pattern) — dropped.

### PLAS.Dispatcher:12 - Relations

The dependency graph (FPF content edges + Specialization) has its single authored home
in this card's frontmatter `dependencies`; it is not repeated here. The readable
intra-LPF map is generated in `references/relations.md`.

### PLAS.Dispatcher:End
