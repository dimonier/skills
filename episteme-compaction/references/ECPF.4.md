## ECPF.4 - Evidence Chain and ADI Reasoning Rendering

> **Trigger:** When a claim must carry evidence provenance and a multi-hypothesis reasoning trace, and the output would otherwise present conclusions without showing support, alternatives, or falsifications.

```episteme id="ECPF.4" context="EpistemeCompaction"
Grounding (FPF):
  builds_on: A.10, B.3.4, B.5
  specializes: NSTD.3
UseThisWhen:
  an FPF claim must carry evidence provenance and a reasoning trace, and the output would otherwise present conclusions without showing which evidence supports them, which hypotheses were considered, and which were falsified
  first useful move: render the Evidence block with verifiedBy/validatedBy anchors, SCR references, and ED calculation; render the Reasoning block with the Abduction→Deduction→Induction cycle and at least 3 hypotheses
  not when the claim is a definition, axiom, or convention that does not require empirical evidence; use ECPF.2 for typed definitional claims
Result:
  every conclusion traceable to evidence carriers and specific reasoning steps; alternative hypotheses visible, making the reasoning auditable
  EvidenceAndReasoningRendering@Context — the act of rendering EPV-DAG evidence provenance and ADI multi-hypothesis reasoning in compact episteme output
Solution:
  EvidenceGraph (EPV-DAG):
   a typed acyclic graph separate from mereology
   nodes:
    SymbolCarrier — U.System in CarrierRole (file, dataset, log)
    TransformerRole — external transformer performing observation
    MethodDescription — method blueprint (design-time)
    Observation — dated assertion/result
    U.Episteme — knowledge holon
   edges: evidences, derivedFrom, measuredBy, interpretedBy, usedCarrier, happenedBefore
   evidence anchors:
    verifiedBy — formal: proofs, static guarantees, model-checking
    validatedBy — empirical: tests, measurements, experiments, observations
   SCR (Symbol Carrier Register) — exhaustive carrier registry; RSCR (Release SCR) — SCR adapted to bounded context
  EvidenceDecay:
   valid_until: ISO-8601-date | null — null = perpetual (axioms/physical laws only)
   ED_t(i) = k * max(0, t − valid_until_i)
   ED_t(A) = Σ_i ED_t(evidence_i)
   actions when ED exceeds budget: Refresh | Deprecate | Waive
  EvidenceRenderingTemplate:
   Evidence:
    claim: "<claim text>"
    verifiedBy: [<proof-id>, src: <scr-ref>]
    validatedBy: [<test-id>, src: <scr-ref>]
    valid_until: <ISO-8601-date | null>
    ED: <value>
    externalTransformer: <System#ObserverRole:Context>
  ADICycle:
   Abduction — what is the most plausible new explanation? (generate hypotheses)
   Deduction — if hypothesis is true, what logically follows? (derive testable predictions)
   Induction — do predictions match reality? (test against reality)
  ADIRenderingTemplate:
   Reasoning(issue: <ID>):
    Abduction:
     H₁: <hypothesis 1>
     H₂: <hypothesis 2>
     H₃: <hypothesis 3>
     … (minimum 3, recommend 5)
    Deduction:
     H₁ → <prediction 1>
     H₃ → <prediction 3>
     …
    Induction:
     test(H₁): <method> → <result> ✓/✗
     src: <scr-ref>
    Conclusion: <selected hypothesis> confirmed; R = <high/medium/low>; <falsified hypotheses> rejected
  ADIRules (normative):
   1 minimum 3 hypotheses in Abduction; recommend 5 for diagnostic or safety cases
   2 each hypothesis must have at least one testable prediction in Deduction
   3 Induction must show test method and result (✓ confirmed / ✗ falsified) for at least two hypotheses
   4 falsified hypotheses must remain visible — do not delete rejected alternatives
   5 Conclusion must name which hypothesis is selected and at what confidence
Checks:
  CC-ECPF4.1 evidence anchors present — at least one of verifiedBy or validatedBy with SCR reference
  CC-ECPF4.2 valid_until explicit — every evidence block has a valid_until date or null (with justification)
  CC-ECPF4.3 ED calculated — the Epistemic Debt value is stated
  CC-ECPF4.4 minimum 3 hypotheses — Abduction lists at least 3 hypotheses
  CC-ECPF4.5 testable predictions — each hypothesis has at least one testable prediction in Deduction
  CC-ECPF4.6 at least 2 tests in Induction — test results shown for at least two hypotheses
  CC-ECPF4.7 falsified hypotheses visible — rejected hypotheses are not deleted
  CC-ECPF4.8 conclusion explicit — selected hypothesis, confidence, and rejected hypotheses named
Antipatterns:
  bare conclusion — output has no Evidence or Reasoning block; add the Evidence block (at least [pending]) and the ADI Reasoning block
  single hypothesis — only one hypothesis listed, no alternatives explored; generate at least 3, force alternative generation
  deleted falsification / survivorship — falsified hypotheses removed to make the reasoning look clean or infallible; keep them visible with ✗ markers
  untestable predictions — vague predictions ("it will fail sometimes"); make them specific — conditions, thresholds, observable outcomes
  stale evidence — valid_until in the past, no ED flag; calculate ED, flag if > 0, trigger the Refresh/Deprecate/Waive decision
Continues:
  ECPF.5 for strict-distinction compliance of the rendered block; ECPF.6 for admission
Reopen:
  FPF A.10 evidence-graph revision; FPF B.5 ADI revision; FPF B.3.4 ED revision
```

### ECPF.4:End
