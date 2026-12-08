## ECPF.TG - Transformation Governance

> **Trigger:** When compact episteme blocks and prose are transformed back and forth across multiple passes, and round-trip idempotence (sourceClaims/fpfMetadata stability) must hold structurally.

```episteme id="ECPF.TG" context="EpistemeCompaction"
Grounding (FPF):
  builds_on: A.6.3
  coordinates_with: A.6.3.CR, A.6.3.CSC
UseThisWhen:
  episteme blocks and prose are transformed back and forth across multiple passes — by the same or different agents, separated in time — and round-trip idempotence (sourceClaims/fpfMetadata stability) must hold structurally, not by relying on any single agent remembering the text's provenance
  first useful move: enforce the block-structure boundary (TG-1) and delegate the two directions to ECPF.2 (forward) and ECPF.7 (reverse), so the round-trip is idempotent without agent-side provenance knowledge
  not when there is no round-trip — a single forward render (ECPF.2) or a single reconstruction (ECPF.7) needs only its own pattern; this pattern governs their composition across passes
Result:
  Episteme₁.sourceClaims ≈ Episteme₂.sourceClaims and Episteme₁.fpfMetadata ≈ Episteme₂.fpfMetadata hold across any number of passes, with no agent tracking provenance
  RoundTripGovernance@Context — the boundary rule keeping the episteme↔prose round-trip idempotent across multiple passes by different agents
Solution:
  TG-1 BlockStructureBoundary:
   an Episteme block is delimited by an episteme id="..." context="..." code fence; id and context are required attributes on the opening fence line
   the body contains non-bracketed source claims and optional [bracketed] fpfMetadata sections ([aggregation], [assurance], [reasoning], [evidence])
   all [bracketed] sections are structurally separated from source claims and omitted in reconstruction (ECPF.2)
  TG-2 RoundTripDiscipline (delegation — the directions are governed by their own patterns, not re-specified here):
   forward (prose → notation) — ECPF.2; transformation type A.6.3.RT; fidelity A.6.3.CR (conservative) or A.6.3.CSC (controlled loss, structural-analysis mode only)
   reverse (notation → prose) — ECPF.7; transformation type A.6.3.RT; fidelity A.6.3.CR only, plus A.6.3.NAR for form restoration
  DriftMechanism (what the boundary prevents):
   an episteme code fence is produced from source text, containing both source claims (non-bracketed content) and FPF-computed metadata ([aggregation], [assurance], [reasoning], [evidence])
   the episteme block is reconstructed into prose; the reconstruction mistakenly includes the computed metadata as content — F_eff values, R_eff values, Quintet invariants, emergence descriptions
   a second agent receives this prose and compacts it again, treating the leaked metadata as new source claims — reinterpreting them, recalculating metrics from them, adding new Assurance blocks
   the cycle compounds: each pass adds interpretive detail that displaces the original meaning
   this is not a bug in individual agents; it is a missing boundary constraint — the episteme↔prose transformation lacked a rule about what crosses the boundary
  IdempotenceConsequence:
   when TG-1 holds, ECPF.2 and ECPF.7 are each applied, and compaction is deterministic over sourceClaims, the round-trip is idempotent: sourceClaims and fpfMetadata are stable across passes
   no agent-side knowledge of text provenance is required — the boundary rules make the property hold structurally
Checks:
  CC-ECPFTG.1 boundary declared — every Episteme block is an episteme id="..." context="..." fence with id and context required
  CC-ECPFTG.2 sourceClaims/fpfMetadata split structural — non-bracketed = sourceClaims; [bracketed] = fpfMetadata, omitted on reconstruction
  CC-ECPFTG.3 directions delegated — forward render cites ECPF.2; reverse render cites ECPF.7; neither is re-specified here
  CC-ECPFTG.4 idempotence claimed — round-trip idempotent over sourceClaims and fpfMetadata, structurally, not by provenance memory
  CC-ECPFTG.5 no leaked metadata in prose — reconstructed prose contains no F_eff/R_eff/Quintet/emergence/Assurance content
Antipatterns:
  agent-blame — drift treated as one agent's error, not a missing boundary; enforce TG-1 structurally
  boundary unspecified — no rule states what crosses the episteme↔prose boundary; declare the sourceClaims/fpfMetadata split as the boundary
  direction re-specified — TG rules re-implement the forward/reverse render instead of delegating; delegate to ECPF.2/ECPF.7, keep only the composition boundary
  provenance memory — idempotence relies on an agent remembering the text's history; make idempotence hold structurally from the boundary rules
  over-governing — extra governance rules re-specifying the directions; TG-2 — this pattern owns the boundary and the composition, nothing more
Reopen:
  the provenance/content distinction in FPF changes; FPF A.6.3 revision; the Episteme fence format changes
```

### ECPF.TG:End
