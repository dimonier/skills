## PLAS.Naming - Naming the skill and PatternIDs

```episteme id="PLAS.Naming" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: F.18, F.14, E.4.DPF
  coordinates_with: E.10
UseThisWhen:
  naming a new DPF-skill or assigning PatternIDs before public references accumulate
Result:
  a name that is a handle for use + stable PatternID addresses that survive reordering
Solution:
  SkillName:
    recover the governed value first
    run a candidate comparison (≥2 head families, each rejected candidate with its own rationale) recorded BEFORE the choice
    kebab-case, atomic, WHAT+WHEN in the description (agent-skill-builder)
  PlainLabel: <Name> as the human-facing folder/AGENTS wording
  DPFCodePlusLocator: short stable DPF code + local locator → PatternID (<Code>.<Name>)
  KeepAddressStable:
    keep a PatternID while the recurring problem, working move, useful result, and stop/return still describe the same answer
    split/merge/replace → new ID + migration note or stop
  ReopenCondition: name the smallest change (scope or carrier) that reopens the naming settlement
Stop:
  governed value recovered
  ≥2 head families compared and recorded
  PatternIDs stable
Checks:
  governed value recovered before the name
  ≥2 head families compared
  rejected candidates recorded
  PatternIDs stable
  position shown separately
  migration note on split/merge
  candidate comparison recorded before the choice, with a per-candidate rationale
Antipatterns:
  PatternID used as position / renumbered on move → keep the address stable
  name smuggles ontology → recover the governed value, split before naming
  candidate comparison fabricated after the choice → run + record it before choosing
Continues:
  PLAS.Dispatcher (description/name use)
  PLAS.EntryRoute (governed value)
Reopen:
  scope or carrier grows beyond the skill carrier
```
