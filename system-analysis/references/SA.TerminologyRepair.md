# SA.TerminologyRepair - Terminology repair

> **Trigger:** the analysis text uses a term whose value is contested, historical, or shared between two objects.

```episteme id="SA.TerminologyRepair" context="SystemAnalysis"
Grounding (FPF):
  builds_on: A.7, F.18, F.19
  coordinates_with: E.21

UseThisWhen:
  an analysis artifact conflates objects under shared names, or a needed name does not yet exist for a value the project already manages
  it repairs the terminology of an existing text; it does not rename the domain, and it is not a style pass
  not for: the conflation is a single sentence in an otherwise sound text (a one-off wording repair is enough); the naming of a new managed value is the real task and needs the full naming protocol with its own record

Result:
  the artifact gains a table and loses an ambiguity: readers can no longer resolve one phrase to two objects, and a reviewer can point at a row instead of arguing about wording

Solution:
  1. List the contested terms actually present in the artifact, not the ideal vocabulary: every word that could resolve to two objects.
  2. Separate the objects (A.7): for each conflated term, state the distinct objects and the relation that was conflated. In the sample, the phrase that named the element store also named the dialogue history and its live state — two structures, two names, one repair.
  3. Name each managed value (F.18, local-first): give the value the name its daily management already implies, and prefer the name already stable in the team's speech over an invented one.
  4. Mark historical names explicitly: when an old name must appear for traceability to earlier documents, the table records it as a historical alias with the date and the replacement — never as a current term.
  5. Build the table: term, exact value, what it is NOT, historical aliases. The table is part of the artifact (step 4 of the run), not a comment in chat.
  6. Edit the prose once (F.19): apply the table in a single pass and introduce no new abbreviation that re-fuses the rows.
  Recurring terminology failures: homonyms (one word covers two structures — the store of elements and the history of the dialogue, said with the same phrase); borrowed jargon (an infrastructure term names an application-level concept and imports the wrong boundaries with it); historical names (an old project name survives a redesign and keeps pointing at the old arrangement); unnamed managed values (a value is managed daily — an identifier scheme, a mode — but has no stable name, so every document renames it ad hoc). The cost is silent: the artifact reads coherently while different readers resolve the term to different objects, and the divergence surfaces only in implementation review.
  Boundary: the reach is limited by what the table contains — a conflation nobody listed survives the repair untouched; the change is local to the text — it does not rename the domain, does not create a naming record for new values, and does not alter the project's canonical vocabulary unless the project folds the table back into it.

Checks:
  CC-SA.TerminologyRepair.1 Every term in the table has exactly one value.
  CC-SA.TerminologyRepair.2 Every conflated pair has an explicit "what it is NOT" row.
  CC-SA.TerminologyRepair.3 Historical aliases carry a date and their replacement and are not used as current terms.
  CC-SA.TerminologyRepair.4 The prose pass introduced no abbreviation that merges two table rows.
  CC-SA.TerminologyRepair.5 The contested-term list was taken from the artifact's actual text, not from an ideal vocabulary.

Antipatterns:
  renaming without the table → build the table first; the new names die in the first abbreviation without it
  a style pass instead of a distinction repair → wording alone does not separate objects; the distinction repair (A.7) does, and the wording pass (F.19) is applied afterwards
  deleting historical names → mark them with date and replacement instead — traceability to earlier decisions survives only that way
  an ideal vocabulary invented for the artifact → name what the project already manages; invention belongs to the full naming protocol
  a table that nobody applies → step 6 is a single prose pass over the whole artifact, not a glossary appended to it
  fluency bias (the author reads their own text as unambiguous) → build the contested-term list by reading the artifact as a stranger, and write the "what it is NOT" column for that stranger
  renaming bias (repair invites wholesale renaming) → aliases are marked, not erased
  brevity bias (exact names are long and get shortened) → step 6 forbids new abbreviations that merge two rows; the check is on the prose, not on the table
  card bias (applied to a domain whose vocabulary is genuinely unsettled, it manufactures false stability) → there the naming protocol, not this repair, is the right move

Continues:
  SA.AnalysisRun — the full run (this body is its step 4)
```
