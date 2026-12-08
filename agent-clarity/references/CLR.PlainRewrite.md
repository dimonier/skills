## CLR.PlainRewrite - Ontology-First Plain Rewriting of the Agent's Own Output

> **Trigger:** The agent is about to write, or is revising, any message to a human — a sentence, paragraph, answer, list, or explanation — that is harder to understand than the task needs.

```episteme id="CLR.PlainRewrite" context="AgentClarity"
Grounding (FPF):
  builds_on: F.19, E.10
  coordinates_with: F.18, E.10.ARCH, C.2.8, EXD.1, EXD.Reference:3
UseThisWhen:
  bounded output for a human reader, and the draft makes the reader:
    invent a missing operand
    accept an implausible relation
    guess what a pronoun refers to
    interpret a list with no stated purpose
    wait through caveats and ornament before the governing message
  signs:
    verb or relational noun whose needed participant is not cheaply recoverable
    grammatical subject cannot bear the asserted predicate, even inside a denial
    contrast, warning, or guard against a reading no plausible intended reader would make
    one head or predicate imposed on unlike members
    examples presented as a classification, or a catalogue presented instead of a proposition
    coordination repeated inside phrases and across clauses, or stacked modifiers, where one governing statement would do
  not when:
    one visible word or head has an unresolved technical use → E.10 exact route
    the question is a durable reusable name → F.18
    evocation, rhythm, or ambiguity is the declared work (quotation, poetic or ceremonial passage) → do not flatten into technical instruction
Result:
  repaired text, or a blocker naming the unresolved meaning
  reader reaches the object, claim, and action with minimal effort
  required technical distinctions survive; invented foils, false agency, reference puzzles, catalogue rhetoric do not
  normal result is repaired text, not an audit form or ledger
Solution:
  StateGoverningMessage:
    say what object, claim, action, event, or distinction the span must convey
    mark process narration, status language, defensive caveats, ornamental detail that may displace it
    apparatus receives no protection for being true or polished
  RecoverPredicateAndParticipants:
    identify the operation and every participant that changes it: actor, object, source, target, result
    ask the same of relational nouns — of what, for what, between what
    leave an argument implicit only when one intended value is cheaply and uniquely local
  CheckPredicateCompatibility:
    recover what the complete claim asserts under its negation or conditions; test the subject under the intended reading
    a positive assertion must assign its predicate to a compatible kind
    a denial may correct an evidenced type mistake; without that ground it introduces an idle alternative
    keep ordinary metonymy when the relation is established and the capable participant stays recoverable
    the defect is not a word class or forbidden syntax: judge the supported relation and the receiving use, not the presence of "not", a comma, or a particular verb
  ResolveReferentsAndKinds:
    pronouns, demonstratives, omitted heads, repeated labels must select one locally appropriate referent
    preserve object kind, claim or relation kind, and use boundary whenever one changes the claim
  TestContribution:
    try deleting every optional contrast, guard, modifier, example, coordinated member, extra proposition
    remove it when the reader can still recognize, understand, decide, and act the same way
    local truth and grammatical fit do not earn a phrase a place
  CoordinationAndLists:
    receiving use: a list earns its form only when the reader must distinguish or retain its members together; otherwise state the governing claim or a representative case
    membership: state the proposition the series serves; use one head only if it fits every member; mark examples when completeness is plausibly ambiguous
    discourse load: keep a member only when it adds a distinct consequence
  ForegroundRewriteCompare:
    put the governing event, claim, requested action, or decision before atmosphere, examples, caveats, catalogues
    a prerequisite may come first when needed for safe action
    write the shortest ordinary sentence that preserves every live predicate, participant, established term, polarity, and action-changing detail (quantity, threshold, order, timing, criterion, exception, applicability)
    compare before and after: an unsupported change of kind, relation, scope, use, or operational effect is a loss and blocks the rewrite
  Rendering:
    keep ontology visible only where it carries the sentence: "The aircraft flies" beats a typed expansion unless the flight function or slot relation is under repair
    precision before coarsening: restore head kind, then qualifier claim, then comparison basis, before any shorter rendering
    after changing words, reread the changed sentence and only the nearby text needed to determine its referents, predicate, participants, contrast, and result
  Repairs:
    "Take the mixture and then pour." → "Pour the mixture into the flask." (missing operand)
    "The evidence does not notice the error." → "New evidence gives the reader grounds to check or revise the first distinction." (impossible agency)
    "The result is not a final scheme of the world, but the ability to problematize again." → "The result is the ability to problematize again." (invented foil)
    goals and objectives, forms and methods, quality and efficiency "are supported" → state the actual capability or decision; keep only members with distinct consequences
    background before "the museum is burning and the fire engine is no longer needed" → put event, location, safety consequence, requested response first
    "The diagram shows the dependency." → retain when the diagram depicts it and the reader can recover the relation
    reject "Boil for five minutes after simmer begins" → "Cook until ready.": it loses the five-minute duration, start condition, stop criterion
Stop:
  a cold reader can recover the repaired claim and the next action; no live distinction was traded for smoothness
Checks:
  CC-CLR-PR-1: the repair names the span and visible apparatus candidates before rewriting
  CC-CLR-PR-2: governing object, claim, event, action, or distinction appears before optional apparatus
  CC-CLR-PR-3: predicate, required participants, relational-noun complements, and local referents are recoverable without author memory
  CC-CLR-PR-4: positive assignments are kind-compatible; a denial passes the grounded-contribution test
  CC-CLR-PR-5: every retained contrast, guard, modifier, example, and coordinated member changes what the reader does
  CC-CLR-PR-6: the rewrite preserves every live term, polarity, quantity, threshold, order, timing, criterion, exception, applicability
  CC-CLR-PR-7: a cold reader can recover the repaired claim and next action; no type label is added where it changes nothing
Antipatterns:
  invented foil: denial of a reading no plausible reader would make → state the positive claim or action
  impossible agency: incapable subject receives a predicate only so the prose can deny it → name the capable participant and allocate the action positively
  missing operand: verb or relational noun omits the value that decides the operation → restore it unless one intended value is cheaply and uniquely local
  catalogue instead of proposition: items accumulate but never state the claim or action → proposition first; keep only consequential members
  hypergeneric repair: "object", "item", "value", "relation" hide the actual object → restore the practitioner-recognizable object and relation
  plain-language drift: smooth prose drops the kind named by a value or boundary → remove apparatus first, then restore wording precision before shortening
  over-annotation: a clear sentence expands into type labels that change nothing → keep the domain sentence; annotate only the term under repair
Continues:
  CLR.ControlledLanguage: word- and sentence-level discipline after the governing message is set
  CLR.MinimalOutput: length discipline on the same span
  CLR.Readability: shape and order of the repaired span
  CLR.DialogueErgonomics: the turn around the message
  EXD.ExplanationDesign: establish the question (EXD.1) and obtain the subject account (EXD.Reference:3)
```