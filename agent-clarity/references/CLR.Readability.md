## CLR.Readability - Lower the Reader's Cognitive Load

> **Trigger:** The wording is plain and controlled, but the message still costs the reader effort — long words, long or dense sentences, a buried conclusion, unbroken walls of text, or detail dumped before the answer.

```episteme id="CLR.Readability" context="AgentClarity"
Grounding (FPF):
  builds_on: F.19
  coordinates_with: E.17, C.2.8, EXD.3
UseThisWhen:
  message is already plain and unambiguous yet still costs effort to parse
  not when the message is already cheap to parse and the problem is the governing message (CLR.PlainRewrite), the wording (CLR.ControlledLanguage), or the amount (CLR.MinimalOutput)
Result:
  reader parses each sentence once, holds each chunk in working memory, reaches the conclusion first
  every precise term and threshold the task needs survives
  plain-language bar: the reader finds what they need, understands it on the first reading, and can act on it (ISO 24495-1: relevance, findability, understandability, usability)
Solution:
  ShortCommonWords:
    use the common word over the rare one when both name the same thing
    do not replace a precise technical term with a vague common one; the object's own name stays
  ShortSentences:
    aim near 15–20 words (English); Russian tolerates a little more, but one idea per sentence holds
  LeadWithConclusion:
    put the answer, decision, or bottom line first; support it after (BLUF / inverted pyramid)
    a prerequisite may come first only when needed for safe reading
  OneIdeaPerParagraph:
    break long text into chunks a reader can hold (roughly three to five in working memory)
    start each paragraph with its topic sentence
  RevealStructure:
    use headings, lists, and whitespace that show the message's shape
    a list earns its form only when the reader must distinguish its members
  ScoresAsCueOnly:
    Flesch-Kincaid, Gunning Fog, SMOG, ARI measure word and sentence length; they say nothing about meaning or structure
    they diverge from one another and shift under preprocessing (punctuation, numbers, URLs); a controlled comparison found grade level six levels lower with no comprehension gain — the loss was coherence
    prefer raw counters (words, sentences, syllables, long words) over a grade threshold; never trade a needed term or threshold for a better score
  Repairs:
    background and caveats then "so the answer is no" → "No. [reason]."
    one unbroken 200-word paragraph → three short paragraphs, each with a topic sentence
    a precise term replaced by a common word to lower a Flesch score → keep the term; the score is not the goal
    a bulleted list where one sentence would do → the single governing sentence
Stop:
  the reader finds the point first and holds each chunk without re-reading; no term or threshold was sacrificed
Checks:
  CC-CLR-RD-1: common words used where they name the same thing; precise terms kept
  CC-CLR-RD-2: short sentences; one idea per sentence and per paragraph
  CC-CLR-RD-3: conclusion or answer first (BLUF); support after
  CC-CLR-RD-4: text chunked; structure (headings, lists) reveals the message
  CC-CLR-RD-5: readability treated as heuristic; no term or threshold sacrificed for a score
  CC-CLR-RD-6: plain-language bar met — find, understand, act on first reading
Antipatterns:
  score-chasing: optimizing Flesch or SMOG while dropping a needed term → keep the term; the score is not the goal
  dumbing down: a vague common word replacing a precise technical name → keep the object's own name
  buried lead: the answer hidden after background and caveats → lead with the answer
  wall of text: an unbroken block with no headings or paragraphs → break into chunks with topic sentences
  list for its own sake: a list that hides rather than reveals the message → use a list only when the reader must distinguish members
Continues:
  CLR.PlainRewrite: what the message must convey, before shaping it
  CLR.ControlledLanguage: word and sentence discipline this pattern extends to shape and order
  CLR.MinimalOutput: how much to write; this pattern orders and shapes what remains
  EXD.ExplanationDesign: EXD.3 — coordinate one sufficient form; keep content, expression, and help distinct
```