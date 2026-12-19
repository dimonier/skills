# PV.Artifact - Creating a track-bound, self-contained and alienable artifact

> **Trigger:** When a track needs an artifact (`artifacts/YYYY-MM-DD-slug.md`) — an analysis, a project, a specification — recorded by a WRK.

```episteme id="PV.Artifact" context="ProjectVault"
Grounding (FPF):
  builds_on: A.15.1, A.15.2, E.24.PUB

UseThisWhen:
  create a track-bound artifact: match to a plan item, gather context, write self-contained and alienable, record as a WRK

Result:
  self-contained, alienable artifact in artifacts/, bound to a track/PlanItem, recorded by a WRK

Solution:
  AR1.TrackBindingAndPlanCheck:
    determine the track: SocratiCode codebase_search by topic or grep -l "<keyword>" project-vault/tracks/TRK-*.md
    check "Next moves" for an artifact-creation item
      explicit item → use as the future WRK's plan_item_ref
      no item, topic matches → add an item before creating, announce in chat
      no fitting track → create a track (PV.Track) status: cue, then add an item
      retrospective artifact (documents an already-performed result, no pending planned move) → create without a plan item, the WRK notes the retrospective binding, plan_item_ref omitted
    report: "The artifact [gist] belongs to track TRK-NNNN, plan item — [N or 'new item added']. Proceeding", await confirmation
  AR2.GatheringMaterials:
    read the track's ProblemCard@Context — the core of the problem
    gather the track's materials: references to DEC, artifacts, WRKs on the topic
    if needed read the atomic files of related entities
    artifact relies on FPF patterns → load them from fpf-core
  AR3.PreparationAndWriting:
    create artifacts/YYYY-MM-DD-slug.md
    self-containedness and alienability: the artifact is read without reaching for other project entities
    references to internal codes (DEC-NNNN, TRK-NNNN, WRK-…) forbidden → brief substantive description instead
    language: Russian, English insertions only for proper names, technologies, terms without an equivalent
  AR4.RecordingTheWork:
    immediately after writing create a WRK (PV.WorkRecord)
    plan_item_ref = the item from "Next moves" (AR.1)
    retrospective artifact: plan_item_ref omitted, retrospective binding noted in the WRK body
    output_refs = the created artifact
    update the track's "Completed moves", then python <skill>/scripts/vault.py work
    artifact closes a PlanItem → remove it from "Next moves" (recorded by the WRK in "Completed moves")
      never strike through ~~...~~, never [x]
      partial → leave with a clarification

Stop:
  artifact written self-contained, bound to a track/PlanItem, recorded by a WRK

Checks:
  CC-AR.1: bound to a track and a PlanItem ("Next moves"), except a retrospective artifact — track only
  CC-AR.2: self-contained, no internal entity codes in the text
  CC-AR.3: narrative in Russian, English only for proper names/technologies/terms
  CC-AR.4: work recorded by a WRK with plan_item_ref and output_refs
  CC-AR.5: closed PlanItem removed from "Next moves", not struck through, not [x]

Antipatterns:
  internal codes in the artifact → brief substantive description instead
  artifact without a track binding, "just a result" → bind to a track/PlanItem before creating, a retrospective artifact still needs the track binding and a WRK noting the case
  a PlanItem struck through or [x] → remove it, the WRK records it

Continues:
  PV.WorkRecord (record the work), PV.Track (binding container)

Reopen:
  A.15.1 / A.15.2 / E.24.PUB revision
```
