## PLAS.CompactedProjection - Compacted runtime projection carrier (episteme-block bodies, no card frontmatter)

```episteme id="PLAS.CompactedProjection" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.4.DPF, C.2.3
  coordinates_with: A.6.3, E.4.PFR, E.21, F.18, F.19
UseThisWhen:
  a DPF/LPF ships as a compacted (minified) runtime projection
    references/*.md bodies as episteme blocks (F3 hybrid), not full E.8 bodies
Result:
  a conformant, runtime-only projection
    method + trigger + router
    no card frontmatter
    FPF grounding as an in-block slot
  slots render only where the source speaks (no placeholder fill)
  a framework-root carrier routes inline only
  the surface is self-contained
    the dispatcher carries no design-time prose
    no pointer leaves the skill
Solution:
  CarrierForm:
    no pointer, path, name convention or size comparison leaves the skill → the surface is self-contained
    an external standard whose edition the skill represents may be named as provenance (name + edition + status)
    no dependency graph shipped
    no provenance shipped
    a reader of the skill reads no other text
  OrderMoves:
    Move 1 (delete/externalize) precedes Move 2 (render episteme)
    ASB.Compaction governs the mechanics
    the projection is opt-in (Gate 0)
  RuntimeAllowList:
    keep SKILL.md (name+description YAML-safe, Depends on, bounded context, collective readiness, complete routing)
    keep each card's Trigger + method body as one episteme block
    keep the Grounding (FPF) slot (non-self-sufficient, non-root only)
      a framework-root carrier omits it, see NoCardFrontmatter
    INDEX.md/assets/LICENSE/NOTICE kept only when used
    runtime payload of the method (templates/scaffold a procedure copies or emits at runtime) stays UNCONDITIONALLY
      part of the method's delivery
      independent of "kept only when used"
    reference scripts (build_relations.py, check_kitchen_free.py, check_frontmatter.py, check_compaction.py):
      ship under scripts/
      pinned copies: the method's authoring payload an author building a carrier copies
  DeleteList:
    drop:
      E.8 sections 1–13
      :11 SoTA-Echoing
      all card frontmatter (id/title/status/keywords/dependencies)
      relations.md (the graph)
      production/derivation meta
      provenance/readiness duplication
    never drop the graph generator: it ships as a reference copy (see RuntimeAllowList)
    the dispatcher (SKILL.md) carries no design-time prose:
      no readiness/status prose beyond the single collective mode word
      no deployment boundary
      no refresh triggers
      no evolution
      no provenance meta
    no fixed size bound
      the size of a compacted form follows the content type
      conformance to the compaction notation = the episteme-compaction admission evaluation (ECPF.6), never a byte, line or ratio bound here
    kitchen-free by rule, not by accident
      kitchen pointers/ids (CC-SL.16 class) cut from every projection surface during render
    cleanliness never rests on a whole file (e.g. relations.md) having been dropped
    the gate script ships as a pinned copy and gates in-place against the projection root
  NoCardFrontmatter:
    identity = filename stem + body H1
    local links = Continues/Reopen slots (omitted on a framework-root carrier)
    FPF link = Grounding (FPF) slot inside the block (non-self-sufficient only)
    a self-sufficient carrier omits the slot (boundary statement replaces it)
    framework-root carrier:
      grounds in no external FPF
      what it depends on is the framework it is
      self-sufficient for the reference slots: Grounding (FPF)/Continues/Reopen all omitted
    routing on a root lives ONLY as inline claims in the body (conditional, read by situation)
    no generated graph is shipped
    boundary = root-only, compacted-profile-only
    non-root FPF-grounded carriers keep the Grounding slot unchanged
  ReadinessCollectiveOnly:
    declare once in SKILL.md: mode word + collective marker (e.g. source-faithful (collective))
    compacted threshold = allow-list + LEAK/DROP-free split + complete routing + Grounding slot (non-root)
      checked at authoring, not reproduced in the dispatcher
      no per-card status
  SanctionSlotTemplate:
    UseThisWhen/Result/Solution/Stop/Checks/Antipatterns/Continues/Reopen + optional Grounding (FPF)
    the free-form naming rule is not violated
    the notation is owned by episteme-compaction, not restated
    Reopen exists only for a card-local bounded choice with its reopen condition in that card
    a procedural card with no bounded choice omits the slot
      dependency/edition revision = a package-level G.11 trigger, never a per-card Reopen
    a sanctioned slot is a permission, not an obligation
    omit a slot with no source content entirely
    never placeholder-fill (source-silence filler is forbidden)
    the template is a completeness checklist for reading the source, not a completeness requirement on the output
    source silence = absent slot
    machine checks treat an absent slot as a legal state — omitted ≠ lost
    content loss is caught by the code-coverage/structural checks (PLAS.QualityAndRefresh)
  NameConsumerSurface:
    SKILL.md (routing + collective readiness) + the routed card's episteme block
    INDEX and authoring material are reference-only
    reconstruction (ECPF.7) is not a consumer obligation
  ShippedGraphOptional:
    no relations.md by default (the reference scripts ship as pinned copies, see RuntimeAllowList)
    if shipped → generator contract + empty-graph stub
  SelfContainedSurface:
    a compacted projection is read on its own
      every claim it carries is complete in the skill's own files
    no pointer, path, name convention or size comparison leads the reader to another text for the method
    no claim is phrased so that it only makes sense against a text the reader does not have
    the one outside thing a compacted skill may name: provenance its edition represents (name + edition + status)
    a statement that only makes sense against an unavailable text → render the claim that stands alone, or omit it
    authoring-time comparisons, their figures and their records stay outside the published text
Stop:
  allow-list present
  delete-list dropped
  the split LEAK/DROP-free
  readiness declared collectively
  no placeholder-filled slots
Checks:
  self-contained surface: no pointer, path, name convention or size comparison leaves the skill
  no claim needs a text the reader does not have (CC-CPR.15)
  Move 1 precedes Move 2
  opt-in recorded
  allow-list present
  no card frontmatter
  no relations.md
  E.8-section CCs (CC-PB.2/.7/.8) N/A
  routing and split CCs mandatory
  identity/links/FPF-slot correct
  readiness collective only:
    mode word + collective marker in SKILL.md
    threshold not reproduced in the dispatcher
    no per-card status
  dispatcher carries no design-time prose (deployment boundary, refresh triggers, evolution, provenance meta)
  no size bound is set
  Reopen slots exist only for card-local bounded choices
  no dependency-revision filler (package-level G.11)
  episteme split LEAK/DROP-free
  commands/paths/IDs verbatim
  no imperative flattened
  code-coverage check passed (PLAS.QualityAndRefresh): source identifiers ⊆ output, 100% or allow-list
  method/procedural cards under the sanctioned slot template
  an absent slot is legal (omitted ≠ lost)
  no placeholder filler
  a framework-root carrier carries no Grounding/Continues/Reopen
    routing inline-only, verbatim
    no generated graph
  non-root carriers keep the Grounding slot
  consumer surface named
  ECPF.7 not required
  no relations.md/graph shipped (or contract + stub if shipped)
  the reference scripts ship as pinned copies
  kitchen-free by rule, not by accident
  the gate script ships as a pinned copy (CC-CPR.14)
Antipatterns:
  compacting without owner consent → Gate 0
  keeping card frontmatter "the generator needs it" → drop it (no graph is shipped)
  generating/checking relations.md the consumer never reads → do not ship it
  FPF-grounded card with no link to governing patterns → add the Grounding (FPF) slot
  per-card status in a compacted carrier → declare readiness collectively
  cue block + frontmatter → one home only (the slot)
  source-faithful declared impossible (no E.8 sections) → the compacted threshold applies (ReadinessCollectiveOnly)
  forcing E.8 into a compacted card → sanctioned slots, E.8 CCs N/A
  imposing ECPF.7 on the consumer → name the consumer surface
  placeholder filler in a sanctioned slot → omit the slot entirely (absence = "the source was silent")
  Grounding/Continues duplicating inline routing on a framework-root carrier → omit the slots: routing inline-only, no generated graph
  a coverage failure "repaired" by re-rendering the same content → do not re-render (deterministic losses return): targeted repair with the missing content in the repair call's context
  dispatcher carrying design-time (evolution, refresh triggers, threshold explanation, provenance prose) → cut it: the dispatcher holds routing + collective readiness only (CC-CPR.13)
  a pointer out of the skill (a path or name convention to another carrier or text) → say the claim here or omit it (CC-CPR.15)
  a per-card Reopen restating dependency/edition revision → omit that slot (a package-level G.11 trigger — Reopen only for card-local bounded choices)
  compact cleanliness by accident (the delete-list removed the whole file that carried the kitchen) → cut kitchen by rule during render, run the shipped gate copy against the projection root (CC-CPR.14)
Continues:
  PLAS.SkillLayout (deployment boundary + consumer surface)
  PLAS.PatternBody (carrier-form threshold)
Reopen:
  FPF introduces another carrier-form model
  ASB.Compaction changes the FPF-link distribution
  a new projection surface is added
```
