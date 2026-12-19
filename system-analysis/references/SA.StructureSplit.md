# SA.StructureSplit - Separation of independent structures

> **Trigger:** before designing, when the problem mixes independent entities and there is a risk that design will fuse them.

```episteme id="SA.StructureSplit" context="SystemAnalysis"
Grounding (FPF):
  builds_on: A.22
  coordinates_with: E.21

UseThisWhen:
  choose which organization of constituents and relations someone needs in order to understand a situation, make a decision, or design an arrangement — and record, per structure, the inferences that are forbidden from it
  a structure claimed as a structure in its own right must have constituents and selected relation occurrences with independent grounds (A.22:1)
  not for: the structures of the situation are already separated and agreed and the work is only to design within a fixed structure (that is step 7 of the run); the situation genuinely has one structure and splitting it would change no action

Result:
  per structure, a recorded row of forbidden inferences that someone can be held to; design reviews gain a place to point at when a fused assumption appears; because the rows state what follows from what, a fused reading reintroduced in a later edition is visible as a missing row

Solution:
  1. Name the independent structures of the situation. Each is an organization of constituents and relations with grounds independent of the others (A.22:1). In analysis artifacts the recurring four: carrier (storage), address (routing and access path), access verdict (authorization outcome), lifecycle (state and retention over time).
  2. For each structure, record what does NOT follow from it. The typical discriminators: carrier is not address — writing to a store does not make it the endpoint readers use; identifier is not access verdict — a key points, it does not authorize, and the authorization check is a separate structure with its own grounds; data state is not lifecycle — a status value does not entail retention, and lifetime and deletion are governed separately; method is not performer — what the operation specifies is not the account of who or what executes it.
  3. Choose the organization for the decision at hand (A.22:1, second move): which relations and constraints account for the difference in the recipient's action? Does the answer depend on a property of each participant, on what one supplies to another, or on a condition they must meet together?
  4. Test with an allowed change of arrangement (A.22:1, third move): try a change that leaves the description the same; if the change would alter the required action or its justification, retain the distinction.
  5. State the selection-use frame (A.22:1, fourth move): the named use that calls for the structure, the constraints applied, the selected organization, and the conclusion it warrants.
  Fusion errors the card prevents — each survives into implementation as a wrong invariant: an identifier or key treated as an access mandate (possession implies permission; an access check "already done by the key"); the carrier treated as the address (write path and read path diverge, and the fused view hides it; a read replica "the same as the write store"); a data state treated as a lifecycle (a record's status read as its retention; a lifetime "implied by the state"); a method treated as its performer (the operation's description read as the account of who executes it; a background job "the caller's responsibility").
  Boundaries: the card does not select the right authorization mechanism, retention rule or write path — it only prevents one being read off another; the recurring four are an example, not a template — name the structures the situation actually has.

Checks:
  CC-SA.StructureSplit.1 Every named structure has grounds independent of the others.
  CC-SA.StructureSplit.2 Each structure carries an explicit "what does NOT follow from it" row.
  CC-SA.StructureSplit.3 The selected organization serves a concrete action of a named recipient, not generality.
  CC-SA.StructureSplit.4 The recurring confusions (identifier as mandate, carrier as address, state as lifecycle, method as performer) are either resolved or declared absent for this situation.
  CC-SA.StructureSplit.5 An allowed change of arrangement was tried and the distinctions that survive it are the ones recorded.

Antipatterns:
  a diagram taken for the organization → select the organization for an action first; draw it afterwards
  a structure without a selection-use frame → the frame is mandatory in step 5; "structure in general" is not usable
  splitting for purity → separate only what changes the action or its justification; leave the rest fused on purpose and say so
  "the key is the authorization" → step 2 forbids it by construction; the access verdict is listed as its own structure with its own grounds
  four rows copied into every artifact → the recurring four are an example, not a template
  purity bias (splitting everything multiplies entities that change no action) → steps 3 and 4 keep the rest fused on purpose; a structure whose discrimination changes nothing is dropped, visibly
  diagram bias (a fused drawing is the error the card prevents) → the organization is chosen for an action; the diagram is its consequence and is redrawn after step 5
  author bias (the analyst's design presupposes one fused reading) → the "what does NOT follow" row is written before the design, not reconstructed after it
  card bias (applied to an operational incident it produces categories where a timeline is needed) → non-use boundary

Continues:
  SA.AnalysisRun — the full run (this body is its step 3)
```
