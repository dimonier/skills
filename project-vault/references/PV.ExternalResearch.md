# PV.ExternalResearch - External research: two-way binding of reference material to entities

> **Trigger:** When a material is neither a meeting transcript nor dialog news — Knowy study, narrativization, article, talk, tutorial — and must be taken into account in decision-making.

```episteme id="PV.ExternalResearch" context="ProjectVault"
Grounding (FPF):
  builds_on: A.10, E.4.PFR, G.11

UseThisWhen:
  file reference material for decision-making: capture source, discover affected entities, propagate signals into their files (two-way), bind source to ≥1 reference-bearing entity

Result:
  material findable from the entity at the next decision: signal in each affected entity, source in sources/"Related entities"

Solution:
  capture:
    publication unit (article/transcript/PDF/post) → move file into project-vault/sources/, system move/rename, byte-exact, never read-and-re-write, rename by sense
      no changes, no additions
      no system command available → carry the content over unchanged, verify by character count
    versionable carrier (git repo/package/living docs at a stable address) → no content copy, record capture:
      owner instruction verbatim, canonical address, branch, full commit hash, clone date, list of files examined
      re-fetchable to the same state: address + commit = traceability, stronger than a snapshot
      copy content only if the owner explicitly requires it
    if needed 2–3 lines of summary (what the material is about) in the referring entity (intake WRK / track), never in the source copy
  discover:
    exact: grep -l "^status: open" project-vault/decisions/, grep -l "^status: proposed" project-vault/decisions/
    semantic: SocratiCode codebase_search for relevant DEC/TRK by topic
    determine which entities accept references and are relevant
  propagate (mandatory, two-way):
    each affected DEC: append signal to body "External signals" subsection — gist + readable source name only, no paths, no vault file names
    source → sources: frontmatter list
    body allows web-URLs only
    DEC cross-reference → frontmatter related_decisions (CC-SU.5)
  bind:
    add capture to a track's "Related entities" → "Sources"/"Artifacts", or to the sources/source/"Related entities" of a fitting DEC/TRK by topic
  atomicCardsOnlyWhen:
    material introduces a new decision/question/risk/contradiction, only strategic/long-lived, still relevant in a month/quarter
      transient → signal in a long-term DEC, not a standalone card
    purely reference material requires none
  outOfScope:
    material outside the scope of all entities → record explicitly "not bound — outside the project scope" in the referring entity (intake WRK / track)
      a deliberate decision, not an omission
  integrity:
    substantial contribution → all created entities formed and linked
    no separate index, discovery via grep/SocratiCode

Stop:
  source bound to ≥1 reference-bearing entity
  every affected entity carries the signal (two-way)

Checks:
  CC-ER.1: signal written into the file of every affected entity (two-way binding)
  CC-ER.2: source bound to ≥1 reference-bearing entity
  CC-ER.3: card body — gist + readable source name only, source only in frontmatter
  CC-ER.4: atomic cards only for a new decision/question/risk/contradiction, only strategic/long-lived
  CC-ER.5: out of scope → explicit "not bound — outside the project scope" note
  CC-ER.6: versionable carrier captured by reference (address, branch, full commit hash, clone date, examined-file list), re-fetchable, copy only if the owner explicitly requires it

Antipatterns:
  one-way capture without writing into entities → append signals to the entity files
  capture orphan without a binding → bind to an entity/track
  capture/file path in the card body → gist + readable name only, path in frontmatter
  standalone card for a transient one-off/weekly matter → signal in a long-term entity
  copying a repo/package's content into sources/ "to keep the source" → capture by reference

Continues:
  PV.StateUpdate (new strategic position), PV.Track (bind to a track's "Related entities")

Reopen:
  E.4.PFR / A.10 / G.11 revision
```
