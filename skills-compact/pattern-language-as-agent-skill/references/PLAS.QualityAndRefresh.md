## PLAS.QualityAndRefresh - Evaluating, improving, and refreshing a DPF-skill

```episteme id="PLAS.QualityAndRefresh" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.4.DPF.DA, E.21, E.23, G.11
  coordinates_with: E.22, E.19, E.4.PFR, F.18, F.19
UseThisWhen:
  after a DPF-skill seed exists — before relying on it, and again whenever sources, FPF, or local use change
Result:
  a verdict on package adequacy + pattern quality + a named refresh-trigger list
Solution:
  FramePurpose: E.22 when not already scoped
  PackageAdequacy: E.4.DPF.DA all D1–D12 coordinates; the PFM1–PFM12 sub-pass marked N/A (no reader-facing form)
  PatternQuality:
    E.21 per body; seed until pass (CC-QR.2: a per-coordinate E.21 result + ≥2 distinct feedback-driven repairs in the trailing month)
    wording-pass: read every hand-authored body + SKILL.md once as prose (F.19); outcome = corrected text or a named blocker; behavioral rules are written as imperatives (PLAS.PatternBody item 10); before/after evidence outside the carrier
  MachineFrontmatterCheck:
    parse every card frontmatter + description YAML; fail on any error
    parametrized by carrier: id-prefix/template + status set (seed/stable | source-faithful/case-validated | no-frontmatter for a compacted projection)
    compacted profile: an absent sanctioned slot is a legal state (omitted ≠ lost; slot omission per PLAS.CompactedProjection)
    compacted profile: code-coverage — machine-extractable source identifiers (FPF pattern codes, U.-types, CC-IDs) ⊆ the output's set; threshold 100%, missing listed; each unrestored identifier needs an allow-list entry with a justification (allow-list lives in the check artifact, not the carrier)
    the coverage check is a deterministic set-difference — a cheap first barrier, necessary not sufficient for losslessness; it does not replace selective human comparison
    INDEX ↔ references consistency; reject a readiness: key or a body cue block
  GraphCheck:
    build_relations.py --check (fails on drift; empty Specialization graph → explicit stub); :12 pointer; no cue block; no pseudo-edges
    self-sufficient carrier: also grep for authoring-infra leaks (DEC-/TRK-/WRK-/Q-/CON-/RISK-, инбокс/inbox/outbox, project-vault/)
  Improve: E.23 loop, separate reviewer + a target level
  WeakModelGate: a weaker model follows every step without inventing steps or asking for clarification
  Refresh: G.11 — source change, FPF edition change, local misuse telemetry, supersession
    new normative source → transfer requirements before editing: place in the one covering pattern (or author a new one); reproduce source wording literally; name new terms by local convention + record divergence in :11
  OwnerPerformedSync: a repo change is materialized into the installed copy only by an owner-performed sync
Stop:
  D1–D12 + E.21 + wording-pass + machine checks pass; refresh triggers named
Checks:
  D1–D12 evaluated, not assumed from a build
  each body has an E.21 result or an explicit seed; seed→stable needs E.21 + ≥2 repairs
  separate reviewer + target level
  refresh triggers named
  publication-form checks N/A, not silently dropped
  machine frontmatter check passes (parametrized by carrier)
  compacted: absent sanctioned slot legal (omitted ≠ lost); code-coverage 100% or allow-list with a justification
  graph check passes; canonical build_relations.py contract shipped
  wording-pass done; before/after evidence outside the carrier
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
  a compacted-profile check demanding every sanctioned slot → an absent slot is legal; loss is caught by code-coverage, not slot presence
  coverage skipped as "already LEAK/DROP-free" → run it: a silent routing-identifier loss is invisible to structural checks
  a coverage failure "repaired" by re-rendering the same content → do not re-render; deterministic losses return — targeted repair (PLAS.CompactedProjection)
Continues:
  PLAS.CompactedProjection (compacted readiness profile), PLAS.SelfSufficient (self-sufficient checks)
Reopen:
  FPF quality-pattern revision, a new source/FPF edition, or misuse telemetry
```
