## ECPF.6 - Episteme Compaction Quality Evaluation and Admission

> **Trigger:** When a compact-episteme rendering must be evaluated for quality before admission, against structural dimensions (not fluency), and proceeding without evaluation would admit hidden defects.

```episteme id="ECPF.6" context="EpistemeCompaction"
Grounding (FPF):
  coordinates_with: E.21, E.22, E.23
  specializes: NSTD.6
UseThisWhen:
  a generated episteme compaction must be evaluated for quality before admission — against structural correctness, not fluency — and proceeding without evaluation would admit output with hidden type errors, missing evidence, or category violations
  first useful move: evaluate the rendering against the six dimensions, produce EpistemeCompactionQualityResultRow@Context with values and repair actions, and assign the quality verdict
  not when evaluating general prose quality (fluency, style, readability); use the upstream Narrativization DPF (NSTD.6) for general narrative quality evaluation
Result:
  every episteme compaction has a quality verdict based on explicit, checkable dimensions; defects are named and assigned repair actions before admission
  EpistemeCompactionQualityResultRow@Context — a DPF-local evaluation record for one episteme compaction version evaluated for one declared use
Solution:
  SixDimensions (threshold for admission):
   Compactness — token ratio vs equivalent F0 prose — below 50% of F0 token count (i.e. ≥ 50% savings)
   SlotCompleteness — all required template slots filled — 100% required slots filled; optional slots marked [pending] if not available
   TypeCorrectness — every slot value has valid U.-type or marker — 100% typed/marked; no untyped prose in slots
   EvidenceTraceability — every claim has evidence anchor or [pending] — 100% of claims have verifiedBy, validatedBy, or [pending]
   StrictDistinctionCompliance — no A.7 category errors — 0 violations of the mandatory A.7 distinctions
   HybridModeAppropriateness — in hybrid mode, episteme blocks self-contained, no contradiction with plain text — blocks parseable independently; plain text does not broaden or contradict
  QualityVerdict:
   admitted — all six dimensions at or above threshold
   requires-repair — one or more dimensions below threshold; specific repair actions named
   rejected — critical failure: type errors make output unparseable; evidence anchors absent on safety claims; category errors on load-bearing distinctions
  CompactnessCalculation:
   Compactness = episteme_token_count / F0_equivalent_token_count
   threshold for admission: Compactness ≤ 0.50 (i.e. ≥ 50% savings)
  EvaluationResultRecord (rendered as an episteme id="EpistemeCompactionQualityResultRow" context="<declared-use>" block):
   Evaluation:
    evaluatedRenderingRef: <rendering version id>
    declaredUse: <consumer type and task type>
    evaluatedDimensionRows:
     Compactness: <value> (F0-equiv: <tokens>, FPF: <tokens>)
     SlotCompleteness: <value> (<missing slots>)
     TypeCorrectness: <value> (<untyped slots>)
     EvidenceTraceability: <value> (<unanchored claims>)
     StrictDistinctionCompliance: <value> (<violations>)
     HybridModeAppropriateness: <value> (<issues>)
    evidenceBasis: [<check method or tool reference>]
    overallVerdict: admitted | requires-repair | rejected
    loweringReasons: [<per-dimension reasons for below-threshold values>]
    repairActions: [<per-dimension repair actions>]
    reopenCondition: <what triggers re-evaluation>
  ImprovementLoop:
   for repeated improvement, package evaluation rows as EpistemeCompactionQualityEvaluationResult@Context and prepare EpistemeCompactionImprovementLoopInput@Context for E.22/E.23
   do not count a style pass, prompt retry, or cosmetic edit as improvement until the changed rendering version is re-evaluated through ECPF.6
Checks:
  CC-ECPF6.1 rendering version identified — the evaluated rendering has a version identifier or timestamp
  CC-ECPF6.2 declared use stated — the consumer type and task type are named
  CC-ECPF6.3 all six dimensions evaluated — every applicable dimension has a value (N/A only for inapplicable, e.g. HybridModeAppropriateness when output is F4-F5 only)
  CC-ECPF6.4 evidence basis present — the evaluation method or check tool is named
  CC-ECPF6.5 verdict assigned — admitted, requires-repair, or rejected is stated
  CC-ECPF6.6 repair actions specific — each below-threshold dimension has a specific repair action
  CC-ECPF6.7 reopen condition stated — what triggers re-evaluation is named
Antipatterns:
  fluency eval — evaluating "does it read well?" instead of the six dimensions; fluency is not a dimension
  self-eval without checklist — the agent evaluates its own output without mechanical checking; run the CC-ECPF2 through CC-ECPF5 checklists before assigning the verdict
  dimension-shopping — picking the dimensions that pass and ignoring the ones that fail; every dimension must be evaluated, N/A is permitted only for inapplicable dimensions
  threshold creep — lowering the admission threshold to admit borderline output; record the threshold and evidence basis, do not adjust post-hoc
  repair without re-eval — repair applied but the rendering not re-evaluated; after any repair, re-run all six dimensions
  missing reopen condition — no condition stated for when to re-evaluate; always state one — rendering change, use change, evidence decay, or schedule
Continues:
  E.22/E.23 (fpf-core) for repeated quality cycles via the improvement loop
Reopen:
  a rendering defect class found that no dimension covers; FPF E.22/E.23 revision
```

### ECPF.6:End
