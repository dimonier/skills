# SA.AcceptanceScenarios - Acceptance scenarios and requirement traceability

> **Trigger:** the artifact's properties exist and must become checkable — atomic criteria, a traceability table, and numbered scenarios with expected results.

```episteme id="SA.AcceptanceScenarios" context="SystemAnalysis"
Grounding (FPF):
  builds_on: A.2.3, A.10, B.3
  coordinates_with: E.21

UseThisWhen:
  an analysis artifact must make its properties acceptable and traceable: every property explicated into an atomic requirement, every requirement traced to the mechanism that closes it, and a numbered scenario per acceptance-relevant behaviour with an expected result that could fail
  not for: the artifact is exploratory and claims no properties that anyone will accept — then say that no acceptance is claimed, rather than writing scenarios nobody will run

Result:
  the artifact becomes acceptable in a way it was not before: a reviewer can point at a requirement, its mechanism and a scenario that would fail, instead of asking whether the authors feel confident; testers receive scenarios they execute rather than invent; owners receive a decision they can take on evidence

Solution:
  1. Explicate: for every property stated in the artifact, decide atomic requirement (independently checkable, one behaviour) or embedded property (a consequence of the design, checked through the design's own scenarios). State the decision, do not assume it.
  2. Minimal atomic set: the smallest set of atomic requirements whose joint acceptance covers the artifact's claims, each independently checkable and phrased so that "not met" is decidable.
  3. Traceability table: requirement, how it is closed (mechanism, component, contract row), status. Every requirement appears, and every "how" names a place rather than a promise.
  4. Numbered scenarios: per acceptance-relevant behaviour, a numbered scenario with steps and an expected result that could fail. Coverage is mandatory at minimum for error paths, deduplication, lifetime expiry, deferred binding, store failure, quota enforcement and log inspection.
  5. Scenario-to-requirement link: every scenario names the requirements it exercises; a requirement with no scenario is flagged as accepted-by-inspection only, with the inspection named.
  Recurring failures: embedded properties ("the system is idempotent" stated as an adjective, with no criterion, no scenario and nothing to accept or reject); untraceable requirements (a requirement appears with no link to the mechanism that closes it, so at review nobody can say whether it is done); scenarios that cannot fail ("the user opens the app and it works" — an expected result that is always true verifies nothing); coverage gaps by construction (error paths, deduplication, lifetime expiry, deferred binding, store failure, quotas and log inspection are where acceptance actually bites; skipping them is skipping acceptance).
  Order: explicate, then minimise, then trace, then write scenarios, then link back — the scenario set is a consequence of the requirement set rather than a list of what is easy to test. The mandatory seven areas are a floor, not a taxonomy — they are the areas where the sample's design actually failed. Scenarios are numbered so a contract row or a review note can reference them.
  Boundaries: this card assumes a deliverable someone will accept — where acceptance is not a real act, the traceability table is ceremony and the card should not be applied. The cost is the traceability table's maintenance: it decays as implementation moves, and it needs an owner or it becomes a historical document within a release — which is why the table lives in the artifact and not in a separate register nobody opens.

Checks:
  CC-SA.AcceptanceScenarios.1 Every property is explicated: either an atomic requirement or an embedded property with its mechanism.
  CC-SA.AcceptanceScenarios.2 The traceability table is complete — requirement, how, status — with no empty "how".
  CC-SA.AcceptanceScenarios.3 Scenarios are numbered, carry falsifiable expected results, and cover the mandatory seven areas.
  CC-SA.AcceptanceScenarios.4 Every requirement links to at least one scenario or to a named inspection.
  CC-SA.AcceptanceScenarios.5 The distinction between atomic and embedded is stated per property, not implied by formatting.

Antipatterns:
  an adjective as a requirement → explicate it, or mark it embedded with the mechanism that checks it
  a scenario that always passes → rewrite until it could fail; name the mistake it would catch
  "how it is closed" as a promise → name the mechanism and the place
  acceptance deferred to the testing phase → the scenarios live in the analysis artifact; testing executes them, it does not author them
  a traceability table with every status "done" → status reflects evidence: open, covered by design, covered by a run
  vastness bias ("the system is reliable" feels like it covers more than five atomic requirements) → a property with no criterion is not acceptance material; it is a wish, and the artifact says so
  safe-scenario bias (scenarios written to pass) → the mandatory seven coverage areas are chosen precisely because they are the ones that fail
  inspection bias (requirements that resist a scenario quietly marked "covered by design") → accepted-by-inspection is allowed, but the inspection must be named and the flag stays visible
  card bias (where acceptance is not a real act, the traceability table is ceremony) → do not apply the card there

Continues:
  SA.AnalysisRun — the full run (this body is its steps 14 and 16)
```
