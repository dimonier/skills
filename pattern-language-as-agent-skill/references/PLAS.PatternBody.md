## PLAS.PatternBody - One E.8 pattern body per reference file

```episteme id="PLAS.PatternBody" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.8, E.4.DPF
  coordinates_with: E.21
UseThisWhen:
  drafting or revising a single pattern in references/
Result:
  one E.8-conformant body per file, atomic-loadable
Solution:
  OnePatternPerFile: named <DPFCode>.<PatternName>.md
  Frontmatter:
    id, title, status, keywords, dependencies (single graph home: builds_on/coordinates_with FPF codes, specializes local, authored child-side)
    status names only the level (seed/stable)
    readiness mode is collective in SKILL.md
    exception compacted carrier:
      no frontmatter
      identity = filename + body H1
      local links = Continues/Reopen
      FPF link = Grounding (FPF) slot in the block
  E8Sections:
    sections 1–13 mandatory in order:
      Problem frame
      Problem
      Forces
      Solution
      Archetypal Grounding
      Bias-Annotation
      Conformance Checklist
      Anti-Patterns
      Consequences
      Rationale
      SoTA-Echoing
      Relations
      :End footer
    :5 takes ONE of Tell./Show. (Пример:/Артефакт: for Russian bodies), never a pair
    exception compacted carrier:
      sections 1–13 → sanctioned episteme slot block
      no :11 SoTA-Echoing
  FillTrigger:
    state the loading situation
    no FPF cue block in the body
    a Skill dependencies block lists non-FPF skill deps
  KeepHeaderLinkFree:
    no "Governing FPF patterns" block
    no → E.* cue list
    no filesystem path out of the skill
  MarkStatusHonestly:
    status = level per card (seed/stable)
    readiness mode collective in SKILL.md (source-faithful vs case-validated)
    a seed names its reason
    self-sufficient card carries the mode in status (exception)
      a method-layer card of an external-standard carrier may carry a declared local mode per the PLAS.SelfSufficient procedure
    compacted carrier collective only
  NonOverlappingPatterns:
    record a repeated source fact once
    delegate by neighbour reference
  DoNotReconstructSourceArtifacts:
    reduce diagrams/tables to conformance-relevant rules
    preserve source-referenced artifacts under assets/
    draw.io recovered as .drawio
    recovery description in the relations.md citation, body carries only the assets/ pointer
  SoTAEchoingPerRow:
    :11 has a per-row reopen condition
    all-"Принято" legitimate for a single approved source
  WriteBehavioralRulesImperative:
    state what to do / what not to do ("do not reopen a file you have already read; reuse its content")
    keep descriptive/declarative content descriptive
    skill-creator convention
    checked by reading, not layout
  KeepCardsTimeless:
    no dated event records (measurements, reviews, sessions, syncs) in bodies or relations.md citations
      their home is outside the carrier, in the authoring project's records
    a card carries at most a timeless qualification of a claim (the number without date and procedure)
    extends the provenance-locus rule (recovery description lives in the relations.md citation)
Stop:
  body has a usable Solution
  all 13 sections filled
  a filled trigger
  an honest status
Checks:
  one pattern per file
  E.8 sections 1–13 present with a usable Solution (N/A for a compacted carrier)
  trigger filled
  FPF cues only in frontmatter (compacted: the Grounding (FPF) slot)
  status honest (seed until the package threshold)
  readiness mode collective in SKILL.md
  status = level only (self-sufficient: mode in status)
  patterns disjoint
  a repeated fact recorded once
  source diagrams reduced
  attachments preserved
  draw.io recovered as .drawio
  :11 per-row reopen condition (N/A compacted)
  :5 one marker form matching the body language
  behavioral rules written as imperatives
  descriptive content stays descriptive
  canonical cards timeless — no dated event records in bodies or relations.md citations (CC-PB.11)
Antipatterns:
  several patterns in one file → split into one per file
  skeleton with empty sections → fill Solution or mark seed
  TODO trigger / FPF cue block in body → fill trigger, deps in frontmatter
  source redundancy mirrored → record once, delegate
  diagram reconstruction of the source → reduce to rules
  embedded draw.io wrapper kept → recover the mxfile, save .drawio only
  status restating the mode per card → declare the mode collectively in SKILL.md
  fabricated "отклонено" rows → all-"Принято" is legitimate
  forcing E.8 into a compacted card → sanctioned episteme block, E.8 CCs N/A
  ambiguous judgment decided silently → ask the owner
  author's work evidence inside the body → move to the relations.md citation
  Tell. needing a matching Show. → they are alternative forms
  behavioral rule written passively → rewrite as an imperative ("do not reopen a file you have already read")
  dated chronicle entry (measurement/review/session) in a canonical card → move it outside the carrier, keep the timeless qualification (CC-PB.11)
Continues:
  PLAS.GoverningCues (frontmatter graph)
  PLAS.SkillLayout (layout)
Reopen:
  FPF E.8 revision
  a named consumer need for in-carrier history
```
