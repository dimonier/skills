## PLAS.EntryRoute - Deciding whether and what to author as a DPF-skill

```episteme id="PLAS.EntryRoute" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.4.DPF, E.4.PFAD, E.9
  coordinates_with: E.4.DPF.DA, C.33
UseThisWhen:
  before the first pattern body: deciding whether a new/revised DPF/LPF-as-skill is the right outcome
Result:
  fixed authoring decision
    one of five E.4.PFAD outcomes
    two authoring-scenario axes (FPF-dependency scope, source-of-truth)
    only outcome (a) proceeds to skill authoring
Solution:
  ColdReaderRoute:
    run E.4.DPF:4 steps 1–9: name the reader + the useful move + what FPF + existing DPFs + sources already provide
    then test a cheaper route or stop
  SelectOutcome:
    choose one of five E.4.PFAD outcomes:
      (a) new/revised framework
      (b) contribution to an existing framework
      (c) non-framework product
      (d) thinner publication or access route
      (e) no new product
    record in an E.9 DRR when a later-used boundary is open
    only (a) proceeds to skill authoring
    (b)–(e) → no DPF-skill
  FixAuthoringScenario:
    FPF-dependency scope: FPF-grounded (normal, FPF deps in frontmatter) vs self-sufficient (no FPF → PLAS.SelfSufficient)
    source-of-truth: language-from-scratch vs representation-of-external-standard (pin source, refresh on its edition)
  RunFrameworkScaleTest:
    E.4.DPF:4.0:
      coverage map
      problem-family sets + material relations
      representative application
      internally usable first-edition set
      honest omissions
      maintenance boundary
    pattern_count = 1 → seed/contribution, not an edition
  KeepDecisionRecordOut:
    DRR, PFAD answer, coverage rationale = maintainer evidence, not SKILL.md content
Stop:
  a non-framework outcome (b–e) selected → no skill
  outcome (a) + both scenario axes fixed + scale test run → proceed to skill authoring
Checks:
  cold-reader route run before any body drafted
  one of five outcomes explicit
  only "new/revised framework" proceeds
  framework-scale test applied
  pattern_count = 1 reported as diagnostic
  DRR / PFAD answer outside the skill
  FPF-dependency scope explicit
  self-sufficient routes to PLAS.SelfSufficient
  source-of-truth scenario explicit
  external standard pins source + refreshes on edition
Antipatterns:
  checklist promoted to a skill → keep it a checklist until scale test + E.8 bodies pass
  singleton published as a framework → report as seed/contribution
  decision record inside SKILL.md → keep DRR/PFAD as maintainer evidence outside
Continues:
  PLAS.SkillLayout for the single-surface decision + directory layout once outcome (a) is fixed
Reopen:
  a cheaper route later emerges
  the framework-scale test fails at a new count
```
