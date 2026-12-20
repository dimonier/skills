## PLAS.GoverningCues - Recording FPF dependencies in card frontmatter (single home)

```episteme id="PLAS.GoverningCues" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.5.3, E.4.PFR
  coordinates_with: E.4.DPF
UseThisWhen:
  recording a card's FPF dependencies in frontmatter or auditing the dependency chain of a DPF-skill
Result:
  every card cites its governing FPF patterns once, in frontmatter, navigable without a body cue list
Solution:
  RecordInFrontmatter:
    builds_on/coordinates_with with the exact FPF PatternID
    single home
    no "Governing FPF patterns" block in the body
    self-sufficient body states its boundary in prose instead
  UseExactIDs:
    current FPF IDs (E.4.DPF, E.8, E.4.PFR, G.11), not aliases
    verify against FPF Core
  KeepChainUnidirectional:
    DPF-skill → FPF → (nothing)
    never edit FPF (E.5.3)
  RelationFunctionsOnly:
    from E.4.PFR:3.3 (builds_on, coordinates_with, specializes authored child-side)
    specialized_by derived, never authored
    :12 = one-line pointer
    relations.md generated
      or, for a prose-graph carrier — PLAS.ProseGraphCarrier — hand-maintained as the single authored home, with FPF edges kept frontmatter-only and intra-DPF edges/provenance in relations.md only
    "governs/applies-to/*all cards*" is prose, not an edge
  SkillDepsSeparate: a Skill dependencies block (agent-skill-builder) — not FPF patterns, not cited as FPF
  MakeEveryCitedIDResolvable:
    cue use (reader told to apply) → matching frontmatter edge (no orphan cue)
    mention use (ID described as content) → prose, no edge
    cite the source as FPF, never as the skill that carries it
    resolution is package-level: the Depends on line in SKILL.md names FPF + where available
    self-sufficient carrier: no FPF ID at all in the published surface (wording discipline is the author's craft rule, outside the carrier)
Stop:
  every FPF ID the card tells the reader to apply has a matching frontmatter edge
  no body cue block
Checks:
  FPF deps in frontmatter (single home)
  no body cue block
  every cue names a current FPF ID
  one graph home
  specialized_by derived
  relation functions from E.4.PFR:3.3 only
  skill deps not mislabeled as FPF patterns
  cue-use test:
    every applied ID has a frontmatter edge
    a mentioned-only ID takes no edge
    source cited as FPF
Antipatterns:
  cards with no governing cues → record in frontmatter
  broken/guessed IDs → verify against FPF Core
  an applied ID with no recorded edge → add the frontmatter edge
  DPF-skill edits FPF → block it (one-way chain)
  cue block repeated in the body → remove it: cues in frontmatter only
  invented relation function (governs/applies-to) → E.4.PFR:3.3 only
  edges duplicated in frontmatter + :12 → frontmatter only
Continues:
  PLAS.PatternBody (frontmatter schema)
  PLAS.QualityAndRefresh (graph check)
Reopen:
  FPF E.5.3 / E.4.PFR revision
  the FPF loading model changes
```
