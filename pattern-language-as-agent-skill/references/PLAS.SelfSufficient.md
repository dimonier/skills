## PLAS.SelfSufficient - Authoring a DPF-skill with no FPF dependency (self-sufficient variant)

```episteme id="PLAS.SelfSufficient" context="PatternLanguageAsAgentSkill"
UseThisWhen:
  the authoring scenario fixed in PLAS.EntryRoute selects self-sufficient: a DPF-skill carrying no external dependency of the FPF kind
Result:
  a self-sufficient DPF keeping section semantics, status semantics, and governing cues from drifting — without FPF
Solution:
  DeclareBoundary:
    one explicit statement in SKILL.md naming:
      (a) no FPF dependency and no FPF governing cues
      (b) its source of truth (an approved external document, or "none / from scratch")
    more than one external document → count-neutral "External sources" heading, no uniqueness/count claim
  InlineSectionSemantics: one line per section in SKILL.md, not the full 12-line E.8 table
  ReuseTwoReadinessModes:
    source-faithful vs case-validated grounded on the declared source (not E.21)
    a self-sufficient card carries the mode explicitly in status (the exception to CC-PB.5)
    the two modes stay the base vocabulary
    exception — a declared local mode for the method layer of an external-standard carrier (cards grounded on owner decisions / external research, not the standard)
      mark them with a local mode (e.g. method-guidance) only by the full procedure:
        (a) collective declaration in SKILL.md (+ relations.md prose where kept, never a generated graph block), naming the mode and the cards it covers
        (b) checker parametrized to the declared set (CC-QR.6)
        (c) a reopen condition per covered card (:11 per-row, Reopen slot for a compacted card)
    a local mode only for the method layer of an external-standard carrier
    an arbitrary undeclared status is a nonconformity
    a declared local mode is a localized extension, not a third canonical mode
  RecordDepsWithoutFPF:
    builds_on/coordinates_with name only real deps (the source standard, other self-sufficient skills)
    a Skill dependencies block (agent-skill-builder) takes the place of FPF deps
    a tentative correspondence to an FPF pattern is not a dependency: it needs exact relied-on content and one named use
    an unverified code list has no dependency value and no legitimate home (carrier or authoring records as a placeholder)
      re-grounding re-derives the exact claims
      delete it, do not relocate it
  KeepDFPSpecificLayer:
    PLAS.SkillLayout, PLAS.Dispatcher, PLAS.PatternBody keep only the DPF-specific qualifications (single surface, E.8 sections, graph home, readiness modes)
    the general carrier discipline (anatomy, trigger design, progressive disclosure, atomicity, placement, security, evolution/refresh, weak-model admission) stays with agent-skill-builder
  KeepWordingDisciplineAsAuthorsCraftRule:
    F.18/F.19 are the author's craft rules, applied outside the carrier
    cite no FPF ID in the published surface
    no declared craft-rule line is required (its absence is not a nonconformity)
  CarryNoAuthoringInfraCitations:
    no vault entity ids (DEC-/TRK-/WRK-/Q-/CON-/RISK-)
    no "inbox"/"outbox"
    no project-vault/…/sources/… paths in bodies/INDEX/relations
    cite sources by bare filename or a reader-meaningful descriptor
Stop:
  boundary statement + compact inline semantics + two modes + deps without FPF
  no FPF ID in the published surface
Checks:
  boundary statement names its source of truth
  count-neutral for several documents
  no FPF ID anywhere in the published surface (CC-SS.2: any field, frontmatter included — no governing cue, no craft-rule citation, no tentative placeholder for later re-grounding)
  section semantics inlined compactly (one line per section)
  status carries an explicit mode (source-faithful vs case-validated)
  a method-layer card of an external-standard carrier may carry a declared local mode only by the procedure (declaration + checker parametrization + per-card reopen)
  an arbitrary undeclared status is a nonconformity
  carrier-mechanics rules still hold (routing-only SKILL.md, one body per file, YAML-safe description)
  no authoring-infra leaks
  every FPF ID is a leak (no exemption)
Antipatterns:
  self-sufficient but still citing FPF → drop the cues, declare the boundary statement
  full E.8 table inlined → compact one-line list
  no boundary statement → declare the source of truth in SKILL.md
  status without a mode → name source-faithful vs case-validated
  an ad-hoc third status invented per card without the procedure → a local mode only for the method layer of an external-standard carrier, by the full procedure (otherwise name a base mode)
  reinventing agent-skill-builder mechanics → delegate layout/trigger/atomicity
  vault internals leaked into a body → cite by bare filename/descriptor
  prose unproofed "because no FPF dependency" → apply F.18/F.19 as the author's craft rule + read bodies as prose
  an FPF craft-rule line inserted to pass → remove it: the published surface cites no FPF ID
  "single external source" falsified by the next directive → count-neutral heading
  FPF codes kept in frontmatter as a "placeholder for later re-grounding" → delete them (a tentative correspondence is not a dependency — re-grounding re-derives the exact claims)
Continues:
  PLAS.EntryRoute (scenario selection)
Reopen:
  the DPF re-grounds on FPF
  F.18/F.19 change
  a local mode spreads beyond the method layer of an external-standard carrier
  a third canonical readiness mode is proposed
```
