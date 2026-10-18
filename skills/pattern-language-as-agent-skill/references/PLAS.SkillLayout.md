---
id: PLAS.SkillLayout
title: "Canonical directory layout of a DPF-skill (single surface, no monolith, no reader-facing form)"
status: stable
keywords: [skill-layout, directory, references, single-surface, access-facing-carrier, edition, monolith]
dependencies:
  builds_on:
    - E.4.DPF
    - C.33
    - C.2.1
    - E.24.PUB
  coordinates_with:
    - E.4.DPF.DA
    - E.4.PFR
    - E.11.PFP
  specializes:
    - PLAS.EntryRoute
---

## PLAS.SkillLayout - Canonical directory layout of a DPF-skill (single surface, no monolith, no reader-facing form)

> **Trigger:** When scaffolding a new DPF-skill directory, reorganizing an existing one, or deciding whether the skill is the single source of truth versus a projection of a separate document.
> **Skill dependencies:**
>   → agent-skill-builder (skill anatomy)

---

### PLAS.SkillLayout:1 - Problem frame

Use this pattern to lay out the files of a DPF-skill and to fix its single-surface
decision: the skill directory is the access-facing carrier that bears the edition,
the edition is the `C.2.1` episteme constituted by the pattern bodies in
`references/`, and there is no separate monolith or reader-facing publication form.

### PLAS.SkillLayout:2 - Problem

A DPF-skill can drift into failures: a mega-`SKILL.md` that carries all subject
knowledge (reproducing a bloated monolith), an `assets/` "canonical" file that
reintroduces a second source, calling the skill "the edition" and collapsing the
carrier into the edition (`C.33`), mirroring an external standard without pinning
it, dropping a source attachment during conversion, treating version history
as authoring residue, or an authoring agent editing the installed copy in the
user-level skills directory instead of the repo carrier, silently forking the
deployed surface from the single surface, or repeating the FPF dependency cue list
in a card body instead of leaving it to the frontmatter. The layout must keep the
dispatcher routing-only, the pattern bodies atomic, the edition/carrier
distinction explicit, and the one dependency graph authored in exactly one place
(frontmatter), with `:12` a pointer, no cue block in the body, and `relations.md`
generated.

### PLAS.SkillLayout:3 - Forces

| Force | Settlement |
|---|---|
| Progressive disclosure vs one file | `SKILL.md` = routing; `references/` = on-demand bodies. |
| Atomicity vs mega-skill | One pattern per reference file (split by action, not domain). |
| Optional machinery vs bloat | `assets/`, `scripts/`, `templates/`, `scaffold/`, `evals/` appear only when used. |
| Edition vs carrier | The skill directory is the access-facing carrier; the edition is the `C.2.1` episteme recoverable from `references/`, not from the carrier. |
| Single surface vs reader-facing form | No reader-facing `E.11.PFP` form while there is no cold reader; if a reader emerges, it is a separate `E.24.PUB` projection. |
| External source vs projection | An external published standard is canonical; the skill is its derived representation, with a pin record + edition-tied refresh. |
| Single graph home vs drift | Frontmatter `dependencies` is the *single authored home* of the graph; `:12` is a pointer, card bodies repeat no cue block, and `relations.md` is generated — no hand-maintained duplication. |
| Repo carrier vs installed copy | The repo skill dir is the single *editable* surface; the installed copy in the user-level skills dir is a *read-only* deployment, synced only by the owner. |

### PLAS.SkillLayout:4 - Solution

```
<skill>/
├── SKILL.md          # dispatcher: frontmatter (name + description) + routing table
├── references/       # canonical E.8 pattern bodies, one per file
│   ├── INDEX.md      # one logical pattern index
│   └── relations.md  # GENERATED: source/edition citation + frontmatter-derived graph
├── assets/           # OPTIONAL: heavy resources only; NEVER a monolith
├── scripts/          # OPTIONAL: validators/helpers
├── templates/        # OPTIONAL: output skeletons
├── scaffold/         # OPTIONAL: init/reproduction kit (dir tree + templates + scripts copy); only with a real init task
└── evals/            # OPTIONAL: dev-only test fixtures (skill-creator); not loaded at runtime
```

