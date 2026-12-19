# SA.ContractDesign - Contract design

> **Trigger:** the target solution is fixed at the architecture level and the interfaces between components must be specified before implementation.

```episteme id="SA.ContractDesign" context="SystemAnalysis"
Grounding (FPF):
  builds_on: A.6.C, C.30
  coordinates_with: E.21

UseThisWhen:
  an analysis artifact must specify the contracts of the target solution: the shapes of write, read and result operations, the error semantics, and the behavioural guarantees integrators will rely on
  a contract hangs on a boundary that exists
  not for: the interface already exists and the task is to describe it as built (that is an as-is verification of the running contract); the boundary between components is not yet decided, so there is nothing to hang a contract on

Result:
  integrators stop guessing: the artifact answers what a failure means, whether a retry duplicates data, and what a page contains; the implementer receives a specification instead of a shape, and the acceptance body receives error rows that become acceptance scenarios

Solution:
  For each interface of the target solution, specify:
  1. Write contract: request shape, validation rules, what a successful write returns, and the two-phase behaviour when the operation is not atomic — what is visible mid-write.
  2. Read contract: request shape, filtering, ordering, and the consistency level promised (read-your-writes, eventual, stale-bounded).
  3. Result envelope: one wrapper shape for all operations of the interface — status, payload, metadata. An operation that deviates states the deviation as a rule, not as a default.
  4. Error table: every failure mode, its code, its semantics (retryable or not, partial effect or none) and what the client must do. "Internal error" without semantics is not a row.
  5. Behavioural guarantees: idempotency (which operations are idempotent and under what key), deduplication (content hash, client key or window), offset and pagination and search (cursor or offset, stability under concurrent writes, total count or not).
  6. Reuse: which shared utilities the operation reuses — text extraction, recognition, normalisation — named, so the implementation does not fork them.
  Recurring failures of interface specification: happy path only (the success shape is specified and the error shape is "it returns an error", so integrators cannot branch on what they cannot see); implicit idempotency (a retry-safe or retry-unsafe operation is not declared; the integrator guesses and duplicates data); envelope drift (the result wrapper differs per endpoint without a rule, so every client special-cases); pagination by accident (offset and limit semantics are left to the implementation; cursor against offset, stability under writes and total-count behaviour are never decided).
  Order: write, read, envelope, errors, guarantees, reuse — the way an integrator reads a contract: what do I send, what comes back, what can go wrong, what is guaranteed. Writing the error table before the success shape is a deliberate inversion of authorial comfort, because the errors are where integration fails.
  Boundaries: every rule fixed here constrains implementation, and a rule fixed wrongly is expensive to change later — the card does not fix values it cannot ground: a pagination total that cannot be promised honestly is refused rather than specified. The card specifies contracts; it does not test them — a complete contract table can be entirely wrong about the store's behaviour, which is what the as-is verification of the key places exists to catch.

Checks:
  CC-SA.ContractDesign.1 Every operation has a write or read shape, an error table and a declared idempotency.
  CC-SA.ContractDesign.2 The envelope is one shape, with deviations stated as explicit rules.
  CC-SA.ContractDesign.3 Pagination semantics are decided, not inherited from an implementation.
  CC-SA.ContractDesign.4 Reused utilities are named per operation.
  CC-SA.ContractDesign.5 Non-atomic operations state what is visible mid-write.

Antipatterns:
  "returns an error on failure" → the error table is the specification; write it before the success shape
  idempotency left implicit → declare it per operation with the key it is idempotent under
  a second envelope "for this endpoint" → deviations are rules, not defaults; state the rule and its reason
  pagination decided in code → decide it in the contract; code obeys
  reuse described as "we will use the existing utility" → name the utility per operation, so the implementation cannot fork it silently
  happy-path bias (the author writes what the operation returns when it works) → the error table is written before the success shape in each contract
  symmetry bias (an identical envelope for every operation hides that some operations genuinely return nothing) → deviations are stated as rules, which keeps them visible
  implicit-retry bias (authors assume their own client) → idempotency is declared per operation with its key, not assumed from the verb
  card bias (a complete contract table can be wrong about the store's behaviour) → this card specifies contracts; it does not test them

Continues:
  SA.AnalysisRun — the full run (this body is its step 9)
```
