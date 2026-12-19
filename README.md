# Custom Agent Skills Collection

Skills for AI agents in the [Agent Skills specification](https://agentskills.io/specification) format. Each top-level folder is one self-contained skill: a `SKILL.md` with metadata and routing instructions, plus optional reference cards, scripts and templates that the agent loads only when a task calls for them.

## Table of Contents

- [How to Use](#how-to-use)
  - [Installation](#installation)
  - [Example workflows](#example-workflows)
- [Project & Analysis](#project--analysis)
  - [Project Vault](#project-vault)
  - [Business Analysis](#business-analysis)
  - [System Analysis](#system-analysis)
- [Skill & Framework Authoring](#skill--framework-authoring)
  - [Agent Skill Builder](#agent-skill-builder)
  - [Pattern Language as Agent Skill](#pattern-language-as-agent-skill)
- [Reasoning, Writing & Compaction](#reasoning-writing--compaction)
  - [Agent Clarity](#agent-clarity)
  - [Episteme Compaction](#episteme-compaction)
- [Text & Document Processing](#text--document-processing)
  - [Reverse-Engineering Texts](#reverse-engineering-texts)
  - [PDF to Markdown](#pdf-to-markdown-pdf2md)
- [Note: FPF Library skills](#note-fpf-library-skills)
- [License and attribution](#license-and-attribution)

## How to Use

The agent picks a skill up automatically when a request matches its `description`. There is nothing to import or configure per task.

### Installation

1. Clone or download this repository.
2. Copy the skill folder(s) you need into a skills directory:
   - globally to `~/.agents/skills/`
   - or to your tool:
     - Claude Code: `~/.claude/skills/`
     - Cursor: `~/.cursor/skills/`
     - other IDE / agent: check its documentation for the skills location
   - or to a specific project: `<project dir>/.agents/skills/`
3. Keep the folder intact so that the path is `<skills dir>/<skill name>/SKILL.md`.
4. Restart the agent so it re-reads the skill list.

Some skills are based on the First Principles Framework and declare **Depends on:** `fpf-core`. For those, also install `fpf-core` from the [FPF Library skills repository](https://github.com/dimonier/fpf-library-skills) — see the [note at the end](#note-fpf-library-skills).

### Example workflows

**Requirements engineering**
- User: "We're kicking off a payments feature — help me pin down stakeholders and requirements"
- AI loads `business-analysis/SKILL.md`, picks the stakeholder card, then follows the requirements lifecycle: elicitation → problem-vs-solution → specification → prioritization / validation / traceability, with change management closing the loop.

**Crafting a skill**
- User: "I keep pasting the same release-checklist instructions to my agent — turn that into a skill"
- AI loads `agent-skill-builder/SKILL.md`, checks that a skill is the right layer (vs `AGENTS.md` / MCP / memory), designs the trigger `description`, and produces a validated `SKILL.md` + `references/`.

**Tightening agent output**
- User: "This status update is bloated and ambiguous — make it readable for the team"
- AI loads `agent-clarity/SKILL.md` and rewrites the message: subject and predicate recovered, terms fixed, sentence and paragraph length reduced, no preamble or invented context.

## Project & Analysis

### Project Vault

Local Practices Framework (LPF) for keeping project state in a structured markdown vault: a single decision card carrying decisions, open questions, risks and contradictions as status-based positions (open / proposed / accepted), with working tracks as the mandatory container for productive work. Ten `PV.*` cards cover the vault schema, inbox intake, state updates from meetings and briefings, two-way binding of external research, track lifecycle, artifacts, work records, initialization, migration from an older vault, and outgoing posts. Ships with the vault scaffold (`vault.py`, `export_dec.py`, templates) that the skill copies into a project.

**Use when:**
- Initializing a project vault from the scaffold (`PV.Init`)
- Processing an inbox of transcripts, PDFs, articles and research (`PV.Inbox`)
- Updating project state after a meeting or owner briefing (`PV.StateUpdate`)
- Binding external research to project entities (`PV.ExternalResearch`)
- Running productive work in a track (`PV.Track`, `PV.Artifact`, `PV.WorkRecord`)
- Sending feedback or a proposal to another system or skill (`PV.Post`)
- Migrating an existing vault to the current schema (`PV.Migration`)

**Depends on:** `fpf-core`

**Location:** `project-vault/`

### Business Analysis

Covers the full requirements lifecycle — stakeholder identification, elicitation, problem-vs-solution separation, specification, prioritization, validation, traceability and change management — plus four source-of-requirements techniques: business process modeling, use case modeling, data requirements and security requirements. Delivered as 12 compacted pattern cards, each routed from the working difficulty rather than from file order.

**Use when:**
- Identifying and managing stakeholders
- Eliciting, specifying, prioritizing, validating or tracing requirements
- Managing requirements changes and scope creep
- Modeling business processes or use cases
- Defining data or security requirements

**Skill id:** `dpf-business-analysis`

**Depends on:** `fpf-core`

**Location:** `business-analysis/`

### System Analysis

Turn an agreed problem or requirement into a self-contained system-analysis artifact — as-is → structure separation → target solution → data model → contracts → flows → security → acceptance — that directly precedes implementation and can be used to accept and trace the result. Eight `SA.*` cards cover the full 19-step analysis run, separating independent structures (carrier / address / access / lifecycle), repairing conflated terms, verifying as-is against code and sources, comparing solution options with the honest price of the choice, designing contracts, mapping trust boundaries and threats, and building acceptance scenarios with requirement traceability. Stack- and carrier-invariant; coordinates with `dpf-business-analysis` on the problem side and `dpf-systems-engineering` on the realization side.

**Use when:**
- Running a full system analysis from an agreed problem to acceptance
- Verifying the as-is state against code or sources instead of conjecture
- Separating independent structures or repairing conflated terms
- Comparing solution options and stating the price of the choice
- Designing contracts or mapping trust boundaries, threats and residual risks
- Building acceptance scenarios and requirement traceability
- Requests phrased as «системный анализ» or «постановка задачи на разработку»

**Skill id:** `system-analysis`

**Depends on:** `fpf-core`; coordinates with `dpf-business-analysis` and `dpf-systems-engineering`

**Location:** `system-analysis/`

## Skill & Framework Authoring

Methods for building the skills themselves and for authoring framework-shaped skills.

### Agent Skill Builder

Local Practices Framework (LPF) for authoring, reviewing and evolving agent skills: whether a skill is even the right guidance layer (vs `AGENTS.md` / MCP / memory), trigger design (`description`) and its empirical optimization, progressive disclosure, skill anatomy and frontmatter, atomicity, inter-skill composition, the end-to-end evaluation loop, the weak-model quality gate, placement and portability, evolution, security and trust, and opt-in material compaction. 13 `ASB.*` pattern cards.

**Use when:**
- Creating a new skill or reviewing an existing one
- Deciding between a skill, `AGENTS.md`, MCP and memory
- Designing an atomic skill with progressive disclosure and a trigger that fires reliably
- Testing whether a skill works on a weaker model before relying on it
- Compacting a skill's materials to a minimal size (opt-in, on explicit request only)

**Depends on:** `fpf-core`; carrier mechanics also draw on `skill-creator` and `episteme-compaction`

**Location:** `agent-skill-builder/`

### Pattern Language as Agent Skill

Author and improve a Domain Principle Framework (DPF) or Local Practices Framework (LPF) directly in agent-skill form (`SKILL.md` + `references/`). The skill is the carrier: reference cards are the canonical pattern bodies, with no monolith and no separate publication form. Ten `PLAS.*` cards cover the entry route, skill layout, dispatcher, pattern body, governing cues, naming, quality and refresh, the self-sufficient variant, the compacted projection, and the prose-graph carrier. Three helper scripts support authoring: `build_relations.py`, `check_frontmatter.py`, `check_kitchen_free.py`.

**Use when:**
- Deciding whether and what to author as a DPF-skill (cold start)
- Authoring a DPF or LPF as a skill, FPF-grounded or self-sufficient
- Evaluating, improving or refreshing a DPF/LPF skill
- Packaging a deliberately compacted runtime projection of a framework

**Depends on:** `fpf-core`, `agent-skill-builder`, `episteme-compaction`

**Location:** `pattern-language-as-agent-skill/`

## Reasoning, Writing & Compaction

Methods for producing and inspecting structured text: plain agent output and token-economical episteme notation.

### Agent Clarity

Make an agent's output to a human plain, unambiguous and short while preserving technical meaning. Five `CLR.*` cards cover plain rewriting (recovering the governing message, predicates, participants and referents), controlled language (terms, verb forms, voice, sentence length, noun clusters), minimal output, readability, and dialogue ergonomics, plus an abridged `EXD.ExplanationDesign` card for the receiving side. Rules are language-agnostic and written for English and Russian use.

**Use when:**
- Rewriting a draft answer, explanation, status update or review comment for a human reader
- Cutting preamble, apology and noise while keeping the claim and the action
- Fixing ambiguous terms, overlong sentences, or a missing referent
- Deciding how much explanation a reader actually needs

**Depends on:** `fpf-core`

**Location:** `agent-clarity/`

### Episteme Compaction

Lossless compaction of epistemes: prose ↔ compact typed-slot notation at the F4–F5 formality level (~65% median token savings, measured on the instruction-file corpus), with a source-claims vs `[bracketed]` split and reconstruction back to the source. Eight `ECPF.*` cards cover the formality gate, the core typed-slot render, Γ aggregation and F-G-R-CL trust metrics, evidence provenance / ADI reasoning, strict-distinction checks, admission of a rendering, reverse render, and round-trip drift governance. This is compaction, NOT narrativization.

**Use when:**
- Writing diagnostics, ADRs, code reviews, status reports or trust assessments for agent consumers
- Rendering prose claims as typed slots with provenance and trust metrics
- Reconstructing prose from a compact episteme (reverse render)
- Any context where token economy AND auditability matter

**Do NOT use for:** narrativization, casual chat, teaching, non-technical audiences, creative tasks.

**Depends on:** `fpf-core`

**Location:** `episteme-compaction/`

## Text & Document Processing

Skills for working with finished texts and documents: reverse-engineering existing texts into reusable blueprints, and extracting PDF content into Markdown.

### Reverse-Engineering Texts

Turn a finished text into a reusable `TeardownBlueprint`: reverse outlining, thesis and hook, macro-structure, argument map with evidence anchors, Ethos/Pathos/Logos mapping, and framework detection (AIDA, PAS, PASTOR, BAB). Supports immanent, transcendent and hybrid analysis modes, plus a mandatory ambiguity model when several readings are plausible, quality gates, and a strict output contract (blueprint first, human-readable report only as a derivation).

**Use when:**
- Analyzing how a text works: thesis, hook, structure, argument moves
- Extracting a blueprint to reuse in writing, specs, prompts or marketing
- Comparing an internal reading with external sources
- Handling a text whose intent or key terms are genuinely ambiguous

**Location:** `reverse-engineering-texts/`

### PDF to Markdown (pdf2md)

Extract PDF content into clean Markdown: text as-is via `pdfplumber`, plus image and diagram meaning via a local vision-language model (LM Studio, Ollama, vLLM or any OpenAI-compatible endpoint). Supports recursive batch processing, resume/retry, and custom VL prompts.

**Use when:**
- Converting presentation decks, slides and diagrams to text
- Extracting conference talks, workshops or technical reports from PDF
- Transcribing PDFs where plain text extraction is garbled
- Batch-processing a directory of PDFs with automatic skip of already-processed files

**Do NOT use for:** pure-text PDFs (use `pdfplumber` directly), filling PDF forms (use the `pdf` skill), scanned documents without selectable text.

**Dependencies:** `pip install pdfplumber pypdfium2 pillow requests` plus a local VL model (default: `qwen/qwen3-vl-8b` via LM Studio).

**Location:** `pdf2md/`

## Note: FPF Library skills

The FPF core and the domain frameworks it governs now live in a separate repository: **[dimonier/fpf-library-skills](https://github.com/dimonier/fpf-library-skills)**. It contains `fpf-core` (the root of the dependency chain), 40 `dpf-*` domain frameworks, and the `fpf-library-sync` maintenance tooling.

Install that repository alongside this collection whenever a skill here declares **Depends on:** `fpf-core`. The FPF-based skills in this repository (`agent-clarity`, `agent-skill-builder`, `business-analysis`, `episteme-compaction`, `pattern-language-as-agent-skill`, `project-vault`, `system-analysis`) are compacted runtime projections or FPF-grounded DPF/LPF carriers: they keep the method, triggers and routing, while provenance, full pattern bodies and the dependency graph stay in their canonical sources.

The framework itself is by Anatoly Levenchuk: [github.com/ailev/FPF](https://github.com/ailev/FPF) (CC BY 4.0).

## License and attribution

This repository and every skill in it are released under the [MIT License](LICENSE) (© 2026 Dmitry Ulanov). Where FPF Library material is quoted or abridged, the upstream attribution applies: framework text © Anatoly Levenchuk, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
