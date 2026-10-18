## ECPF.2 - Typed Slot Rendering for Episteme Claims

> **Trigger:** When a claim currently expressed as free-form prose (F0) must be rendered as a typed, named, bounded slot in a compact episteme block (```episteme id="..." context="..."``` code fence).

```episteme id="ECPF.2" context="EpistemeCompaction"
Grounding (FPF):
  builds_on: A.6.3.RT, A.6.3, E.10.D2, C.2.1, A.6.5, A.1, A.2, A.3.4, A.15
  specializes: NSTD.2
UseThisWhen:
  a claim currently expressed as free-form prose (F0) must be rendered as a typed, named, bounded slot in a compact episteme output (F4-F5), and the claim's type, scope, and boundary would otherwise remain implicit
  first useful move: render source claims as an episteme id="..." context="..." code fence block
  not when the output is at F0-F2 formality (teaching, casual, non-technical); use ECPF.1 to decide formality first
Result:
  every claim machine-parseable — typed, named, and bounded by its slot; downstream agents can parse claim types, distinguish a diagnostic claim from a trust claim from a work record, and compose claims into larger reasoning chains
  TypedSlotRendering@Context — the act of replacing a free-form prose claim with a U.-typed slot
Solution:
  RenderTemplate:
   render ALL source text as an Episteme block — the single universal template; source claims become indented values under source-derived sections; FPF-computed or attributed metadata goes into optional [bracketed] sections
   every block is a markdown code fence with language identifier episteme and two required attributes on the opening fence line: episteme id="<id>" context="<BoundedContext>"
   the old inline Episteme(id, context) header line is removed — id and context are fence attributes; this is a breaking format change, no backward compatibility with the old inline format
  StructuralRules (normative):
   1 id and context — required attributes on the opening fence line; context is a U.BoundedContext scoping the Episteme's claims
   2 section names — free-form, source-derived; dotted-notation for hierarchy (Solution.Quartet, Solution.RoleAssignment); no FPF-internal prefixes (Γ_, U.)
   3 claims — indented values under a section; no claim: prefix, indentation carries structure; deeper indent = sub-claim
   4 [confidence: h/m/l] — only when source expresses uncertainty
   5 [src: scr-ref] — only when source provides an explicit reference
   6 at least one section with at least one claim
   7 [aggregation] — optional, all-or-nothing: if present, all five Quintet invariants and all aggregation fields must be present; only when claims compose into a system/episteme/process
   8 [assurance] — optional, only when a trust/confidence assessment is load-bearing
   9 [reasoning] — optional, only when diagnostic/analytical reasoning is performed (ADI cycle)
   10 [evidence] — optional, only when source provides evidence provenance
   11 no fabricated metadata — source has no evidence → no [evidence]; no trust claim → no [assurance]; no hypothesis generation → no [reasoning]; no composition → no [aggregation]
  SplitRule (sourceClaims/fpfMetadata, normative):
   non-bracketed content = sourceClaims (section names, claim values, claim-level markers); [bracketed] sections = fpfMetadata ([aggregation], [assurance], [reasoning], [evidence])
   reconstruction: sourceClaims → prose; fpfMetadata → omitted; the split is structural and prevents the semantic drift mechanism
   sourceClaims MUST contain only propositions present in or directly recoverable from the source; interpretation, strategy analysis, method-step labelling, cross-episode generalization, and conclusions the source does not state are fpfMetadata, not sourceClaims — they go into a [bracketed] section ([reasoning], [analysis], or [assurance] as appropriate) so they are omitted on reconstruction
   litmus test: "Is this claim asserted by the source, or inferred by the renderer?" — inferred → bracket it; assertion includes negative/prohibitory assertions
  FACTORING (normative):
   when several consecutive claims share the identical leading phrase, hoist the shared phrase into its own parent line and keep only the varying tails as indented sub-claims
   factor only when the parent+tail combination reconstructs each original proposition exactly: factoring changes surface form only — claim boundaries, ClaimGraph content, and claim polarity are unchanged
   reconstruction (ECPF.7) re-expands factored hoists by re-attaching the parent to each tail
   typical locus: routing sections (NotThisPatternWhen, route through)
   canonical form (routing section example):
    NotThisPatternWhen:
     temporal wording is ordinary explanation changing no practical use
     result needed is only positive temporal-aspect claim → C.27.TA
     question is:
      measurement construction or comparability → C.16
      transition law, simulation, prediction, or control model → A.3.3
      bounded transformation → A.3.4
  ProhibitionClaims (normative):
   negation preserves the claim's identifiers
   a prohibitory claim ("X does not create Y", "fields typed by existing U.KindRef, not by new kinds") is a claim asserted-negatively, not a non-asserted claim: render its identifiers verbatim and the substance of the prohibition compactly
   compactness comes from compressing the prohibition's wording, never from dropping its subjects
  StyleSection ([style] — form descriptor, normative):
   optional fpfMetadata section capturing the source's form (genre, register, voice, devices, signature) for use during reconstruction
   fill when the reconstruction target must reproduce a recognizable source form (narrative, marketing, legal); skip for form-neutral technical output
   if [style] present, genre and register are required; voice, devices, signature are optional
   [style] is fpfMetadata: its contents do NOT emit as claim values into prose
   exception to the omit-all-brackets rule: reconstruction MUST read [style] and conform the generated prose to its genre, register, voice, and devices — the one bracketed section consumed-not-dropped
   signature may hold verbatim recurring surface (refrain, catchphrase) only when it is load-bearing form; fill only when a recognizable recurring signature is present, otherwise omit
  CommonRenderingPatterns (illustrative, not normative):
   diagnostic (crash, bug) → RootCause, Trigger, Path, Fix; [reasoning] + [evidence]
   architecture decision → Decision, Context, Rationale, Tradeoffs; [assurance] + [evidence]
   code/design review → Issue, Current, Problem, Fix; usually none
   project status → Progress, Done, InProgress, Blocked; usually none
   system composition → parts as claims; [aggregation]
   trust assessment → claim being assessed; [assurance]
   pattern body, summary, explanation → source-derived sections; none by default
   self-action → Regulator, Regulated, Boundary; usually none
   not separate templates — natural claim-structuring patterns that emerge from the single Episteme template; an agent does not choose a template, it always renders as Episteme and adds [bracketed] sections only as needed
  UTypes (quick reference, types required for rendering):
   U.Entity — anything individuable and referable under bounded context
   U.Holon — whole-with-parts; part of larger wholes
   U.System — acting physical/operational holon; bears roles, executes Work
   U.Episteme — knowledge holon (spec, proof, model, narrative output); non-agentive
   U.Role — context-bound work-facing role value (mask, not behaviour)
   U.RoleAssignment — Holder#Role:Context binding
   U.Capability — System ability/envelope to enact a Method under conditions
   U.Method — abstract order-sensitive way-of-doing (design-time)
   U.MethodDescription — description episteme of a Method (recipe/SOP)
   U.Work — dated execution (run-time, immutable)
   U.Transformation — bounded change of a holon under conditions
   U.BoundedContext — context where terms have meaning
   U.ClaimGraph — claim body of an Episteme (nodes=claims, edges=relations)
   U.ReferenceScheme — how claims are read as statements about EntityOfConcern
  Markers (normative):
   [confidence: high/medium/low] — claim certainty (race condition [confidence: high])
   [pending] — unverified information (adjust pool [pending])
   [src: <id>] — source reference ([src: scr://test/lt-789])
   → — causality/sequence (expired → race → null)
   @ — time window (@2025-07-03T10:00..10:45)
   # — RoleAssignment (DevTeam#DeployerRole:ProdCtx)
   ⊑ — subtype (U.System ⊑ U.Holon)
   Tᴰ / Tᴿ — design-time / run-time (MethodDescription ∈ Tᴰ; Work ∈ Tᴿ)
  FormattingProhibitions (normative):
   no claim: prefix — indentation carries structure
   no preambles ("I've reviewed…", "After analyzing…", "Here is my analysis…")
   no closing pleasantries ("Hope this helps!", "Let me know if…")
   no unmarked uncertainty ("probably", "likely", "maybe" → use [confidence: ...])
   no mixed design-time and run-time in one claim
   no actions assigned to U.Episteme (only U.System can act)
   no non-English claim values (exceptions: proper names, domain terms, wordplay, quoted material)
   no fpfMetadata in reconstructed prose (omit all [bracketed] content; translate FPF markers to plain language)
   no fabricated [bracketed] sections not supported by source content
  Ontology (EpistemeSlotRelation, Describe_EoC_DescEp):
   rendering is not a format conversion — it is the Describe_EoC_DescEp morphism (A.7:5.9, E.10.D2): the agent receives an EntityOfConcern (source text, system, event, or problem) and produces a U.Episteme that describes it
   core transform: Describe_EoC_DescEp(EntityOfConcern) → U.Episteme with entityOfConcernRef (ref to described entity), boundedContextRef (context scoping the claims), viewpointRef (narrative perspective), content: U.ClaimGraph (the output text — sections, claims, relations), referenceScheme (interpretation frame, how claims bind to entities)
   slots every rendered Episteme block fills:
    EntityOfConcernSlot — what is this narrative about (source topic, system, event) — mandatory
    GroundingHolonSlot — where are claims grounded (optional for narrative)
    ClaimGraphSlot — the output body (sections, indented claims, bracketed metadata) — mandatory
    ViewpointSlot — who is this narrative for (consumer type from ECPF.1) — mandatory
    ReferenceSchemeSlot — how claims are interpreted as statements about EntityOfConcern — implicit
   the fence as carrier (C.2.1:4.2.3, E.17): id → episteme identity; context → BoundedContextRef in DescriptionContext; non-bracketed content → ClaimGraph body; [bracketed] sections → FPF-computed metadata, separate from ClaimGraph
   agent self-check after rendering:
    1 EntityOfConcernSlot filled — what is being described
    2 ViewpointSlot implied — who is the consumer (from the ECPF.1 decision)
    3 ClaimGraphSlot filled — at least one section with ≥1 claim
    4 content carries typed claims with FPF markers where justified
    5 [bracketed] sections present only when source justifies them
   [style] ontology mapping: a form descriptor targeting ViewpointSlot and ReferenceSchemeSlot — tells the reconstructor how to read claims into prose, not what the claims are; genre, register, voice, and devices inform ReferenceSchemeSlot (interpretation frame for binding claims to entities); the style is part of the description's viewpoint, not part of the described entity
Checks:
  CC-ECPF2.1 episteme rendered — output is an episteme id="..." context="..." code fence block
  CC-ECPF2.2 at least one section with claims — minimum one section with at least one indented claim value
  CC-ECPF2.3 markers source-justified — [confidence] only when source has uncertainty; [src] only when source has explicit reference
  CC-ECPF2.4 no untyped prose claims — no free-form prose sentences as claim values
  CC-ECPF2.5 uncertainty marked — every intrinsically uncertain value carries [confidence: ...] or [pending]
  CC-ECPF2.6 design/run-time separated — Tᴰ and Tᴿ never mixed in one claim
  CC-ECPF2.7 no prohibited content — no preambles, pleasantries, claim: prefix, or unmarked uncertainty
  CC-ECPF2.8 output language is English — all claim values in English (exceptions: proper names, domain terms, wordplay, quoted material)
  CC-ECPF2.9 no fabricated metadata — no [bracketed] section present without source justification
  CC-ECPF2.10 [aggregation] all-or-nothing — if present, all five Quintet invariants and aggregation fields present
  CC-ECPF2.11 shared leading phrase factored — consecutive claims with an identical leading phrase rendered as hoisted parent + varying tails; parent+tail reconstructs each original proposition
  CC-ECPF2.12 prohibition identifiers preserved — identifiers appearing in negative/prohibitory claims present verbatim in sourceClaims; the prohibition's substance rendered compactly
Antipatterns:
  prose-as-claim — a claim value is a full English sentence instead of a compact typed value; extract the key proposition, drop the prose wrapping
  over-marking — [confidence: high] on every claim or [src: ...] without source reference; mark only where the source justifies it — explicit uncertainty or references
  fabricated metadata — [evidence], [reasoning], [assurance] blocks not in source; remove any [bracketed] section the source does not contain
  incomplete aggregation — [aggregation] present but invariants or fields missing; all-or-nothing: fill all fields or remove [aggregation]
  type-invention — a non-existent U.-type used; restrict to the U.-type quick reference
  unfactored repetition — consecutive claims repeat the same leading phrase, routing sections inflate; hoist the identical shared leading phrase into a parent line, keep only the varying tails as sub-claims
  over-factoring — a hoisted parent changes claim boundaries so parent+tail no longer reconstructs the original propositions (claims merged or split); factor only an identical leading phrase over consecutive claims and verify the parent+tail round-trip
  dropped prohibition subjects — identifiers occurring only in negative/prohibitory claims disappear, losing routing and prohibition semantics; keep identifiers verbatim, compress the prohibition's wording, never its subjects
  interpretation-in-sourceClaims — derived analysis (strategy, method-step labels, outcome generalization, cross-episode pattern) placed in non-bracketed sections, leaking into reconstruction as if it were source text; apply the litmus test per claim, move inferred content to a [bracketed] metadata section
Continues:
  ECPF.3 for Γ aggregation and F-G-R-CL trust rendering; ECPF.4 for evidence provenance and ADI reasoning; ECPF.5 for strict-distinction compliance; ECPF.6 for admission of the rendering; ECPF.7 for the reverse render
Reopen:
  the Episteme fence/template format changes; the U.-type vocabulary or markers change
```

### ECPF.2:End
