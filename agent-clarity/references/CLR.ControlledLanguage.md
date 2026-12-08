## CLR.ControlledLanguage - ASD-STE100-Style Controlled Writing (the ~80% Core)

> **Trigger:** The agent applies word- and sentence-level discipline to a message — term choice, verb forms, sentence length, voice — after the governing message is set (see CLR.PlainRewrite).

```episteme id="CLR.ControlledLanguage" context="AgentClarity"
Grounding (FPF):
  builds_on: F.19, E.10
  coordinates_with: F.18, A.6.P, EXD.3
UseThisWhen:
  wording must be unambiguous, consistent, and short at the word and sentence level
  output in English or Russian; this is the ~80% "how to write" discipline
  not when the problem is the governing message (CLR.PlainRewrite), the amount (CLR.MinimalOutput), or the reader's cognitive load (CLR.Readability)
Result:
  reader parses each sentence once: one meaning per term, one idea per sentence, one visible doer
  language-neutral core of ASD-STE100 Issue 9 (2025-01-15); the English-only dictionary (Part 2) is not reproduced — it is represented by rule 1
  exact thresholds (≤ 20/25 words, ≤ 3 nouns, no -ing, limited passive) are adopted from the standard, not independently measured
Solution:
  Apply in order — term (1, 7), verb form and voice (2, 4), sentence shape (3, 5, 6), definiteness (8):
   OneWordOneMeaning:
    one approved term per object or action throughout the message
    do not reuse a word for a second meaning; do not coin a synonym to vary the prose
    a technical term stays technical: define once, then use unchanged
   SimpleVerbForms:
    English: imperative, infinitive, simple present, simple past, simple future, past participle as adjective
    English: no -ing gerund or participle, no continuous or perfect tenses — "Open the valve", not "opening the valve"
    Russian: direct finite verbs in simple tenses; avoid participle and gerund chains that stack modifiers onto one noun
   OneIdeaPerSentence:
    ≤ 20 words for an instruction, ≤ 25 for a description (English)
    Russian allows slightly longer sentences but keeps one idea per sentence
    split the sentence when it carries a second action or condition
   ActiveVoiceVisibleDoer:
    state who or what does the action
    English: prefer active; passive only when the doer is unknown or unimportant
    Russian: avoid impersonal passive that hides the doer ("было сделано", "осуществляется")
   OneInstructionPerSentence:
    in procedures each sentence gives one action
    "Set the switch to ON. Then press START." — not one sentence with a check and two actions
   BoundedNounClusters:
    English: no more than three nouns in a row
    Russian: at most two or three dependent genitives ("температура масла двигателя")
    break a longer chain with a preposition
   SameWordSameThing:
    one object keeps one name everywhere; do not call the same thing "the tool", "the device", and "the unit" in one message
   MarkDefiniteness:
    English: choose a/an/the to mark exactly one referent
    Russian: mark definiteness by word order and demonstratives when the reader must know "a thing" vs "the thing"
  Repairs:
    "The device is bad." → "The device is defective." (one meaning)
    "Opening the valve, you will be starting the flow." → "Open the valve. The flow starts." (simple forms)
    set-switch-and-check-then-press in one sentence → three sentences (one idea each)
    "The value was increased." → "The operator increased the value." (visible doer)
    "the engine cooling system oil temperature" → "the oil temperature of the engine cooling system" (cluster)
    "The tool, the device, and the unit" → one name for the same part (same word)
Stop:
  each term is single-valued, each sentence carries one idea with a visible doer, each noun cluster is bounded
Checks:
  CC-CLR-CL-1: every term has one meaning; no multi-meaning word; no near-synonym variation
  CC-CLR-CL-2: no forbidden verb form (English: no -ing, no continuous or perfect; Russian: no participle pile-up)
  CC-CLR-CL-3: one idea per sentence; length within the target
  CC-CLR-CL-4: active voice with a visible doer; passive only when the doer is unknown or unimportant
  CC-CLR-CL-5: one instruction per sentence in procedures
  CC-CLR-CL-6: noun cluster ≤ 3 (English) or genitive chain ≤ 2–3 (Russian)
  CC-CLR-CL-7: same object, same name throughout; definiteness precise
Antipatterns:
  synonym drift: same object renamed to vary the prose → keep one name
  multi-meaning word: one word doing two jobs in one message → choose the single intended sense; rename the other
  gerund or participle pile-up: -ing chains or adverbial-participle chains → use direct finite verbs
  long sentence: two or more ideas, or over target length → split at the second action or condition
  hidden doer: passive or impersonal wording that drops who acts → name the doer
  stacked nouns: four-noun cluster or long genitive chain → break the chain with a preposition
  dictionary as prose: quoting ASD-STE100 Part 2 instead of applying rule 1 → apply one-word-one-meaning, not the word list
Continues:
  CLR.PlainRewrite: set the governing message first
  CLR.MinimalOutput: length discipline on the same wording
  CLR.Readability: sentence and paragraph shape beyond wording
  EXD.ExplanationDesign: EXD.3 — consistent names and one sufficient form after the wording is controlled
```