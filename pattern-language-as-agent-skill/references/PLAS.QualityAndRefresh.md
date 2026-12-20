## PLAS.QualityAndRefresh - Evaluating, improving, and refreshing a DPF-skill

```episteme id="PLAS.QualityAndRefresh" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.4.DPF.DA, E.21, E.23, G.11
  coordinates_with: E.22, E.19, E.4.PFR, F.18, F.19
UseThisWhen:
  after a DPF-skill seed exists
    before relying on it
    again whenever sources, FPF, or local use change
Result:
  a verdict on package adequacy + pattern quality + a named refresh-trigger list
Solution:
  FramePurpose: E.22 when not already scoped
  PackageAdequacy:
    E.4.DPF.DA all D1–D12 coordinates
    the PFM1–PFM12 sub-pass marked N/A (no reader-facing form)
  PatternQuality:
    E.21 per body
    seed until pass (CC-QR.2: a per-coordinate E.21 result + ≥2 distinct feedback-driven repairs in the trailing month)
    wording-pass:
      read every hand-authored body + SKILL.md once as prose (F.19)
      outcome = corrected text or a named blocker
      behavioral rules are written as imperatives (PLAS.PatternBody item 10)
      before/after evidence and dated measurement/review records outside the carrier
      cards carry only timeless qualifications (CC-PB.11)
  MachineFrontmatterCheck:
    parse every card frontmatter + description YAML
    fail on any error
    parametrized by carrier: id-prefix/template + status set (seed/stable | source-faithful/case-validated | no-frontmatter for a compacted projection)
      a self-sufficient external-standard carrier extends its set with a declared local method mode (e.g. method-guidance) only by the PLAS.SelfSufficient procedure
      an arbitrary undeclared status fails
      a parametrized reference script (check_frontmatter.py, --id-prefix/--statuses) ships under scripts/
    compacted profile:
      an absent sanctioned slot is a legal state (omitted ≠ lost — slot omission per PLAS.CompactedProjection)
      code-coverage: machine-extractable source identifiers (FPF pattern codes, U.-types, CC-IDs) ⊆ the output's set
        threshold 100%, missing listed
        each unrestored identifier needs an allow-list entry with a justification (allow-list lives in the check artifact, not the carrier)
    coverage check = deterministic set-difference — a cheap first barrier, necessary not sufficient for losslessness
    it does not replace selective human comparison
    INDEX ↔ references consistency
    reject a readiness: key or a body cue block
  GraphCheck:
    build_relations.py --check (fails on drift, empty Specialization graph → explicit stub)
    :12 pointer
    no cue block
    no pseudo-edges
    a prose-graph carrier ships no generator — its residual mechanical checks apply instead (PLAS.ProseGraphCarrier)
  KitchenFreeGate:
    scan published files (SKILL.md + references/, incl. generated surfaces) for internal-kitchen patterns (record paths, work-entity ids, session/performer ids, machine paths, infra vocabulary)
    non-zero exit on any unallow-listed hit
    run before reliance and before any sync/mirror
    norm text naming the banned patterns rides an allow-list with a justification (check artifact, CC-QR.10 form)
    stale entries reported
    generalizes the former self-sufficient-only grep (CC-SS.6) to every carrier
    placement: contract primary (this card)
    the script ships under scripts/ (maintainer-only, edition-labeled — check_kitchen_free.py)
    a copy is a pinned derivative: pattern class untouched, allow-list is carrier data
    a compacted projection ships the copy and gates in-place against its own root
  CompactionRecheck:
    after an edit to a text a compacted projection was rendered from, re-read the projection against that text by the episteme-compaction admission evaluation (ECPF.6)
    episteme-compaction owns the form and size dimensions
      no size ceiling, line-length bound, punctuation rule or one-claim-per-line rule is set here
    the re-check is a reference reading, not a machine gate
    a form question this card cannot settle goes back to episteme-compaction
    check_compaction.py (same shipping rule as the other reference scripts) reports:
      carrier volume
      its byte share against the paired source files when given --source
      line lengths
      the ";" count inside episteme blocks
      numbers only, no pass/fail
  Improve: E.23 loop, separate reviewer + a target level
  CarrierLayerReview:
    every target of SKILL.md's Depends on is reachable from the routing table (a governing method may be named as such)
      exception compacted carrier: reachability through the routed cards (transitive) suffices
    name at least one applied agent-skill-builder gate (CC-SA.1–2, CC-TD.1/5, CC-QG.1–3, CC-EV.1/3) and record its result outside the carrier
  WeakModelGate:
    a weaker model follows every step without inventing steps or asking for clarification
    run the gate on a typical trigger prompt and record the result outside the carrier (a declared criterion is not a run)
  Refresh: G.11 — source change, FPF edition change, local misuse telemetry, supersession
    new normative source → transfer requirements before editing:
      place in the one covering pattern (or author a new one)
      reproduce source wording literally
      name new terms by local convention + record divergence in :11
  OwnerPerformedSync: a repo change is materialized into the installed copy only by an owner-performed sync
Stop:
  D1–D12 + E.21 + wording-pass + machine checks pass
  refresh triggers named
Checks:
  D1–D12 evaluated, not assumed from a build
  each body has an E.21 result or an explicit seed
  seed→stable needs E.21 + ≥2 repairs
  separate reviewer + target level
  refresh triggers named
  publication-form checks N/A, not silently dropped
  machine frontmatter check passes (parametrized by carrier)
    a declared local method mode enters the status set only by the PLAS.SelfSufficient procedure — an undeclared status fails
  compacted: absent sanctioned slot legal (omitted ≠ lost)
  code-coverage 100% or allow-list with a justification
  graph check passes
  canonical build_relations.py contract shipped (a prose-graph carrier: N/A — no generator shipped, residual checks instead, PLAS.ProseGraphCarrier)
  a compacted projection ships the reference scripts but no graph
  kitchen-free gate passes before reliance and before any sync/mirror (CC-QR.11)
  compaction conformance re-read after an edit to the rendered-from text: episteme-compaction ECPF.6 used as a reference (CC-QR.13)
  check_compaction.py figures are input, never a verdict
  no local threshold
  Depends-on targets reachable from the routing table
    exception compacted carrier: reachability through the routed cards (transitive) suffices
  a carrier-layer review names an applied agent-skill-builder gate + its result outside the carrier (CC-QR.12)
  wording-pass done
  evidence + event records outside the carrier
  source-change transfer follows the three rules (one covering pattern, literal wording, local naming + :11 divergence)
Antipatterns:
  "works in the demo" = adequate → run D1–D12 + E.21
  improvement without characteristics → frame with E.22
  publication checks forced on a skill → mark N/A
  frontmatter never parsed → run the cheap YAML check
  a checker hardened to one carrier applied to another → parametrize by carrier
  graph views drift → frontmatter single home, regenerate relations.md
  --check never fails (truncated script) → ship the canonical contract
  a new source requirement dropped into a neighbour card → one covering pattern (or author new)
  source wording extended → reproduce literally
  the source's verbatim term adopted as the local name → local convention + :11 divergence
  structural conformance read as prose correctness → run the wording-pass
  a compacted-profile check demanding every sanctioned slot → an absent slot is legal, loss is caught by code-coverage, not slot presence
  coverage skipped as "already LEAK/DROP-free" → run it: a silent routing-identifier loss is invisible to structural checks
  a coverage failure "repaired" by re-rendering the same content → do not re-render (deterministic losses return): targeted repair (PLAS.CompactedProjection)
  the kitchen gate skipped as "generated, hence clean" → run it: the ECPF case was clean only by accident of a delete-list
  an allow-list entry without justification, or stale → every entry names exception + reason, remove stale (CC-QR.10 discipline)
  a local gate copy with an edited pattern class → pinned derivative: only the allow-list is carrier data (CC-QR.11)
  a declared dependency never routed, or a review that never opened the carrier-rules owner passes → add the carrier-layer route, name the applied gate + record the run outside the carrier (CC-QR.12)
    exception compacted carrier: reachability through the routed cards (transitive) suffices
  a size, line-length or punctuation threshold written here or enforced as a gate on a compacted projection → the compaction notation and its evaluation belong to episteme-compaction (ECPF.6), re-measure as a reference (CC-QR.13)
  a compaction measurement reported as pass/fail → the figures feed the ECPF.6 reading, the script measures, it does not judge
Continues:
  PLAS.CompactedProjection (compacted readiness profile)
  PLAS.SelfSufficient (self-sufficient checks)
Reopen:
  FPF quality-pattern revision
  a new source/FPF edition
  misuse telemetry
  a new kitchen-leak class
```
