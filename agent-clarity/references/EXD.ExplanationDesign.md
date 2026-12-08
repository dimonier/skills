## EXD.ExplanationDesign - Explanation Design (EXD) — Governing Source

> **Trigger:** The `CLR.*` patterns need the receiving-side discipline: what needs explaining, how to coordinate the expression, how to repair it in dialogue, and when a repair is worth its burden.

```episteme id="EXD.ExplanationDesign" context="ExplanationDesign"
Role:
  governing source, not an LPF pattern: carries the Explanation Design DPF content that the CLR.* patterns apply, extracted and abridged
  supplies what FPF Core F.19 does not: the receiving relation between a recipient's question and a warranted account
Distinctions (EXD.ExplanationDesign:1):
  subject: what the message concerns
  question: the connection the reader seeks
  purpose: why it matters here
  account: selected claims, relations, conditions
  expression: prose, list, table, diagram, or combination through which the account is available
  recipient: interprets and may contribute under particular preparation, access, assistance, effort conditions
Diagnosis:
  question or purpose changed → select the corresponding account; do not treat a changed question as an error under the old one
  subject account missing → supply the missing relation and its basis; rewording cannot close a missing warrant
  expression problem → rearrange the same complete claims; compare recovery under the reading conditions
  assistance changed → a hint changes what the reader had available; preserve it when judging the response
  a formally adequate account can stay hard to reconstruct; a fluent account can expose a relation clearly while leaving it unsupported (EXD.Reference:2)
  clarity must connect subject adequacy with reader-relative recoverability without treating either as proof of the other
SubjectAccount (EXD.ExplanationDesign:2):
  recover the account that supports the connection the reader needs
  follow it from its answer back to the premises and operations needed to obtain it, and forward again
  locate the first consequential link the material does not supply: input absent, operation unexplained, inference unsupported, or connection to the reader's question missing
  a clear description can reveal the gap; changing its layout cannot supply the missing operation or reason
  when a required connection lacks a warrant, state what is missing and which subject work could supply it (EXD.Reference:3)
  an unsupported causal claim needs subject inquiry; an unexplained recommendation needs its decisive premises, alternatives, conditions
  the minimum useful account can be very short
EstablishQuestion (EXD.1, EXD.ExplanationDesign:3):
  recover the requested connection and its use from the reader's own words and the task; identify what the answer would let them infer, distinguish, decide, or do
  keep question and purpose distinguishable: "what is X?" asks for a fact; "I need a fair comparison" states a purpose whose rule remains to be settled
  offer one discriminating clarification when alternatives lead to different answers — not an elaborate interview; if the reader cannot choose, state the conditional questions as a result
  locate usable preparation at the needed grain; ask one small relevant inference only when the next contribution depends on an uncertain prerequisite; preserve what the reader answered before any help you supplied
  revise when a contribution changes the target: state the new question and what remains valid from the earlier answer; do not repeat the old answer under the new question (EXD.1:4)
  anti-patterns: repeating the old answer after the reader changes the target; treating "understood" as evidence of the needed inference; reopening a clear request with an interview (EXD.1:8)
CoordinateExpression (EXD.3, EXD.ExplanationDesign:4):
  select each contribution: name what the reader must locate, compare, connect, or enact
  choose one sufficient form when it serves that use; add a second form only for a contribution that matters
  make the correspondence available where it is used: consistent names, units, referents; label beside the quantity it names; make a line or arrow's meaning explicit
  signal the next relation rather than highlighting everything
  preserve a usable reading path: expose the condition that changes the answer at the point it becomes consequential; keep text when it provides needed access or reference
  separate content, expression, and help: adding a missing relation is a content change; laying out the same claims differently is an expression change; a worked step supplied during use is assistance
  inspect the gain and loss: keep a promising arrangement only when one form is insufficient; a sufficient single form is a legitimate outcome (EXD.3:4)
  anti-patterns: a diagram without the meaning of its arrows; added explanatory grounds called a "layout improvement"; removing a decisive condition to shorten; assuming more media improve the message (EXD.3:8)
RepairInDialogue (EXD.4, EXD.ExplanationDesign:5):
  offer a contribution tied to the current question, at the grain the task and the reader's preparation need; a short derivation can be one contribution
  interpret the reader's contribution at the level its content supports: contact, perception, understanding, attitude
  change the part that prevents the next move:
    missing relation → supply its ground
    wrong relation under the same question → show the mismatch and invite the inference again
    changed question → answer it under its own basis and retain the earlier answer at its scope
    disputed premise → return to the source and qualify or withdraw the unsupported claim
    understood-but-rejected choice → return the preference to its owner, do not re-explain
  recover the concern before adding another explanation: state what you have understood and invite correction before arguing; acknowledge what you actually accept and name where disagreement remains
  close with the result the exchange supports: state what the reader can now use and any condition that changes its use; keep the supported part and name the missing input when the exchange must stop with a gap (EXD.4:4)
  anti-patterns: rephrasing the same answer after the reader changes the question; treating "yes" as proof of a needed inference; correcting a reader who understands but rejects the choice; responding to an unsupported AI explanation by making it more fluent; continuing until the reader agrees (EXD.4:8)
RepairWorth (EXD.6, EXD.ExplanationDesign:6):
  fix the receiving question and its criterion: what the message should let this reader recover or do, and the subject criterion
  identify the smallest material change — clarify the question, add a missing ground, or coordinate the expression — and name which of content, expression, preparation, or help changed
  keep the selected claims comparable when comparing forms
  obtain only the evidence that can change the choice: inspect subject correctness and missing claims first; these can justify a repair without a reader trial; preserve the initial response before assistance
  choose the result and stop: retain the incumbent when the candidate adds no worthwhile result; prefer a targeted repair when it supplies a missing relation; state what is retained, why, under which conditions, and what would reopen the choice (EXD.6:4)
  anti-patterns: crediting added grounds to layout alone; crediting an assisted answer to an unassisted message; treating a revised question as a failed answer to the old one; seeking an improvement after both messages are sufficient (EXD.6:8)
HumanAI (EXD.Profiles:3, EXD.ExplanationDesign:7):
  first distinguish subjects: an AI's role in producing text does not make its own operation the thing explained
  a question about why a deployed system produced an output needs evidence about that system, its inputs and operation — not a fluent restatement
  the human can contribute questions, corrections, constraints, preferences
  AI-produced content and claimed causal grounds require qualification for the relevant subject; fluent output, expressed confidence, and a system's own story about its reasoning cannot establish an otherwise missing causal warrant
  if the user asks why a deployed system chose a value and the basis is unavailable, name what is missing and limit the answer; a more polished narrative cannot repair that lack
  distinguish conversational behaviour, immediate objective task performance, confidence, later retention, and decision quality; more co-constructive behaviour is not itself a measure of understanding (Fichtel et al., 2025)
  an AI answering a learner task itself can help inspect a public instruction; it is not an observation of the human learner
  adaptation can make an exchange more relevant while adding turns, reading burden, and opportunities for unsupported content
  useful result: a warranted answer, task-specific repair, or honest subject return — with interpretable interaction evidence
Boundary (EXD.ExplanationDesign:8):
  EXD.2 (worked explanatory example) and EXD.5 (recipient's own explanation) are not integrated: this skill repairs the agent's own output to a reader, not a learning exchange
  Narrativization (NSTD) excluded: evocation, rhythm, or ambiguity declared as the work is not flattened into technical instruction
Source (EXD.ExplanationDesign:9):
  Levenchuk, Anatoly. Explanation Design Principles Framework, FPF Library, release 23 Oct 2026
  github.com/ailev/FPF — file DPFs/EXPLANATION-DESIGN-PRINCIPLES-FRAMEWORK.md (DocID EXD)
  CC BY 4.0 — extracted and abridged, not authored; full framework remains the authority
```