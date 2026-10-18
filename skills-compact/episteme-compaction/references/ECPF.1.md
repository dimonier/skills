## ECPF.1 - Formality-Level Selection for Episteme Compaction

> **Trigger:** When an agent or FPF author must decide the formality level of an output (F0 plain prose vs F4-F5 compact episteme notation vs F3 hybrid) before rendering, and the wrong choice would waste tokens or hide information.

```episteme id="ECPF.1" context="EpistemeCompaction"
Grounding (FPF):
  builds_on: C.2.3, A.6.3
  coordinates_with: A.6.3.CR, A.6.3.CSC
  specializes: NSTD.1
UseThisWhen:
  an agent or FPF author must decide at what formality level to render claims — verbose F0 prose, compact F4-F5 episteme notation, or a hybrid mix — before rendering, and the wrong choice would either waste tokens or hide information needed by downstream consumers
  first useful move: assess consumer, task type, and auditability requirement against the formality selection table; write FormalityLevelDecision@Context
  not when the task is already at a fixed formality level by project convention; use ECPF.2 directly when F4-F5 is mandated by context
Result:
  a fast decision rule that prevents the two most common rendering-level failures
  FormalityLevelDecision@Context — a DPF-local record selecting the appropriate FPF formality level for one rendering task
Solution:
  ConsumerFormalityTable:
   AI agent, diagnostics/architecture/review/trust assessment, audit trail needed → F4-F5: agent needs typed slots, evidence, and reasoning trace
   AI agent, status report/work log, audit trail sometimes → F3-F4: structured but can use lighter templates
   FPF-literate human, architecture decision/safety case, audit trail needed → F4-F5: same audit requirements as agent consumer
   FPF-literate human, status update/casual review, no audit trail → F3 hybrid: episteme blocks for facts, plain text for context
   non-technical human, any task, no audit trail → F0 plain: episteme notation is incomprehensible without vocabulary
   mixed consumers, any task, audit trail needed → F4-F5 + plain summary: full episteme block for agents, one-sentence plain summary for humans
  DecisionRules (normative):
   1 default to F0 — plain language is the safe default; upgrade only when the consumer formality table demands it
   2 consumer chain rule — if any downstream consumer in a multi-hop chain needs F4-F5, render at F4-F5; a downstream agent cannot recover missing types from F0 prose
   3 unknown consumer rule — if the consumer is unknown (e.g. published output), render at F3 hybrid: typed blocks for claims, plain text for context
   4 teaching override — educational material stays at F0-F2 regardless of consumer; multi-wordiness is a pedagogical feature
  HybridModeRules (F3):
   episteme blocks carry typed claims, evidence, reasoning
   plain text carries context, explanation, recommendation
   episteme blocks must be self-contained: a reader should not need the surrounding plain text to parse the episteme block
   plain text must not make claims that contradict or broaden the episteme block
  FallbackTable:
   consumer is non-technical human → switch to F0; do not use episteme notation
   educational or training material → stay at F0-F2; multi-wordiness is a feature
   casual dialogue or chat → stay at F0; episteme notation is inappropriate
   creative or brainstorming task → stay at F0; FPF is for facts and decisions, not narrative
   consumer rejects episteme notation → switch to F0 or F3 hybrid; respect consumer preference
  RenderingMode (normative, chosen before rendering alongside the formality level):
   two orthogonal rendering modes; both are instances of the forward render A.6.3.RT (prose → typed slots); they differ only in the fidelity discipline applied to the rendered sourceClaims
   retelling-fidelity — goal is a rendering recoverable back into source-like text (retelling, faithful summary, narrative):
    preserve source sequence and granularity
    no cross-episode generalization or added conclusions in sourceClaims
    [bracketed] analysis optional
    governing fidelity: A.6.3.RT + strict A.6.3.CR conservatism (no claim widening, no added linkage)
   structural-analysis — goal is to expose structure, pattern, or trust (diagnostics, ADR, composition, review):
    abstraction, pattern-compression, and derived conclusions expected — but still in the correct layer (analysis → [bracketed])
    governing fidelity: A.6.3.RT + permitted A.6.3.CSC controlled loss (bracketed analysis dropped on reconstruction)
   rule: if the task asks the output to reconstruct to something like the source, select retelling-fidelity; under this mode, pattern-compression that erases source instances and Outcome/strategy generalization are prohibited in sourceClaims
Checks:
  CC-ECPF1.1 consumer identified — the intended consumer type (AI agent, FPF-literate human, non-technical human, mixed) is named
  CC-ECPF1.2 task type identified — the task type (diagnostics, architecture, review, status, trust assessment, explanation, teaching, casual) is named
  CC-ECPF1.3 audit requirement explicit — whether an audit trail is needed is stated
  CC-ECPF1.4 formality level justified — the selected formality level matches the decision table or a justified override is recorded
  CC-ECPF1.5 fallback condition checked — the output is checked against the fallback table before emission
  CC-ECPF1.6 hybrid mode self-contained — in hybrid mode, episteme blocks are self-contained and plain text does not contradict them
Antipatterns:
  FPF-for-everything — F4-F5 used in casual dialogue, alienating human users; run the fallback table check before emission
  Default-F0 — verbose prose used for agent-to-agent diagnostics, hiding claim structure; check consumer type: if consumer is an AI agent and audit trail matters, upgrade to F4-F5
  over-upgrading — an agent familiar with episteme notation applies F4-F5 to every output; the consumer type gates the upgrade
  under-upgrading — defaulting to verbose F0 for agent-to-agent communication, forcing the downstream agent to reconstruct claim types from prose; the consumer chain rule is the repair
  Mid-block switch — episteme block starts at F4-F5 but degrades to F0 mid-block; keep the entire block at the declared formality, or use hybrid mode with explicit blocks if the switch is intentional
  Invisible hybrid — episteme claims and plain text mixed without block boundaries, making parsing ambiguous; use explicit block delimiters or clear separation
  Override without record — formality level overridden without justification; record the override reason in the output or in a pre-output decision note
Continues:
  ECPF.2 for the typed-slot render once formality is selected
Reopen:
  a new consumer/task taxonomy changes the formality table; the episteme notation schema changes
```

### ECPF.1:End
