## ECPF.3 - Aggregation and Trust Metric Rendering

> **Trigger:** When rendering a composite system description or a trust/confidence claim that must carry explicit aggregation operators, invariants, and quantified trust metrics instead of unqualified adjectives.

```episteme id="ECPF.3" context="EpistemeCompaction"
Grounding (FPF):
  builds_on: B.1, B.3, C.2.3
  specializes: NSTD.3
UseThisWhen:
  rendering a composite system description or a trust/confidence claim in episteme notation, and the output must carry explicit aggregation operators, invariants, and quantified trust metrics rather than unqualified adjectives
  first useful move: select the Γ flavor for aggregation or the Assurance template for trust claims, apply the aggregation formulas, render the result with explicit invariants and metric values
  not when the claim is about a single, non-composite entity or when trust is not load-bearing; use ECPF.2 for simple typed claims
Result:
  every aggregation auditable — which parts, which invariants, which cutset; every trust claim quantified — F, G, R, CL values with explicit formulas
  AggregationAndTrustRendering@Context — the act of rendering Γ aggregation results and F-G-R-CL trust tuples in compact episteme output
Solution:
  GammaOperatorFamily:
   Γ : (D : DependencyGraph, T : U.TransformerRole) → U.Holon
   Γ_sys — physical/cyber-physical systems; aggregates system properties (capacity, reliability); no relaxed invariants
   Γ_epist — knowledge, meta-analysis; aggregates epistemic holons (proofs, theories); none (+ PW-1, PW-2)
   Γ_ctx — order-sensitive processes; context-dependent composition; COMM, LOC waived
   Γ_time — time series, digital twins; Work histories, temporal parts; COMM → partial, LOC waived
   Γ_work — resources; resource costs and Work yields
   Γ_method — methods; order-sensitive Method composition
  QuintetInvariants (mandatory for all Γ):
   IDEM idempotence — one part = itself: Γ({h}) = h
   COMM local commutativity — order of independent parts irrelevant: Γ({a,b}) = Γ({b,a})
   LOC locality — where fold executes irrelevant: worker-agnostic
   WLNK weakest-link bound — whole not stronger than weakest part: R_eff = min(R_i)
   MONO monotonicity — improving part does not harm whole: ↑R_i → ↑R_eff
  GammaRenderingTemplate:
   Γ_<flavor>(<Name>):
    parts: [<holon₁>, <holon₂>, …]
    graph: <acyclic; dependency description>
    aggregation:
     F_eff = min(F_i)
     R_raw = min(R_i) along <cutset>
     R_eff = max(0, R_raw − Φ(CL_min))
     G_eff = SpanUnion({G_i}) constrained by support
    invariants:
     IDEM: ✓/✗
     COMM: ✓/✗ (reason if ✗)
     LOC: ✓/✗
     WLNK: enforced/cutset
     MONO: holds/conditional
    SCR: [<carrier-ids>]
    emergence: <none | MHT: <description>>
  FG-R-CLTrustCalculus:
   F Formality — ordinal F0-F9, polarity up: how strictly expressed; F0 unstructured prose, F1 bounded notes with stable terms, F2 structured outline with full template, F3 controlled narrative with unambiguous reading, F4 first-order constraints with predicates and invariants, F5 executable math/algorithms, F6 hybrid formalism (discrete + continuous), F7 higher-order verified (HOL, machine-checked), F8 dependent/constructive proofs (Curry-Howard), F9 univalent/higher foundations
   G ClaimScope — coverage/span, up (when supported): how broadly applicable
   R Reliability — ratio [0,1], up: how likely true
   CL Congruence Level — ordinal CL0-CL3, up: how well parts fit together
  AggregationFormulas (mandatory):
   F_eff = min_i F_i — weakest-link on F
   G_eff = SpanUnion({G_i}) constrained by support — union with cutoff
   R_raw = min_i R_i — weakest-link on R
   R_eff = max(0, R_raw − Φ(CL_min)) — congruence penalty
   Φ(CL) — monotonically decreasing penalty function (lower CL → larger penalty)
  CLScale:
   CL0 weak guess — no structural alignment evidence
   CL1 plausible mapping — some alignment, not validated
   CL2 validated mapping — alignment validated by evidence
   CL3 verified equivalence — formal equivalence established
  AssuranceRenderingTemplate:
   Assurance(<Holon>, Claim: <C> | Context: <K>, Scope: <S>):
    F_eff = min(F₁, F₂, …) = <value>
    G_eff = SpanUnion({G_i}) = <coverage>
    R_raw = min(R_i) = <value>
    R_eff = max(0, R_raw − Φ(CL_min)) = <value>
    CL_min = <CLk> (<edge description>)
    Cutset: <bottleneck path>
    SCR: [<carrier-ids>]
    ED: <value> (valid_until: <date>)
Checks:
  CC-ECPF3.1 Γ flavor selected — the appropriate flavor selected based on domain
  CC-ECPF3.2 parts list explicit — all aggregated parts listed
  CC-ECPF3.3 aggregation formulas applied — F_eff, R_raw, R_eff, G_eff computed using the mandatory formulas
  CC-ECPF3.4 Quintet invariants checked — each marked ✓ or ✗ with reason if ✗
  CC-ECPF3.5 cutset named — the bottleneck path explicitly identified, not just "min"
  CC-ECPF3.6 CL_min justified — the CL level stated with edge description
  CC-ECPF3.7 Φ(CL) penalty applied — R_eff accounts for the CL penalty
  CC-ECPF3.8 SCR references present — carrier references listed
Antipatterns:
  implicit aggregation — "the system is reliable" without parts, cutset, or invariants; render the full Γ block with parts and invariants
  unqualified confidence — "probably", "likely", "confident" without R, F, G, CL values; render the Assurance block with the F-G-R-CL tuple
  missing CL penalty — R_eff = R_raw without Φ(CL_min) subtraction; apply the penalty, state CL_min and the edge
  generic cutset / min-only aggregation — "min(R_i)" without naming the bottleneck path; the cutset field names the specific bottleneck, not just the numeric result
  CL inflation / zero-penalty CL — CL2 or CL3 claimed, or all interfaces treated as CL3, without validation evidence; default to CL1 unless validation evidence is cited, state CL_min with explicit edge description
Continues:
  ECPF.4 for evidence provenance and ADI reasoning behind the trust values; ECPF.6 for admission of the rendered block
Reopen:
  FPF B.1 Γ/Quintet revision; FPF B.3 trust calculus revision
```

### ECPF.3:End
