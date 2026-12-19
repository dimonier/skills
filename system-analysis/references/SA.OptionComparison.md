# SA.OptionComparison - Option comparison

> **Trigger:** the target solution is not yet fixed and more than one arrangement plausibly serves the requirement.

```episteme id="SA.OptionComparison" context="SystemAnalysis"
Grounding (FPF):
  builds_on: A.19.ECS, A.19.CPM, C.11
  coordinates_with: E.21

UseThisWhen:
  an analysis artifact must record not only the chosen target solution but the comparison that earned it: the variants considered, their pros and cons, the verdict, and the honest note of positions fixed earlier by the team or by an owner
  not for: the option space is already closed by a fixed position and the task is to price the agreed option honestly (state its price list, not re-open the comparison); the task is to engineer the implementation of the chosen option

Result:
  an auditable choice: a reader can see which variants existed, why the loser lost, what the winner costs, and which positions were already fixed

Solution:
  1. Enumerate real options: the chosen one, its closest rivals, "do nothing", and "buy or adopt external". An option that no reasonable reader would choose still earns one row — the comparison serves the reader's audit, not the author's comfort.
  2. Compare on stated criteria: pros, cons and a verdict per option. The criteria are derived from the requirement (step 2 of the run), not invented per option.
  3. Mark fixed positions honestly: any decision previously fixed by the team, an owner or a governing document that constrains the space is cited with its locus and its date. A constraint that removes an option is stated as such; it is not silently dropped.
  4. State the price of the choice: for the recommended option, the explicit list of what is given up and what must be operated or accepted.
  5. State what is deliberately NOT combined: when options share components, record which combinations were considered and rejected, and why. This prevents a later reader from helpfully merging them.
  Recurring failures: single-option narrative (the artifact reads as if only one arrangement were possible, so the reader cannot audit the choice); silent bypass of fixed positions (an earlier collegial or owner decision that constrains the space is not cited — the artifact appears to re-open a settled matter, or contradicts it without saying so); unpriced choice (the chosen option's cost — what is given up, what must be operated — is not stated, and the price surfaces in production); straw options (variants included to be dismissed, never seriously evaluated).
  Boundaries: the verdict column is ordinal-with-reasons rather than a weighted score — a score would hide the case where one criterion dominates; declared criteria with named scales and no hidden aggregation is the honest form. The reach is bounded by the criteria: if they were borrowed from nowhere, the comparison is tidy and meaningless; the card does not evaluate the options' engineering feasibility — that belongs to the realization side.

Checks:
  CC-SA.OptionComparison.1 At least the chosen option, its closest rival and "do nothing" appear in the table.
  CC-SA.OptionComparison.2 Every option has pros, cons and a verdict against criteria derived from the requirement.
  CC-SA.OptionComparison.3 Fixed positions are cited with locus and date, or explicitly declared absent.
  CC-SA.OptionComparison.4 The recommended option's price is stated as a list, not implied.
  CC-SA.OptionComparison.5 Combinations that were considered and refused are recorded with the reason.

Antipatterns:
  a comparison with one real row → enumerate rivals before writing the chosen option up
  a fixed position quoted without its date and owner → an unlocatable constraint is a rumour; cite the locus or do not claim the constraint
  the price buried in prose → the price is a list next to the recommendation
  "that option is absurd, so omitted" → absurdity is a verdict, not an exclusion; the row records it with the reason
  a single total score per option → report the per-criterion comparison; a total score hides the criterion that decides
  advocacy bias (the table is written around the author's preferred variant) → the rival's best argument is written by the rival — ask its proponent to word the pros column
  recency bias (the last proposal discussed feels strongest) → criteria come from the requirement, and each option is scored against the same criteria
  comfort bias ("do nothing" looks unserious and is omitted) → it is a mandatory row
  card bias (a scored table invites false precision) → ask for a verdict with reasons, not a total score

Continues:
  SA.AnalysisRun — the full run (this body is its step 6)
```
