## PLAS.Dispatcher - SKILL.md as routing-only dispatcher with a trigger description

```episteme id="PLAS.Dispatcher" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.4.DPF, E.11
  coordinates_with: E.11.PFP
UseThisWhen:
  writing or revising the SKILL.md of a DPF-skill
Result:
  a routing-only SKILL.md that loads the right reference in one hop and never pulls subject knowledge out of the dispatcher
Solution:
  Frontmatter:
    name kebab-case (see PLAS.Naming); description states WHAT + WHEN + key dependencies
    description YAML-safe: block scalar (|/>) or quotes whenever it contains ":" + space or other significant YAML characters
    quantitative claim (token saving, speed-up) → measured + qualified (name the corpus + measurement source) or stated qualitatively
  BoundedContext: one short line; optional size-bounded lexicon (terms-only, failure-first, ≈15 lines) is context, not subject knowledge
  RoutingTable: one row per card — situation → references/X.md; strictly "situation → pattern"; no dependency/edition columns
  NavigationRule: only when a single dominant chain; else name one entry path per use-case
  SingleSurfaceNote: references/ is canonical; no monolith
  LookupRules:
    index-first "no": check INDEX.md; id absent → the pattern does not exist, answer "no", do not open files searching
    read-once: do not reopen a file you have already read — reuse its already-read content from your context
Stop:
  routing table covers every reference, description triggers, and no subject knowledge sits in the cells
Checks:
  description names WHAT + WHEN
  body routing-only
  every reference appears in the routing table or INDEX
  single-surface decision stated
  description YAML-safe
  routing table strictly situation→pattern
  linear navigation rule only for a single dominant chain
  quantitative claim measured/qualified or qualitative
  lexicon block (if present) terms-only, size-capped, with move-out trigger
  index-first rule stated
  read-once rule stated
Antipatterns:
  domain knowledge in SKILL.md → move to references/
  "Runs tests"-style description → WHAT + WHEN + dependency
  SKILL.md duplicating INDEX → routing points to references, INDEX lists once
  dependency/edition columns in routing table → keep situation→pattern
  one linear chain for several use-cases → one entry path per use-case
  description breaking YAML (bare ":" + space) → block scalar or quotes
  unqualified quantitative claim → measure/qualify or make qualitative
  repeated reads / grep for a nonexistent id → state the two lookup rules
Continues:
  PLAS.Naming (skill name), PLAS.SkillLayout (single surface)
Reopen:
  description-trigger or loading-model guidance changes
```
