# SA.AnalysisRun - Full system analysis

> **Trigger:** an agreed problem or requirement must become a self-contained system-analysis artifact that directly precedes implementation and can be used to accept and trace the result.

```episteme id="SA.AnalysisRun" context="SystemAnalysis"
Grounding (FPF):
  builds_on: A.22, A.7, F.18, F.19, C.32.P2S, A.10, B.3
  coordinates_with: E.21

UseThisWhen:
  a group has an agreed problem or requirement and must produce the analysis that makes implementation possible and acceptance possible: what exists now (verified, not guessed), what the target looks like, what data and contracts carry it, which flows move through it, what protects it, and by which numbered scenarios it will be accepted
  the analysis artifact is the bridge between the problem side (what must hold) and the realization side (how to bring the system into being): assembled here, complete and self-contained, so the implementation decisions that follow are traceable back to it
  only one artifact layer is needed → take a branch body: SA.StructureSplit, SA.TerminologyRepair, SA.AsIsVerification, SA.OptionComparison, SA.ContractDesign, SA.SecurityMapping, SA.AcceptanceScenarios
  not for: the problem or requirement is not yet agreed (enter dpf-business-analysis); the analysis artifact already exists and only has to be republished in another view; the data model is the subject itself (this package carries no standalone data-model body)
  non-use boundary: this card assumes an artifact-shaped deliverable with an agreed problem behind it; exploratory work whose question is still being discovered is under-served — forcing the run there produces nineteen thin layers

Result:
  an acceptable artifact instead of a solution sketch: a verified as-is, a priced choice, four contract tables, a traceability table and numbered scenarios; it reads and is acceptable without references to other entities' codes

Solution:
  Steps — each yields one checkable layer of the artifact; step names follow the sections of the reference system-analysis artifact:
  1. Answer in one paragraph. State the target condition completely and first: what is proposed, where it is stored, who writes and reads it, what the key invariants are, and the price paid for the choice. A reader who reads only this paragraph must be able to act on the decision.
  2. Task framing — four sub-steps: (a) the question — which classes of data or objects are involved and why they must not enter the context or carrier whole; (b) what is already agreed — the boundary of agreement, what the analysis covers and what it does not; (c) what remains an engineering decision — the explicit list of choices the agreement does not make on the project's behalf; (d) epistemic status — a presupposition is not issued as a proven fact, canonical statuses are not rewritten here, numbers without a source are marked as candidates.
  3. Method of distinction (structure separation). Before designing, separate the independent structures and record what does NOT follow from each (carrier, address, access verdict, lifecycle). This prevents the central error of reading a key or identifier as an access mandate. Grounded in the selected-structure discipline of A.22; the move is carried by the structure-separation body (SA.StructureSplit).
  4. Terminology apparatus. A table of terms with the exact value of each; synonyms and historical names are separated (for example "session memory" as the element store only, not the dialogue history). Grounded in A.7, F.18, F.19; the move is carried by the terminology-repair body (SA.TerminologyRepair).
  5. As-is from code. Not guesses but checked places: a table "area → current state → consequence for implementation", an explicit "as of now" boundary, and separate checks of the key places (token, audience) with the derived conclusion and the precondition for enabling. Grounded in A.10, B.3; the move is carried by the as-is verification body (SA.AsIsVerification).
  6. Target solution. The chosen element or model; a table of considered variants with pros, cons and verdict, an honest note of previously fixed collegial positions, and what is deliberately NOT combined. The move is carried by the option-comparison body (SA.OptionComparison).
  7. Architecture and boundaries. Components and their relations, boundaries and numbered rules, access paths to the single store, placement of the component.
  8. Data model. Entities, schema, model notes (deduplication, states derived from coordinates, time, derived elements), key scheme, migration plan.
  9. Contracts. Write, read, result envelope, error table and failure semantics, idempotency and deduplication, offset, pagination, search, reuse of text extraction and recognition. The move is carried by the contract-design body (SA.ContractDesign).
  10. Flows. A sequence for each key scenario plus invariants (long results, attachment materialization, read, deferred binding, deletion, manifest).
  11. Lifecycle and consistency. States, two-phase write, deletion, lifetime, cascade, soft and hard delete, backup and restore, observability.
  12. Limits, quotas, performance. A parameter table where every value states its origin (requirement, existing implementation, or candidate); stated separately, what is NOT a limit.
  13. Security, identity, compliance. Trust boundaries, threats and countermeasures, what exactly the code does, the governing policy, compliance with security requirements, residual risks. The move is carried by the security-mapping body (SA.SecurityMapping).
  14. Requirements: traceability and explication. Explicate "atomic requirement" against "embedded property"; the minimal set of atomic acceptance criteria; the traceability table "requirement → how it is closed → status". The move is carried by the acceptance body (SA.AcceptanceScenarios).
  15. Open decisions. Table: decision, options, recommendation, who confirms.
  16. Acceptance scenarios. Numbered scenarios with expected results, covering error paths, deduplication, lifetime expiry, deferred binding, store failure, quotas and log inspection. The move is carried by the acceptance body (SA.AcceptanceScenarios).
  17. Risks. Likelihood, impact, countermeasure.
  18. Sources and grounds. The complete list of sources and the concrete places in the codebase.
  19. Appendix: what to verify before implementation. A checklist of open verifications (limits, search, store availability, concurrency, media types, security sign-offs).
  The layer order is not a waterfall: a layer may be revisited when a later step falsifies an earlier one — contract design revealing an as-is fact is the ordinary case — and the revisit is recorded in the artifact, not silently absorbed. Step 8 has no branch body: a data model is a design layer performed inside the run, not a single move invoked on its own at other times.
  Invariants of the method — what distinguishes it from a solution sketch: (a) the as-is is always confirmed by code or source; (b) the agreed is separated from the engineering and from the canonical status; (c) values carry their origin explicitly; (d) every property receives a checkable criterion and an acceptance scenario; (e) the artifact is self-contained and does not reference other entities' codes.
  Reach limit: where the system is not inspectable (no code, no configuration, no owner to ask), steps 5, 12 and 18 degrade into hypothesis lists and the artifact must say so; the method does not manufacture evidence.

Stop:
  a step is done when its layer exists and passes its own check; "mentioned" is not "done"

Checks:
  CC-SA.AnalysisRun.1 Every step produced a checkable layer, not an essay.
  CC-SA.AnalysisRun.2 The as-is is verified against code or source and cites concrete places (step 5).
  CC-SA.AnalysisRun.3 The terminology table separates synonyms and historical names (step 4).
  CC-SA.AnalysisRun.4 Solution variants are compared with their verdicts, and the price of the choice is stated (step 6).
  CC-SA.AnalysisRun.5 Every property has a criterion and a numbered acceptance scenario (steps 14, 16).
  CC-SA.AnalysisRun.6 Open decisions name who confirms them (step 15); every parameter states its origin (step 12).
  CC-SA.AnalysisRun.7 The artifact reads and is acceptable without references to other entities' codes (invariant e).
  CC-SA.AnalysisRun.8 The step 1 answer was re-checked against the verified as-is, and the revisit is recorded.

Antipatterns:
  conjecture presented as as-is → step 5 executes against code or source; a claim without a named place is moved to hypotheses
  agreed mixed with engineering → step 2(b) and 2(c) are written as two separate lists before design starts
  a key treated as an access mandate → step 3 records, per structure, what does NOT follow from it
  terms used without a table → step 4 is mandatory and precedes prose editing
  parameters without origin → step 12 marks every value requirement, existing implementation or candidate
  "acceptance later" → steps 14 and 16 live in the same artifact; testing executes the scenarios, it does not author them
  an artifact that is a bundle of links to other projects' codes → self-containment is checked (invariant e) before the artifact leaves the author
  skipping steps "because they are obvious" → a skipped step is an unaccepted property; if a step genuinely does not apply, say so in the artifact
  answer-first bias (the one-paragraph answer becomes the conclusion the rest defends) → re-read step 1 after step 5 and correct it there, visibly
  completeness bias (filling every layer from intent so the artifact looks finished) → a layer that can only be filled from intent is marked open; an open layer is cheaper than a wrong one
  linearity bias (the numbered run read as settled stages) → record every revisit instead of rewriting history
  author bias toward a chosen design → the options table is written before the chosen option is written up

Continues:
  SA.StructureSplit (step 3), SA.TerminologyRepair (step 4), SA.AsIsVerification (step 5), SA.OptionComparison (step 6), SA.ContractDesign (step 9), SA.SecurityMapping (step 13), SA.AcceptanceScenarios (steps 14, 16)
```
