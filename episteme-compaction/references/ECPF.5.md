## ECPF.5 - Strict-Distinction Compliance in Generated Compact Episteme

> **Trigger:** When generated compact-episteme output may contain category errors (Role=Function, MethodDescription=Method=Work, Episteme acting, Role in partOf) and must be verified against the mandatory A.7 distinctions.

```episteme id="ECPF.5" context="EpistemeCompaction"
Grounding (FPF):
  builds_on: A.7, A.12, A.14
  specializes: NSTD.4
UseThisWhen:
  generated episteme notation may contain category errors — Role confused with Function, MethodDescription confused with Method confused with Work, U.Episteme assigned an action, or Role appearing in a partOf chain — and these errors would make the output structurally invalid for downstream FPF-literate consumers
  first useful move: run the mandatory A.7 distinctions against every claim in the output; for each violation, apply the canonical reformulation
  not when the output is at F0-F2 and not claiming FPF type discipline; use ECPF.1 to verify formality level first
Result:
  every claim in the output respects FPF type discipline, preventing silent propagation of category errors through multi-agent reasoning chains
  StrictDistinctionCompliance@Context — verifying generated episteme notation against the mandatory A.7 distinctions and applying canonical reformulations where violations are found
Solution:
  MandatoryDistinctions (A.7):
   1 Role ≠ Function — Role is a mask; Function = Method/Work under a Role; Role does not execute
   2 MethodDescription ≠ Method ≠ Work — description ≠ capability ≠ execution; separate slots: Tᴰ for description, Tᴿ for Work
   3 Holon ≠ System ≠ Episteme — only U.System can act; U.Episteme is passive; U.Holon is the compositional root
   4 Episteme ≠ Carrier — knowledge ≠ its material carrier (file); Episteme is content, carrier is an accessible file/record
   5 Collective ≠ Set — acting group = collective system, not a MemberOf-set; collective has behavior, set is mathematical
  CanonicalReformulations (wrong natural-language pattern → correct FPF-compliant):
   "The process executed the rule" → System#TransformerRole:Ctx executed Method; Work anchored to SCR
   "The specification decided to tighten limits" → DesignService#TransformerRole:Ctx updated carriers of specification (SCR ids)
   "Holon bearing TransformerRole" → System bearing TransformerRole
   "The document updated itself" → System#TransformerRole:Ctx executed Work on carrier of document
   "The team is a set of members" → Team = collective System; members are ComponentOf team, not MemberOf set
   "Roles are parts of the system" → roles are masks assigned to systems; system parts are holons; roles never appear in partOf chains
  VerificationRules (normative):
   1 no action verbs for U.Episteme — scan for Episteme-type entities (specification, document, model, proof, requirement) followed by action verbs (decided, executed, performed, changed, updated); replace with System → Work on carrier
   2 no Role in partOf chains — scan for Role-typed entities in composition/aggregation slots; roles belong in RoleAssignment slots only
   3 no Method without System — scan for Method/Work claims without a performing System#Role:Context; add the performer
   4 no MethodDescription as Work — scan for MethodDescription in run-time (Tᴿ) slots; MethodDescription is design-time (Tᴰ) only
   5 no MemberOf for acting groups — scan for MemberOf used to describe team/collective composition; use ComponentOf for collective systems
  ExternalTransformerRule (A.12):
   holder(Agent) ≠ Target — Agent and Target are different holons; no "self-magic"
   ReflexiveSplit (for self-action):
    System = {Regulator, Regulated}
    Regulator#TransformerRole:InternalCtx → Target: Regulated
    HolonDelimitation: <relation between Regulator and Regulated inside containing holon>
    HolonBoundaryCrossing: <relation crossing the delimitation (signal, control, flow)>
   rendering template additionally carries: Method: <U.Method>; MethodDescription: <U.MethodDescription> [src: scr://…]; Work: <U.Work> @ <time>, resources: <Γ_work>; Evidence: externalObserver: <System#ObserverRole:Ctx>, verifiedBy: [<proof-ids>]
  MereologicalRelations (for composition slots):
   ComponentOf — structural part (mechanical) — U.System
   ConstituentOf — logical/content part — U.Episteme
   PortionOf — quantitative portion (preserves extensive properties) — matter/resources
   PhaseOf — temporal part/state — continuous identity over time
   MemberOf — set membership (no behavior) — mathematical sets
   RoleBearerOf — System bears Role — U.System ↔ U.Role
   critical rule: roles never appear in partOf chains; holarchies are built from substantive holons only
Checks:
  CC-ECPF5.1 Episteme-action scan clean — no U.Episteme-type entity followed by an action verb
  CC-ECPF5.2 Role-in-composition scan clean — no Role in a parts list, aggregation, or composition slot
  CC-ECPF5.3 Method performer present — every Method/Work claim names a System#Role:Context performer
  CC-ECPF5.4 MethodDescription/Method/Work separated — no MethodDescription in run-time slots; no Work in design-time slots
  CC-ECPF5.5 Collective/Set distinction correct — acting groups use ComponentOf; MemberOf reserved for mathematical sets
  CC-ECPF5.6 violations repaired — every detected violation has a canonical reformulation applied
Antipatterns:
  "sounds FPF" acceptance / false-negative acceptance — output uses FPF vocabulary but carries hidden category errors; run the mechanical distinction scan on every claim, not "does it sound right?" and not only "suspicious" ones
  self-magic — a system described as acting on itself without reflexive split; apply the ReflexiveSplit template
  role-as-part — a role listed as a component of a system; move the role to RoleAssignment, parts are holons only
  episteme-agency — "the report says", "the spec requires", "the model predicts"; add the acting system — Episteme is the content, not the actor
  method confusion — "the method was executed" mixing description, capability, and execution; split into MethodDescription, Method, Work in separate slots
  over-correction — rewriting acceptable notation from worry about edge cases; only the listed distinctions are mandatory, do not invent additional ones
Continues:
  ECPF.6 for admission of the repaired rendering
Reopen:
  FPF A.7 distinction revision; a new category-error class observed in field use
```

### ECPF.5:End