1. **`SKILL.md`** is routing-only (see `PLAS.Dispatcher`).
2. **`references/`** holds the canonical bodies (see `PLAS.PatternBody`), plus
   `INDEX.md` (one logical index) and `relations.md`. A compacted runtime projection
   (`PLAS.CompactedProjection`) is a legitimate second body form here: the bodies are
   `episteme` blocks instead of `E.8` bodies, a card carries **no frontmatter**, and the
   projection names its canonical source (which owns the graph). `SKILL.md` and
   `references/*.md` are edited directly; for a **full** carrier `relations.md` is a
   **generated** projection of the frontmatter graph (`scripts/build_relations.py`),
   never hand-edited (a compacted projection does not ship it — see item 10). Its
   maintained part is the source/edition citation; its graph block is generated. That
   citation records the source **briefly**: identifying attributes only (type, code/name,
   version, domain, status, date, link or pointer). It does not restate the source's
   requirements - rule content lives in the card bodies and their `:11 SoTA-Echoing`, and a
   paraphrase here would be a second formulation of the same requirements, free to drift
   (`PLAS.QualityAndRefresh:4` item 8). When the carrier represents more than one document,
   the source surface enumerates them under a count-neutral heading - "External sources" /
   «Внешние источники» - and claims neither uniqueness nor a count, so adding a document
   never falsifies the text. `SKILL.md` carries only a one-line pointer to it.
3. **`assets/`** is for logos/data/sample payloads, never a framework monolith.
   **Preserve source attachments:** an artifact the source embeds or references
   (dashboard JSON, sample payload, schema) must be saved under `assets/`, not
   dropped during conversion. Do not discard an example just because it has no
   immediate place in a body. **Embedded draw.io diagrams:** a draw.io `<svg>` of the
   form `<svg data-type="preview" ... content="&lt;mxfile…"` is not a picture but a
   wrapper — the diagram lives, HTML-escaped, in the `content` attribute. Recover it:
   extract `content`, unescape exactly once → mxfile XML, check well-formed, save in
   `assets/` as `<semantic-base>.drawio`. Do **not** keep the wrapper `<svg>` (its
   `<foreignObject>` body is non-XHTML and opens in no tool) and do **not** regenerate
   SVG/PNG without an explicit owner request.
4. **`scripts/`** and **`templates/`** are added only when there is a real
   validation or output task; empty scaffolding is not added for completeness
   (`E.4.DPF:4`).
5. **Keep edition and carrier distinct.** Say "the skill directory is the
   access-facing `U.PresentationCarrier` bearing the edition", not "the skill is
   the edition" (`E.4.DPF` Plain vocabulary, `C.33`). The `C.2.1` identity is
   recoverable from `references/` and stays independent of the carrier.
6. **No reader-facing publication form** while there is no cold reader. If a
   reader emerges, a separate `E.24.PUB`/`E.11.PFP` projection is assembled from
   `references/` — never a second editable source.
7. **Keep authoring residue out.** DRR text, decision notes, and quality proofs are
   maintainer evidence, not skill content (`E.4.DPF:4` step 11); store them outside
   the skill. A `CHANGELOG.md` is **not** authoring residue — it is version history
   and is allowed inside by `agent-skill-builder` — but a DPF-skill does **not
   require** one: version history lives in the project vault (WRK/DEC/digest) and
   the repo's git history.
8. **`evals/` is dev-only.** Test fixtures and `evals/evals.json` (per
   `skill-creator`) live inside the skill directory but are never loaded at runtime
   and are not part of the edition; the runtime surface stays `SKILL.md` +
   `references/`.
9. **External-standard representation.** When the DPF mirrors an already-published
   external standard (`representation-of-external-standard` from `PLAS.EntryRoute`),
   the external document is canonical and the skill is a derived projection — never
   "the standard". Declare a pin record (URL + edition + status) in `relations.md`
   and tie refresh to the source's edition, not to internal signals. That record follows
   the citation form of item 2 - brief and identifying, count-neutral when several
   documents are represented (`CC-SL.15`). `SKILL.md`
   states "this skill is a representation, not the standard" in one line.
