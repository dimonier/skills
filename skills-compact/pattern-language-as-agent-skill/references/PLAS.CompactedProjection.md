## PLAS.CompactedProjection - Compacted runtime projection carrier (episteme-block bodies, no card frontmatter)

```episteme id="PLAS.CompactedProjection" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.4.DPF, C.2.3
  coordinates_with: A.6.3, E.4.PFR, E.21, F.18, F.19
UseThisWhen:
  a DPF/LPF must ship as a compacted (minified) runtime projection — references/*.md bodies as episteme blocks (F3 hybrid) instead of full E.8 bodies
Result:
  a conformant, runtime-only projection: method + trigger + router, no card frontmatter, FPF grounding as an in-block slot; slots render only where the source speaks (never placeholder-filled); a framework-root carrier routes inline only
Solution:
  DeclareCarrierAndSource:
    SKILL.md states "compacted runtime projection" (a representation, not the source) + names the canonical source (a repo carrier at <project>/skills/<skill-name>/ or a published external standard)
    the canonical source owns the graph and provenance
  OrderMoves: Move 1 (delete/externalize) precedes Move 2 (render episteme); ASB.Compaction governs the mechanics; the projection is opt-in (Gate 0)
  RuntimeAllowList:
    keep SKILL.md (name+description YAML-safe, Depends on, bounded context, source pointer, collective readiness, complete routing, single-surface note)
    keep each card's Trigger + method body as one episteme block; Grounding (FPF) slot (non-self-sufficient, non-root only — a framework-root carrier omits it, see NoCardFrontmatter)
    INDEX.md/assets/LICENSE/NOTICE kept only when used
  DeleteList:
    drop E.8 sections 1–13; :11 SoTA-Echoing; all card frontmatter (id/title/status/keywords/dependencies); relations.md + generator; production/derivation meta; provenance/readiness duplication
  NoCardFrontmatter:
    identity = filename stem + body H1; local links = Continues/Reopen slots (omitted on a framework-root carrier)
    FPF link = Grounding (FPF) slot inside the block (non-self-sufficient only); self-sufficient carrier omits the slot (boundary statement replaces it)
    framework-root carrier (grounds in no external FPF; what it depends on is the framework it is): self-sufficient for the reference slots — Grounding (FPF)/Continues/Reopen all omitted
    routing on a root lives ONLY as inline claims in the body (conditional, read by situation); the dependency graph lives in the canonical INDEX
    boundary = root-only, compacted-profile-only; non-root FPF-grounded carriers keep the Grounding slot unchanged
  ReadinessCollectiveOnly: declare once in SKILL.md against the compacted source-faithful threshold (allow-list + LEAK/DROP-free split + complete routing + Grounding slot + source citation); no per-card status
  SanctionSlotTemplate:
    UseThisWhen/Result/Solution/Stop/Checks/Antipatterns/Continues/Reopen + optional Grounding (FPF); the free-form naming rule is not violated; the notation is owned by episteme-compaction, not restated
    a sanctioned slot is a permission, not an obligation: omit a slot with no source content entirely; never placeholder-fill (source-silence filler is forbidden)
    the template is a completeness checklist for reading the source, not a completeness requirement on the output; source silence = absent slot
    machine checks treat an absent slot as a legal state — omitted ≠ lost; content loss is caught by the code-coverage/structural checks (PLAS.QualityAndRefresh)
  NameConsumerSurface: SKILL.md (routing + collective readiness) + the routed card's episteme block; INDEX/citation/reconstruction (ECPF.7) are reference-only
  ShippedGraphOptional: no relations.md by default; if shipped → generator contract + empty-graph stub
Stop:
  allow-list present, delete-list dropped, the split LEAK/DROP-free, readiness declared collectively; no placeholder-filled slots
Checks:
  declares itself a compacted projection + names its canonical source
  Move 1 precedes Move 2; opt-in recorded
  allow-list present; no card frontmatter, no relations.md
  E.8-section CCs (CC-PB.2/.7/.8) N/A; routing and split CCs mandatory
  no card frontmatter; identity/links/FPF-slot correct
  readiness collective only; no per-card status
  episteme split LEAK/DROP-free; commands/paths/IDs verbatim; no imperative flattened; code-coverage check passed (PLAS.QualityAndRefresh): source identifiers ⊆ output, 100% or allow-list
  method/procedural cards under the sanctioned slot template; an absent slot is legal (omitted ≠ lost); no placeholder filler
  a framework-root carrier carries no Grounding/Continues/Reopen (routing inline-only, verbatim; graph in the canonical INDEX); non-root carriers keep the Grounding slot
  consumer surface named; ECPF.7 not required
  no relations.md/generator shipped (or contract + stub if shipped)
Antipatterns:
  compacting without owner consent → Gate 0
  keeping card frontmatter "the generator needs it" → drop; the graph lives in the canonical source
  generating/checking relations.md the consumer never reads → do not ship it
  FPF-grounded card with no link to governing patterns → add the Grounding (FPF) slot
  per-card status in a compacted carrier → declare readiness collectively
  cue block + frontmatter → one home only (the slot)
  source-faithful declared impossible (no E.8 sections) → read the compacted threshold
  forcing E.8 into a compacted card → sanctioned slots, E.8 CCs N/A
  imposing ECPF.7 on the consumer → name the consumer surface
  placeholder filler in a sanctioned slot → omit the slot entirely; absence = "the source was silent"
  Grounding/Continues duplicating inline routing on a framework-root carrier → omit the slots; routing inline-only, graph in the canonical INDEX
  a coverage failure "repaired" by re-rendering the same content → do not re-render; deterministic losses return — targeted repair, with the missing content in the repair call's context
Continues:
  PLAS.SkillLayout (deployment boundary + consumer surface), PLAS.PatternBody (carrier-form threshold)
Reopen:
  FPF introduces another carrier-form model, or ASB.Compaction changes the FPF-link distribution
```
