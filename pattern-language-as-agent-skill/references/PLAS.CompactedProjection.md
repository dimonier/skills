## PLAS.CompactedProjection - Compacted runtime projection carrier (episteme-block bodies, no card frontmatter)

```episteme id="PLAS.CompactedProjection" context="PatternLanguageAsAgentSkill"
Grounding (FPF):
  builds_on: E.4.DPF, C.2.3
  coordinates_with: A.6.3, E.4.PFR, E.21, F.18, F.19
UseThisWhen:
  a DPF/LPF must ship as a compacted (minified) runtime projection — references/*.md bodies as episteme blocks (F3 hybrid) instead of full E.8 bodies
Result:
  a conformant, runtime-only projection: method + trigger + router, no card frontmatter, FPF grounding as an in-block slot; slots render only where the source speaks (never placeholder-filled); a framework-root carrier routes inline only; the dispatcher is never larger than the canonical one and carries no design-time
Solution:
  DeclareCarrierAndSource:
    SKILL.md states "compacted runtime projection" + names the canonical source — the skill name plus the location convention (<project>/skills/<skill-name>/, or a published external standard)
    no path prose, no "it is a representation, not the source" explanation — the pointer itself is the anti-fork claim (the convention makes the name resolvable)
    the canonical source owns the graph and provenance
  OrderMoves: Move 1 (delete/externalize) precedes Move 2 (render episteme); ASB.Compaction governs the mechanics; the projection is opt-in (Gate 0)
  RuntimeAllowList:
    keep SKILL.md (name+description YAML-safe, Depends on, bounded context, source pointer, collective readiness, complete routing, single-surface note)
    keep each card's Trigger + method body as one episteme block; Grounding (FPF) slot (non-self-sufficient, non-root only — a framework-root carrier omits it, see NoCardFrontmatter)
    INDEX.md/assets/LICENSE/NOTICE kept only when used
    runtime payload of the method (templates/scaffold a procedure copies or emits at runtime) stays UNCONDITIONALLY — part of the method's delivery, independent of "kept only when used"
    reference scripts (build_relations.py, check_kitchen_free.py, check_frontmatter.py) ship under scripts/ as pinned copies — the method's authoring payload a downstream full-carrier author copies
  DeleteList:
    drop E.8 sections 1–13; :11 SoTA-Echoing; all card frontmatter (id/title/status/keywords/dependencies); relations.md (the graph — never its generator, which ships as a reference copy, see RuntimeAllowList); production/derivation meta; provenance/readiness duplication
    the dispatcher (SKILL.md) carries no design-time prose: no readiness/status prose beyond the single collective mode word, no deployment boundary, no refresh triggers, no evolution, no source/derivation meta
    size invariant: compacted SKILL.md ≤ the canonical dispatcher of the projected carrier (total bytes, same metric) — an anti-regression gate, not a quality criterion
    kitchen-free by rule, not by accident: kitchen pointers/ids (CC-SL.16 class) are cut from every projection surface during render — cleanliness never rests on a whole file (e.g. relations.md) having been dropped; the gate script ships as a pinned reference copy (in-place gate against the projection root; the canonical edition stays in the full carrier)
  NoCardFrontmatter:
    identity = filename stem + body H1; local links = Continues/Reopen slots (omitted on a framework-root carrier)
    FPF link = Grounding (FPF) slot inside the block (non-self-sufficient only); self-sufficient carrier omits the slot (boundary statement replaces it)
    framework-root carrier (grounds in no external FPF; what it depends on is the framework it is): self-sufficient for the reference slots — Grounding (FPF)/Continues/Reopen all omitted
    routing on a root lives ONLY as inline claims in the body (conditional, read by situation); the dependency graph lives in the canonical INDEX
    boundary = root-only, compacted-profile-only; non-root FPF-grounded carriers keep the Grounding slot unchanged
  ReadinessCollectiveOnly: declare once in SKILL.md as the mode word with the collective marker (e.g. source-faithful (collective)); the compacted threshold (allow-list + LEAK/DROP-free split + complete routing + Grounding slot + source citation) is checked at authoring and lives in the canon — not reproduced in the dispatcher; no per-card status
  SanctionSlotTemplate:
    UseThisWhen/Result/Solution/Stop/Checks/Antipatterns/Continues/Reopen + optional Grounding (FPF); the free-form naming rule is not violated; the notation is owned by episteme-compaction, not restated
    Reopen exists only for a card-local bounded choice with its reopen condition in that card; a procedural card with no bounded choice omits the slot — dependency/edition revision is a package-level G.11 trigger, never a per-card Reopen
    a sanctioned slot is a permission, not an obligation: omit a slot with no source content entirely; never placeholder-fill (source-silence filler is forbidden)
    the template is a completeness checklist for reading the source, not a completeness requirement on the output; source silence = absent slot
    machine checks treat an absent slot as a legal state — omitted ≠ lost; content loss is caught by the code-coverage/structural checks (PLAS.QualityAndRefresh)
  NameConsumerSurface: SKILL.md (routing + collective readiness) + the routed card's episteme block; INDEX/citation/reconstruction (ECPF.7) are reference-only
  ShippedGraphOptional: no relations.md by default (the reference scripts ship as pinned copies, see RuntimeAllowList); if shipped → generator contract + empty-graph stub
Stop:
  allow-list present, delete-list dropped, the split LEAK/DROP-free, readiness declared collectively; no placeholder-filled slots
Checks:
  declares itself a compacted projection + names its canonical source (skill name + location convention; no path prose, no "not the source" explanation)
  Move 1 precedes Move 2; opt-in recorded
  allow-list present; no card frontmatter, no relations.md
  E.8-section CCs (CC-PB.2/.7/.8) N/A; routing and split CCs mandatory
  no card frontmatter; identity/links/FPF-slot correct
  readiness collective only — mode word + collective marker in SKILL.md, threshold not reproduced in the dispatcher; no per-card status
  dispatcher never larger than the canonical one; no design-time prose (deployment boundary, refresh triggers, evolution, source/derivation meta)
  Reopen slots exist only for card-local bounded choices; no dependency-revision filler (package-level G.11)
  episteme split LEAK/DROP-free; commands/paths/IDs verbatim; no imperative flattened; code-coverage check passed (PLAS.QualityAndRefresh): source identifiers ⊆ output, 100% or allow-list
  method/procedural cards under the sanctioned slot template; an absent slot is legal (omitted ≠ lost); no placeholder filler
  a framework-root carrier carries no Grounding/Continues/Reopen (routing inline-only, verbatim; graph in the canonical INDEX); non-root carriers keep the Grounding slot
  consumer surface named; ECPF.7 not required
  no relations.md/graph shipped (or contract + stub if shipped); the reference scripts ship as pinned copies
  kitchen-free by rule, not by accident; the gate script ships as a pinned copy (CC-CPR.14)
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
  dispatcher grows past the canonical size carrying design-time (evolution, refresh triggers, threshold explanation, provenance prose) → bound it: compacted SKILL.md ≤ canonical dispatcher, design-time lives in the canon
  a per-card Reopen restating dependency/edition revision → omit the slot; that is a package-level G.11 trigger — Reopen is only for card-local bounded choices
  compact cleanliness by accident (the delete-list removed the whole file that carried the kitchen) → cut kitchen by rule during render; run the shipped gate copy against the projection root (CC-CPR.14)
Continues:
  PLAS.SkillLayout (deployment boundary + consumer surface), PLAS.PatternBody (carrier-form threshold)
Reopen:
  FPF introduces another carrier-form model, ASB.Compaction changes the FPF-link distribution, or a new projection surface is added
```