10. **One dependency graph; frontmatter is its single home.** Every edge lives in the
    card frontmatter `dependencies`, and nowhere else: FPF content edges
    `builds_on`/`coordinates_with` (FPF codes) and Specialization `specializes`
    (local/DPF codes — the parents this card narrows, authored on the **child** side;
    the inverse `specialized_by` is derived in `relations.md`, never authored).
    Relation functions come from FPF `E.4.PFR:3.3` — never invent
    one (`governs` / `applies-to` / `*all cards*` is **not** an edge, it is a content
    fact written as prose; no governor/owner relation exists). `:12 Relations` carries
    only a **one-line pointer** to the frontmatter and does **not** repeat the edges
    (no duplication). `relations.md` is a **generated** readable projection of the
     intra-LPF graph, rebuilt by `scripts/build_relations.py` (`--check` validates), and
     is never hand-edited — one authored home, derived views (`E.4.PFR:3.2`). This
     specialization key is a local extension of FPF's frontmatter (which
     carries only `builds_on`/`coordinates_with`); the Specialization semantics still
     trace to `E.4.PFR:3.3`. The carrier ships the **canonical** `build_relations.py`
     contract — a regenerate mode **and** a `--check` mode that exits non-zero on drift,
     `BEGIN`/`END` markers, and no card edits (`PLAS.QualityAndRefresh:4` item 5). When
     the intra-LPF Specialization graph is **empty** (sibling cards, none `specializes`),
     the generator emits an explicit **stub** line instead of an empty graph, so a
     legitimate projection is never read as a generation bug. The stub has **two forms**:
     with FPF content edges present — "FPF content edges live only in card frontmatter";
     with none present (self-sufficient carrier, no `builds_on`/`coordinates_with`) —
     "and no FPF content edges (self-sufficient carrier)"; `--check` accepts both. **Scope:** this item
     governs every carrier that **ships** `relations.md`/the generator; a compacted
     runtime projection (`PLAS.CompactedProjection`) does not ship them — it carries no
     card frontmatter, and its graph/provenance live in the canonical source.
11. **`scaffold/` is an optional carrier-reproduction kit.** When a skill reproduces
    a working directory at init (e.g. a vault scaffold for an init entry path,
    `E.4.DPF` layering D5), it may carry a `scaffold/` directory: the target
    directory tree (with `.gitkeep`), template files, and a copy of the `scripts/`
    it must reproduce. `scaffold/` is not `templates/` (output skeletons) — it is a
    self-reproduction kit — and it is added only when there is a real init task, not
    for completeness (`E.4.DPF:4`).
