## PLAS.SelfSufficient - Authoring a DPF-skill with no FPF dependency (self-sufficient variant)

```episteme id="PLAS.SelfSufficient" context="PatternLanguageAsAgentSkill"
UseThisWhen:
  the authoring scenario fixed in PLAS.EntryRoute selects self-sufficient: a DPF-skill that must carry no external dependency of the FPF kind
Result:
  a self-sufficient DPF that keeps section semantics, status semantics, and governing cues from drifting, without FPF
Solution:
  DeclareBoundary:
    one explicit statement in SKILL.md naming (a) no FPF dependency and no FPF governing cues, (b) its source of truth (an approved external document, or "none / from scratch")
    more than one external document → count-neutral "External sources" heading, no uniqueness/count claim
  InlineSectionSemantics: one line per section in SKILL.md, not the full 12-line E.8 table
  ReuseTwoReadinessModes:
    source-faithful vs case-validated grounded on the declared source (not E.21)
    a self-sufficient card carries the mode explicitly in status (the exception to CC-PB.5)
  RecordDepsWithoutFPF: builds_on/coordinates_with name only real deps (the source standard, other self-sufficient skills); a Skill dependencies block (agent-skill-builder) takes the place of FPF deps
  KeepCarrierIndependentCards: PLAS.SkillLayout, PLAS.Dispatcher, PLAS.PatternBody still govern carrier mechanics; only the FPF-governing layer is dropped
  KeepWordingDisciplineAsAuthorsCraftRule:
    F.18/F.19 are the author's craft rules, applied outside the carrier; cite no FPF ID in the carrier; no declared craft-rule line is required (its absence is not a nonconformity)
  CarryNoAuthoringInfraCitations:
    no vault entity ids (DEC-/TRK-/WRK-/Q-/CON-/RISK-), no "inbox"/"outbox", no project-vault/…/sources/… paths in bodies/INDEX/relations
    cite sources by bare filename or a reader-meaningful descriptor
Stop:
  boundary statement + compact inline semantics + two modes + deps without FPF; no FPF ID in the carrier
Checks:
  boundary statement names its source of truth; count-neutral for several documents
  no FPF ID anywhere in the carrier (no governing cue, no craft-rule citation)
  section semantics inlined compactly (one line per section)
  status carries an explicit mode (source-faithful vs case-validated)
  carrier-mechanics rules still hold (routing-only SKILL.md, one body per file, YAML-safe description)
  no authoring-infra leaks; every FPF ID is a leak (no exemption)
Antipatterns:
  self-sufficient but still citing FPF → drop the cues, declare the boundary statement
  full E.8 table inlined → compact one-line list
  no boundary statement → declare the source of truth in SKILL.md
  status without a mode → name source-faithful vs case-validated
  reinventing agent-skill-builder mechanics → delegate layout/trigger/atomicity
  vault internals leaked into a body → cite by bare filename/descriptor
  prose unproofed "because no FPF dependency" → apply F.18/F.19 as the author's craft rule + read bodies as prose
  an FPF craft-rule line inserted to pass → remove it; the carrier cites no FPF ID
  "single external source" falsified by the next directive → count-neutral heading
Continues:
  PLAS.EntryRoute (scenario selection)
Reopen:
  the DPF re-grounds on FPF, or F.18/F.19 change
```
