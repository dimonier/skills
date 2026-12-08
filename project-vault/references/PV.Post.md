# PV.Post - Outgoing feedback via a shared post/ channel: write, pull-deliver, receive

> **Trigger:** When feedback, a proposal, or a note arises that is addressed to another system or skill — including a substantive method-feedback signal captured at a WRK closure (`PV.WorkRecord` W.4) — and it must be captured and delivered instead of evaporating after the dialog.

```episteme id="PV.Post" context="ProjectVault"
Grounding (FPF):
  builds_on: A.7, C.2.1, C.33, E.11
  coordinates_with: A.15.1

UseThisWhen:
  recording outgoing feedback or proposals to other systems/skills as one message file in the shared post/ channel, which the recipient pulls into its inbox/ during an ordinary inbox pass — so it is processed as an ordinary inbox arrival

Result:
  traceable, one-way-by-default outgoing feedback delivered through one shared post/ channel: one message per note, pulled by the recipient (no dispatcher), received as an ordinary inbox arrival; a reply is written only on explicit request

Solution:
  write:
    one .md file in post/ (one file = one message) with frontmatter created, addressee, source_project, source_context, status: pending
    the message is self-contained: proposal + concrete change in the sender's own words; dialog references explanatory only
    note the write in a WRK (file name, addressee, date, channel)
    a substantive method-feedback signal from a WRK closure (PV.WorkRecord W.4) is written the same way — one message addressed to the owning skill/author, referencing the WRK id, the rule locus (PatternID/section), and a concrete proposed fix
  delivery:
    pull, not push — the recipient moves the addressed message from post/ into its own inbox/ during an ordinary inbox pass (PV.Inbox) and removes it from post/; the sender does not clear anything
    a message stays in post/ (status: pending) until the recipient pulls it
    non-local recipient (not connected to the shared post/) → keep pending and record the real channel in the WRK until delivery is confirmed
  reception:
    for the recipient the pulled message is an ordinary new arrival in inbox/ — process by the standard PV.Inbox procedure
  routingFieldFormat:
    addressee = kebab-case id of the receiving project (preferred); a skill id when the project runs one skill; owner:<name> only when no project exists; optional addressee_vault disambiguates the target vault
    source_context = a concrete locus (WRK id, date, path, PatternID), never a vague "recent discussion"
  discovery:
    post/ has no _index.md and its messages have no monotonic ID — find via ls or grep (e.g. grep -l "^status: pending" post/)
    the sender recognises its own pending emission by source_project = own project — for the sender it is never an arrival
  noReplyByDefault:
    when a proposal is processed, no reply is written back and no reply is offered; a reply is written only when the sender explicitly asked for one or the owner explicitly directed it

Stop:
  the message is written to post/, pulled by the recipient into its inbox/, and removed from post/ on the pull (no "sent" flip by the sender)

Checks:
  one message = one file in post/ with created/addressee/source_project/source_context/status
  no monotonic ID and no _index.md in post/; discovery via ls/grep
  delivery is pull: recipient moves the message into its inbox/ during an inbox pass; the sender does not clear post/
  the recipient processes the pulled message as an ordinary PV.Inbox arrival
  a reply is not written by default and not offered; only on explicit request from the sender or the owner
  the send is traced: the sender records a WRK (file name, addressee, date, channel)
  transfer integrity: the message stays in post/ (pending) until the recipient pulls it; non-local recipient → pending + real channel in the WRK
  addressee is the id of an existing project/skill in the shared workspace (project id preferred; skill id when the project runs one skill; owner:<name> only when no project exists) — not a free-text description; source_context is a concrete locus (WRK/date/path/PatternID), never "recent discussion"
  the message is self-contained: statement + concrete change in the sender's own words; dialog references explanatory only

Antipatterns:
  outgoing feedback left in the chat (no file) → write one message file in post/
  a monotonic ID or _index.md for post/ → no ID, no index; a transient file
  expecting a dispatcher to deliver (push) → pull: the recipient fetches addressed messages during its inbox pass
  a vague source_context ("recent discussion") → a concrete locus (WRK id, date, path, PatternID)
  a non-self-contained message (relies on the dialog) → state the proposal and the concrete change in the sender's own words
  the recipient treats it as special → it is an ordinary inbox arrival
  replying to a sender by default (or offering a reply) → no reply by default; only on explicit request

Continues:
  PV.Inbox (the recipient's pull + reception), PV.WorkRecord (the emitting closure)

Reopen:
  A.7 / C.33 / E.11 / C.2.1 revision
```