12. **Deployment boundary (repo carrier vs installed copy).** The repo's skill
    directory — authored at `<project>/skills/<skill-name>/` (the **full** carrier) or
    `<project>/skills-compact/<skill-name>/` (a **compacted runtime projection**,
    `PLAS.CompactedProjection`) — is the single *editable* surface; authoring writes
    only there, never into the runtime install directory. The user-level skills
    directory (`~/.agents/skills/`,
    or the platform's equivalent) is a *read-only* deployment projection: the
    authoring agent may read it for reference but must never create, edit, or delete
    anything there. Syncing the repo carrier into the user-level directory is an
    **owner-owned move** — the owner performs it, never the authoring agent. This is
    the single-surface discipline extended across the deployment hop: exactly one
    editable surface, one owner of the sync, no fork/drift between repo and installed
    copy.
13. **Consumer-normative surface (reading boundary).** Name which part of the carrier
    a runtime **reading** agent is obliged to read, as distinct from the authoring /
    verification surface: the runtime-normative surface is `SKILL.md` + the
    `references/*.md` card reached through the routing table. `INDEX.md`,
    `relations.md`, the source/edition citation, and any authoring/reconstruction
    material are reference-only. Reverse-rendering a compacted notation back to prose
    (`ECPF.7`) is **not** a requirement on the consumer: a skill is read to apply the
    method, not reconstructed (`PLAS.CompactedProjection`). This boundary holds for
    every carrier form; a consumer obligation is never inferred from an authoring or
    reconstruction step.

### PLAS.SkillLayout:5 - Archetypal Grounding

**Show.** `pattern-language-as-agent-skill/` itself follows this layout: `SKILL.md` +
`references/` with `INDEX.md`, `relations.md`, and nine `PLAS.*` bodies; no
`assets/` monolith. The skill directory is the access-facing carrier; the `C.2.1`
edition is recoverable from `references/`.

### PLAS.SkillLayout:6 - Bias-Annotation

The layout is easy to over-fit by adding empty `scripts/`/`templates/`/`assets/`
"for completeness" — premature apparatus that looks mature but adds maintenance
surface without a task. Symmetrically, "the skill is the edition" is a tempting
collapse: the access-facing carrier becomes the edition and the `C.2.1` identity is
lost (`C.33`). The proportionality rule (`E.4.DPF:4`) and the explicit
edition/carrier wording are the two counterweights.

### PLAS.SkillLayout:7 - Conformance Checklist

| ID | Requirement |
|---|---|
| CC-SL.1 | `SKILL.md` contains no subject knowledge beyond the routing table and context; a bounded terms-only lexicon counts as `context` (see `PLAS.Dispatcher:4` item 2). |
| CC-SL.2 | Each pattern body lives in its own `references/*.md`. |
| CC-SL.3 | No `assets/` monolith or generated publication form is present. |
| CC-SL.4 | `INDEX.md` lists every pattern body exactly once. |
| CC-SL.5 | Edition and carrier stay distinct: the skill is the access-facing carrier bearing the edition, not the edition itself. |
| CC-SL.6 | Authoring residue (DRR, review notes, draft, ledger) is outside the skill; version history (CHANGELOG) is not authoring residue and is optional. |
| CC-SL.7 | The dependency graph has one authored home — frontmatter `dependencies` (`builds_on`/`coordinates_with` FPF codes; `specializes` local code, child-side, `specialized_by` derived); `:12` is a one-line pointer; card bodies carry no FPF cue block; `relations.md` is generated and never hand-edited. For a compacted projection (`PLAS.CompactedProjection`) the graph home is the canonical source, so cards carry no frontmatter. |
| CC-SL.8 | An external-standard DPF declares a pin record (URL + edition + status) and edition-tied refresh; it is stated to be a representation, not the standard. |
| CC-SL.9 | A source attachment (dashboard JSON, sample payload, schema) is preserved under `assets/`, not dropped; an embedded draw.io `<svg>` is recovered from its `content` attribute and saved **only** as `.drawio` (wrapper not kept, SVG/PNG not regenerated). |
| CC-SL.10 | `scaffold/` is used only for a real init/reproduction task (dir tree + templates + scripts copy), not as empty scaffolding. |
| CC-SL.11 | The authoring agent never edits the installed copy in the user-level skills directory; the sync to it is owner-owned and stated as such. |
| CC-SL.12 | A compacted runtime projection (`PLAS.CompactedProjection`) is declared as a projection naming its canonical source; its `E.8`-section CCs are N/A, the compacted readiness profile applies, cards carry no frontmatter, and readiness is declared only collectively. |
| CC-SL.13 | **A carrier that ships a graph** ships the canonical `build_relations.py` contract (regenerate + `--check`, non-zero on drift, `BEGIN`/`END` markers, no card edits); `--check` passes, and an empty Specialization graph yields the explicit stub line matching the carrier's FPF-edge presence (with FPF edges vs self-sufficient/none), never an empty/misleading graph. A compacted projection does not ship the graph. |
| CC-SL.14 | The consumer-normative surface is named (`SKILL.md` + routed `references/`); authoring/reconstruction material (`INDEX.md`, `relations.md`, `ECPF.7` reverse-render) is reference-only and not a consumer obligation. |
| CC-SL.15 | The `relations.md` source/edition citation is brief and identifying (type, code/name, version, domain, status, date, link or pointer) and never restates the source's requirements; where several external documents are represented they are enumerated under a count-neutral heading ("External sources" / «Внешние источники») with no uniqueness or count claim. |

### PLAS.SkillLayout:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
|---|---|
| Mega-SKILL.md with all patterns inline | Move bodies to `references/`; keep SKILL.md routing-only. |
| `assets/` monolith as "source of truth" | Remove it; author directly in `references/`. |
| Empty `scripts/`/`templates/` for completeness | Add only when a real task needs them. |
| "Skill is the edition" collapses carrier into edition | Say "access-facing carrier bearing the edition"; keep `C.2.1` identity recoverable from `references/`. |
| Generated publication form drifted from references | Remove the form, or mark it a separate `E.24.PUB` projection with its own check. |
| Source/edition citation duplicated across files | Keep it once in `relations.md`; other files point to it. |
| Graph edges duplicated in frontmatter and `:12` | Keep edges only in frontmatter; `:12` is a pointer; generate `relations.md`. |
| `Governing FPF patterns` cue block repeated in a card body | Remove it; FPF cues live only in the frontmatter `dependencies`. |
| External standard without a pin record | Pin URL + edition + status in `relations.md`; refresh on edition. |
| CHANGELOG treated as authoring residue | Classify as version history; not required, but allowed inside. |
| Source attachment dropped during conversion | Preserve it under `assets/`; do not drop referenced examples. |
| Embedded draw.io-SVG kept as-is (unreadable wrapper) | Recover the mxfile from the `content` attribute; save only `.drawio` in `assets/`; drop the wrapper; do not regenerate SVG/PNG. |
| Empty `scaffold/` added for completeness | Add it only for a real init/reproduction task. |
| Editing the installed copy in the user-level skills dir | Sync is owner-owned; the authoring agent works only on the repo carrier. |
| Empty `relations.md` graph presented as generated | Emit the explicit stub line when the Specialization graph is empty. |
| Truncated/forbidden `build_relations.py` (no `--check`, always rewrites, edits cards) | Ship the canonical contract: regenerate + `--check` (non-zero on drift), markers, no card edits. |
| Consumer obliged to read `INDEX.md`/`relations.md` or reverse-render | Name the consumer surface; those are reference-only. |
| The source's requirements restated inside the `relations.md` citation | Keep identifying attributes only there; rule content lives in the card bodies and their `:11 SoTA-Echoing` (`CC-SL.15`). |
| A «Единственный внешний источник» / "single external source" heading falsified by the next document | Enumerate the sources under a count-neutral "External sources" heading (`CC-SL.15`, `PLAS.SelfSufficient:4` item 1). |

### PLAS.SkillLayout:9 - Consequences

Keeping `SKILL.md` routing-only and bodies atomic gives one-hop loading and no
monolith. The single-surface decision removes drift and duplication but costs the
reader-facing form: while there is no cold reader, no `E.11.PFP` volume exists; if
a reader emerges, it becomes a separate `E.24.PUB` projection, never a second
editable source.

### PLAS.SkillLayout:10 - Rationale

The split mirrors `agent-skill-builder` anatomy (`SKILL.md` + `references/`), with
`assets/`/`scripts/`/`templates/` optional so no second source or monolith sneaks
back in. FPF keeps edition and carrier distinct (`E.4.DPF`, `C.33`, `C.2.1`): a
skill-pack is an access-facing carrier that must return to an authoritative
subject, so classifying the skill directory as that carrier — with the `C.2.1`
edition recoverable from `references/` — satisfies the `D5` layering requirement
without a monolith. Proportionality follows `E.4.DPF`: more files do not make a
framework more mature.

### PLAS.SkillLayout:11 - SoTA-Echoing

| Source line | Adopt/adapt/reject | Locus in this card | Boundary |
|---|---|---|---|
| `agent-skill-builder` "Anatomy of a Skill" (`SKILL.md` + `references/` + `scripts/` + `templates/` + `assets/`) | Adopt | Becomes the canonical directory tree; `assets/` is resource-only | Reopen when skill-anatomy guidance changes |
| `agent-skill-builder` progressive disclosure (metadata → body → resources) | Adopt | `SKILL.md` routing-only; bodies load on demand from `references/` | Reopen when the loading model changes |
| FPF `E.4.DPF`/`C.33` edition-carrier separation | Adopt | Skill directory = access-facing carrier; edition = `C.2.1` episteme in `references/` | Reopen on FPF `E.4.DPF`/`C.33` revision |
| Feedback from a crafted skill: run (a second normative document made «единственный внешний источник» false, and the directive was paraphrased into `relations.md`) | Adopt | Item 2 brief identifying citation + count-neutral "External sources" surface; `CC-SL.15`; two anti-pattern rows | Reopen when the source surface becomes consumer-reading-obligatory or the citation home moves |

Best-known line: single-surface skill anatomy. Rejected rival: "monolith + derived skill" (the
`assets/` "source of truth" pattern) — dropped to avoid fork/drift.

### PLAS.SkillLayout:12 - Relations

The dependency graph (FPF content edges + Specialization) has its single authored home
in this card's frontmatter `dependencies`; it is not repeated here. The readable
intra-LPF map is generated in `references/relations.md`.

### PLAS.SkillLayout:End
