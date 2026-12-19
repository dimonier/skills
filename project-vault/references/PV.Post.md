# PV.Post - Outgoing feedback via a shared post/ channel: write, pull-deliver, receive

> **Trigger:** When feedback, a proposal, or a note arises addressed to another project (its declared `project_id`), including a method-feedback signal from a WRK closure (`PV.WorkRecord` W.4).

```episteme id="PV.Post" context="ProjectVault"
Grounding (FPF):
  builds_on: A.7, C.2.1, C.33, E.11
  coordinates_with: A.15.1

UseThisWhen:
  outgoing feedback, proposal, or note to another project: recipient's declared project_id = the project_id: <kebab-id> line of its root AGENTS.md
  includes a substantive method-feedback signal captured at a WRK closure (PV.WorkRecord W.4)
  record it as one message file in the shared post/ channel, the recipient pulls it into inbox/ in an ordinary inbox pass

Result:
  traceable outgoing feedback, one-way by default: one message per note, pulled by the recipient

Solution:
  channel:
    one shared post/ folder for all projects: no per-project outbox/
  write:
    one .md file in post/ (one file = one message)
    frontmatter: created, addressee (recipient's declared project_id), source_project (sender's own project_id), source_context, status: pending
    message self-contained: proposal + concrete change in the sender's own words, dialog references explanatory only
    note the write in a WRK: file name, addressee, date, channel
    method-feedback signal from a WRK closure (PV.WorkRecord W.4) written the same way
    addressed to the project owning the skill: its declared project_id
      no project in the channel or no project_id: line → owner:<name> with the skill named in subject/body
    it references the WRK id, the rule locus (PatternID/section), and a concrete proposed fix
  delivery:
    pull, not push: recipient moves the addressed message from post/ into its own inbox/ in an ordinary inbox pass (PV.Inbox)
    the sender does not clear anything
    message stays in post/ (status: pending) until the recipient pulls it
    non-local recipient (not connected to shared post/) → keep pending, record the real channel in the WRK until delivery confirmed
  reception:
    for the recipient the pulled message is an ordinary new arrival in inbox/ → standard PV.Inbox procedure
  routingFieldFormat:
    addressee = recipient's project_id: value of the project_id: <kebab-id> line of its root AGENTS.md
    no fallback: root folder name, vault folder name, skill id are not addresses by themselves
    only a declared project_id is an address, even if spelled like a skill id or folder name (this repo: project_id: project-vault)
    owner:<name> with the skill named in subject/body when the recipient is no project or has no project_id: line
      no channel address: pulls nothing, appends no registry line
    sender picks addressee from the address book post/_projects.md by project_id or by the skill the project leads
    recipient not in the registry → owner:<name> with the skill named in subject/body
    match rule: addressee equals the project_id verbatim or as an unambiguous spelling variant (case, spaces, hyphens, punctuation: Project Vault = project-vault)
    in doubt → do not pull, ask the owner or the manager in one line
    optional addressee_vault disambiguates a vault of that same project
    source_project = sender's own declared project_id, same rule and match, non-project sender (owner, personal agent) → owner:<name>
    rule applies to new messages only, messages already in post/ are not rewritten
    source_context = concrete locus (WRK id, date, path, PatternID), never a vague "recent discussion"
  addressBook:
    post/_projects.md = channel registry, a directory, not the source of truth
    one line per project: project_id, what it is about, skill ids it leads (owns the canon of)
    source of truth = declaration in the project's root AGENTS.md (its project_id: line)
    declared project_id → own line appended on an inbox pass when missing
    no project_id: line → appends nothing
    divergence → declaration is right, registry line corrected
    collision (registry line with same project_id, about another project) → no second line, foreign line not overwritten, nothing pulled by that id, owner told in one line
    _-prefixed files and folders in post/ (the registry) are channel infrastructure, not messages, never pulled, copied, or cleared
  discovery:
    post/ has no _index.md for messages, messages have no monotonic ID
    find via ls or grep, e.g. grep -l "^status: pending" post/
    a _-prefixed entry is channel infrastructure, not a message
    sender recognises its own pending emission by source_project = its own project_id (same match rule), never an arrival for the sender
  skillAddressedAndUnmatched:
    addressee matching no project's declared project_id → nobody's arrival, stays in post/ (status: pending)
    a skill id is not an address by itself: pulled only by a project that declared that very string as its project_id, not by one that merely runs the skill
    owner may direct a specific project to take that specific message
    otherwise sender re-addresses it to the recipient's declared project_id (or owner:<name> with the skill named)
  noReplyByDefault:
    when a proposal is processed, no reply is written back and none is offered
    a reply only on explicit sender request or explicit owner direction
    processing result recorded in the recipient's track/entity

Stop:
  message written to post/, pulled by the recipient into inbox/, removed from post/ on the pull
  no "sent" flip by the sender

Checks:
  CC-OB.1: one message = one file in post/ with created/addressee/source_project/source_context/status
  CC-OB.2: no monotonic ID, no _index.md, discovery via ls/grep
  CC-OB.3: pull delivery: recipient moves the message into inbox/, sender never clears post/
  CC-OB.4: pulled message = ordinary PV.Inbox arrival
  CC-OB.5: no reply by default, only on explicit sender request or owner direction
  CC-OB.6: send traced in a WRK: file name, addressee, date, channel
  CC-OB.7: pending until pulled, non-local recipient → pending + real channel in the WRK
  CC-OB.8: addressee = declared project_id of the recipient (project_id: <kebab-id> line of its root AGENTS.md) or owner:<name> with the skill named
    no fallback: folder name, skill id, another project's name, free text are not addresses
    match verbatim or unambiguous spelling variant, in doubt not pulled, owner or manager asked in one line
    source_context = concrete locus (WRK/date/path/PatternID), never "recent discussion"
  CC-OB.9: message self-contained: statement + concrete change in sender's own words
  CC-OB.10: skill id not an address, unmatched addressee stays pending until owner directs a project or sender re-addresses it
  CC-OB.11: registry = directory, source of truth = project_id: line in root AGENTS.md, collision not resolved silently
    declared project_id appends its line on an inbox pass when missing, _-prefixed entries never pulled
  CC-OB.12: source_project = sender's declared project_id or owner:<name>, no free text, new messages only

Antipatterns:
  outgoing feedback left in the chat → write one message file in post/
  monotonic ID or _index.md for post/ → no ID, no index, a transient file
  expecting a dispatcher (push) → pull: recipient fetches messages in its inbox pass
  vague source_context → concrete locus (WRK id, date, path, PatternID)
  non-self-contained message → proposal + concrete change in the sender's own words
  recipient treats it as special → an ordinary inbox arrival
  replying by default or offering a reply → none by default
  a skill id as addressee → recipient's declared project_id, unknown → owner:<name> with the skill named
  a folder name (root or project-vault) as addressee → not addresses, address = declared project_id line, else owner:<name>
  source_project as free text → sender's declared project_id, non-project sender → owner:<name>
  registry as source of truth or a _-prefixed entry taken for a message → declaration in root AGENTS.md is the source of truth
    no project_id: line → appends no line, collision → no second line, no overwrite, pull nothing, tell the owner in one line
    _-prefixed entries are channel infrastructure: never pull, copy, or clear
  root folder name taken as the address → only the declared project_id: line

Continues:
  PV.Inbox (the recipient's pull + reception), PV.WorkRecord (the emitting closure)

Reopen:
  A.7 / C.33 / E.11 / C.2.1 revision
```
