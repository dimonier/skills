## PLAS.ProseGraphCarrier - Small FPF-grounded DPF with a hand-maintained relations.md (prose-graph carrier profile)

```episteme id="PLAS.ProseGraphCarrier" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.4.PFR, E.4.DPF
  coordinates_with: G.11
UseThisWhen:
  a small FPF-grounded DPF (≈ ≤ 15 cards) is authored or audited
  its references/relations.md is (or is proposed to be) a hand-maintained single home for intra-DPF edges and provenance, not a generated projection
Result:
  one authored home per edge kind without dead generator apparatus, inside hard bounds — the profile-exception to the generated-graph norms (CC-SL.7/CC-GC.3/CC-SL.13)
Solution:
  DeclareProfile:
    state in SKILL.md that relations.md is hand-maintained
    bounds are conjunctive and hard: ≈ ≤ 15 cards AND no named receiver needing a regenerable graph
    violating either bound → migrate to the generator contract (CC-SL.13), never silent hand-editing
  OneHomePerEdgeKind:
    FPF content edges (builds_on/coordinates_with) only in card frontmatter
      no body cue block, no :12 edge list, no SKILL.md cues column (absolute: CC-PB.3/CC-GC.1/CC-GC.2/CC-GC.4 are not relaxed)
    intra-DPF edges, provenance, sibling-DPF relations, compatibility/deprecation, refresh triggers only in relations.md prose
      the file is the single authored home, not a projection
    a local Specialization fact, where needed, is prose child-side in relations.md
    the inverse is never authored
  Pointer12: one-line pointer (plus at most a one-line provenance pointer), never an edge list
  NoGenerator:
    build_relations.py is not shipped (CC-SL.13 exception, CC-QR.7 generator requirement N/A)
    anti-drift = residual mechanical checks + one continuous read of relations.md as prose after each edit
    residual checks:
      no cue block
      :12 pointers only
      no forbidden relation keys (governs, applies-to, siblingOf, specializedBy)
  FunctionClosure:
    relation functions only from E.4.PFR:3.3
    an invented function (siblingOf/specializedBy) is rewritten as a prose fact, not an edge
  PublishedProvenance:
    CC-SL.15 form, kitchen-free (CC-SL.16)
    sources by name + edition + status
    decision ids, work records, event history outside the carrier
Stop:
  profile declared
  both bounds hold
  one home per edge kind
  :12 pointers only
  residual checks pass
Checks:
  profile declared
  bounds hold (≈ ≤ 15 cards, no regenerable-graph receiver)
  violation → migration, not silent hand-editing
  FPF edges frontmatter-only
  no cue block, no :12 edge list, no SKILL.md cues column
  relations.md = single hand-maintained authored home (exception to CC-SL.7/CC-GC.3), not a generated projection
  every :12 is a one-line pointer
  no build_relations.py shipped
  residual mechanical checks pass
  relation functions from E.4.PFR:3.3 only
  invented ones are prose
  published provenance CC-SL.15 + kitchen-free (CC-SL.16)
Antipatterns:
  hand-edited relations.md above the bound → migrate to the generator contract (CC-PGC.1)
  a body cue block or cues column reintroduced "because there is no generator" → frontmatter-only is absolute, not a generator side-effect
  invented relation function (siblingOf/specializedBy) → rewrite as prose: E.4.PFR:3.3 only
  :12 grown back into an edge list → keep the pointer
  deep provenance (decision ids, work records) in relations.md → cite by name + edition, deep provenance outside the carrier
  the same edge asserted in frontmatter and relations.md prose → one home per edge kind
  a regenerable-graph receiver appears, profile kept → reopen and migrate
Continues:
  PLAS.GoverningCues (frontmatter graph home)
  PLAS.QualityAndRefresh (residual checks, wording-pass)
Reopen:
  the carrier grows past ≈ 15 cards
  a regenerable-graph receiver appears
  FPF E.4.PFR revision
```
