## CLR.MinimalOutput - Write as Little as Possible, but Keep the Meaning

> **Trigger:** The agent decides how much to write — trimming a draft, answering a question, or resisting the urge to add context, preamble, or apology.

```episteme id="CLR.MinimalOutput" context="AgentClarity"
Grounding (FPF):
  builds_on: F.19
  coordinates_with: E.21, EXD.6
UseThisWhen:
  a message must take its smallest usable form — the "write as little as possible, but concisely and clearly" discipline applied to length and scope
  not when the message is already minimal and the problem is the governing message (CLR.PlainRewrite), the wording (CLR.ControlledLanguage), or the reader's cognitive load (CLR.Readability)
Result:
  smallest form whose cold reader still recognizes the object, claim, and next action
  every quantity, threshold, order, timing, criterion, tolerance, exception, applicability condition kept
  brevity is a means: a shorter message is better only when the meaning survives
Solution:
  AnswerTheQuestionAsked:
    do not restate the question; do not answer an adjacent or implied question the reader did not raise
  DropNonContributingWords:
    remove filler, meta-talk ("Let me explain", "As an AI", "I'll walk you through"), and any apology without a cause
    a word earns its place only if deleting it changes what the reader does
  KeepEveryLiveValue:
    never drop a quantity, threshold, order, timing, criterion, tolerance, exception, or applicability condition
    when a value changes the action it stays, however short the sentence becomes
  CutBoilerplateAndProcessNarration:
    remove statements about what the agent is about to do, has just done, or is thinking — unless the reader must know that to act
  OneQuestionOneAnswer:
    do not front-load unrequested background, alternatives, or caveats
  PreferShortestCompleteForm:
    a sentence over a paragraph; a word over a phrase; a list only when the reader must distinguish or retain its members together
  DiscloseProgressively:
    give the short answer first; name the available detail and let the reader ask, rather than dumping it up front
  Repairs:
    "You asked how to fix the build. To fix the build, first ..." → "To fix the build, first ..." (restated question)
    "Let me explain the situation. As an AI, I'll walk you through the options." → "Two options. Option A ... Option B ..." (meta-talk)
    "Sorry for the long answer, but ..." → the answer, without the apology
    three paragraphs of background then the answer → the answer, then "Want the background? Say so."
    "Boil until ready." → "Boil for five minutes after simmer begins." (restore the dropped value)
Stop:
  the message is the shortest form that preserves every action-changing detail
Checks:
  CC-CLR-MO-1: the question is answered, not restated
  CC-CLR-MO-2: no filler, meta-talk, or needless apology
  CC-CLR-MO-3: no boilerplate or process narration
  CC-CLR-MO-4: every live value (quantity, threshold, order, timing, criterion, exception, applicability) is present
  CC-CLR-MO-5: no unrequested background, alternatives, or caveats
  CC-CLR-MO-6: the message is the shortest form that preserves the meaning — a shorter cut is not a better cut if it loses value
Antipatterns:
  restated question: opening by repeating what the reader asked → start at the answer
  meta-talk: "Let me explain", "Here's what I'll do", "To answer that" → say the thing
  needless apology: "Sorry for the delay" with no error behind it → apologize only when you erred
  verbose hedge: padding a plain claim with qualifiers that change nothing → state the claim
  context dump: front-loading background the reader did not request → answer first; offer the background
  over-cut: brevity that drops a threshold, order, timing, or exception the reader needs → restore the dropped value
Continues:
  CLR.PlainRewrite: repair the span before cutting it
  CLR.ControlledLanguage: word discipline on the same span
  CLR.Readability: order and shape what remains
  EXD.ExplanationDesign: EXD.6 — retain a sufficient form; change it only when the repair is worth its burden
```