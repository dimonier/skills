# SA.AsIsVerification - As-is verification

> **Trigger:** the analysis states, or is about to state, how the system behaves now.

```episteme id="SA.AsIsVerification" context="SystemAnalysis"
Grounding (FPF):
  builds_on: A.10, B.3
  coordinates_with: E.21

UseThisWhen:
  an analysis artifact states the current state of a system and the statement must survive implementation review: the card turns "how things are" from recollection into checked fact with cited places
  not for: there is no inspectable system yet, so the current state is a greenfield description by definition — say so in the artifact instead of manufacturing places to cite

Result:
  the as-is changes from a paragraph of recollection into a table someone can be sent to check; a row without a place is visibly incomplete

Solution:
  1. Build the table: area, current state, consequence for implementation. One row per area the design touches.
  2. Cite the place for every state: file, function, configuration key, or document section. A row whose place cannot be named is moved to hypotheses with an explicit label, not kept as fact.
  3. Check the key places separately: the places the design hinges on (authorization token, audience validation, size limits, deduplication key) get their own verification pass with the derived conclusion and the precondition for enabling. A key place that fails verification blocks the design step that assumed it.
  4. State the as-of-now boundary: the measurement moment of the whole table; claims made after it carry their own dates.
  5. Separate hypotheses: anything not verifiable now is listed as a hypothesis with the check that would settle it, and hypotheses never enter the target-solution steps as premises (step 2(d) of the run: a presupposition is not issued as a proven fact).
  Recurring failures of as-is sections: memory as evidence ("we already handle that" recalled instead of checked, and the code says otherwise); intent as evidence (the design document describes the target, and the artifact reports it as current); unchecked key places (the token check, the audience check, the size limit — the places the whole design hinges on — verified last or never); no boundary of "now" (the as-is table silently mixes states from different dates). Each failure is cheap to make and expensive to discover, because an as-is row that is wrong does not look different from one that is right.
  Boundaries: the order is places before conclusions, and key places before the rest — both inversions are how as-is sections fail; the consequence column is required for every row because a state with no consequence is a fact the artifact did not need. The reach is bounded by the measurement moment — the artifact claims what was true when it was checked, not what is true later, and a table older than the change it describes is a hypothesis again. Depth follows consequence: the key places get the pass, the peripheral rows get the place.

Checks:
  CC-SA.AsIsVerification.1 Every as-is row cites a place; no row says "we believe".
  CC-SA.AsIsVerification.2 Key places each carry a derived conclusion and an enabling precondition.
  CC-SA.AsIsVerification.3 The measurement moment is stated, and post-boundary claims are dated.
  CC-SA.AsIsVerification.4 Hypotheses are labelled and excluded from design premises.
  CC-SA.AsIsVerification.5 Each row states its consequence for implementation, not only its state.

Antipatterns:
  "the code does X" without a citation → the claim is a hypothesis until the place is named
  a design document quoted as current state → intent is not as-is; check the code, then cite the document as intent if its own status matters
  key places checked last → they gate the design; check them first and write their conclusions first
  a silently mixed-date table → one measurement moment per table; later checks carry their own dates
  every row verified to the same depth → depth follows consequence
  confirmation bias (looking for places that confirm the design) → the key places are checked first and independently, and their conclusions are written before the rest of the table
  publishing bias ("not implemented" softened into "partially supported") → the state column records what the place does, and the consequence column carries the discomfort
  freshness bias (a table built over two weeks reads as one moment) → the boundary in step 4 is a single moment; anything checked later carries its own date
  card bias (a citable place can still be the wrong place — a helper function that is never called) → it checks what a place does, not whether the design's assumption about its role is right

Continues:
  SA.AnalysisRun — the full run (this body is its step 5)
```
