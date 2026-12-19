# PV.Inbox - Intake: inbox procedure, format preprocessing, routing

> **Trigger:** When the owner asks to "process the inbox", or new sources (transcripts, PDFs, articles, research) appeared in `inbox/`.
> **Skill dependency:** `pdf2md` (PDF → Markdown), `docx` (Word → Markdown).

```episteme id="PV.Inbox" context="ProjectVault"
Grounding (FPF):
  builds_on: C.2.1, E.11
  coordinates_with: A.15.1

UseThisWhen:
  owner asks to "process the inbox", or new sources appear in inbox/: transcripts, PDFs, articles, research
  intake raw sources from inbox/: capture, preprocess, route each to StateUpdate / ExternalResearch / Track
  never analyse a non-Markdown original directly, always via a faithful Markdown conversion

Result:
  inbox/ cleared, every material routed by type, source copy in project-vault/sources/, the pass recorded as a WRK

Solution:
  Preflight:
    before loading the governing patterns: list inbox/, read the address book post/_projects.md, check post/ for messages addressed to this project
    project_id comes only from the project_id: <kebab-id> line of this project's root AGENTS.md
    no fallback: root folder name, vault folder name, skill id are not addresses by themselves
    a declared project_id is an address, even if spelled like a skill id or folder name (this repo: project_id: project-vault)
    no project_id: line → no channel address: no post/ message pulled, no registry line appended → report to the owner in one line
    address book first: registry = directory, source of truth = the declaration in AGENTS.md
    declared project_id → appends its line when missing: project_id, one-two-sentence description, skill ids this project leads
    registry collision: the existing line for this project_id clearly belongs to another project (by description or skills)
      no second line appended, do not overwrite that one, pull nothing by this project_id, report to the owner in one line
    match rule: addressee equals this project's project_id verbatim or as an unambiguous spelling variant (case, spaces, hyphens, punctuation: Project Vault = project-vault)
    nothing else is matched
    doubtful → do not pull, leave the message in post/, ask the owner or the manager in one line
    _-prefixed entries in post/ are channel infrastructure, never pulled, copied, or cleared
    both inbox/ and the matched set empty → report to the owner and stop, do not load the governing patterns for an empty pass
  Request:
    first pull post/ messages addressed to this project's declared project_id (match rule in Preflight) into inbox/
    then process inbox/ files with LPF procedures
    after full processing clear inbox/: delete the channel file for every material type (PDF, transcript, article, post message)
    nothing is lost: content in the target track/entity, source copy in project-vault/sources/
    *.bak files ignored: backup/edit artifacts, not copied to sources/, not routed, removed without substantive processing
  Preprocess:
    non-Markdown source → Markdown before substantive processing
    original saved into sources/ by system move/rename, byte-exact, never read-and-re-write, rename by sense
    analyse only the conversion
    copy carries no changes/additions: no summary/header/provenance in the copy, that lives in frontmatter and WRK
    no system command available → carry content over unchanged (no edits, shortening, reformatting), verify by character count, name any discrepancy in the WRK
    tool priority, any format:
      1) installed skill for the format (pdf2md for .pdf, a Word-document skill for .docx)
      2) a popular tool for the format that is installed
      3) ask the user
    never bind the skill to a specific machine, script path, or program
    .txt incl. Cyrillic → filesystem reader (agent's Read tool), never shell console (Get-Content/redirect), codepage mangles Cyrillic, never transcode a valid UTF-8 file "blindly"
    .pdf → Markdown via installed pdf2md skill or a popular PDF converter, never analyse the original PDF directly
    .docx and other office documents → Markdown, extract embedded media, keep relative references working, original + conversion in sources/, analyse only the conversion
    no tool available or conversion fails → record in the intake result + ask the user
  Route:
    meeting transcript/protocol → StateUpdate
    independent study (Knowy), narrativization, article, talk, tutorial → ExternalResearch, two-way binding (DEC, TRK)
    versionable carrier (repo, package, living docs) → ExternalResearch, captured by reference, not format-converted nor byte-copied
    material with valuable artifacts → a fitting track or a new one (Track)
    post message matching this project's declared project_id → same routing: source copy in sources/, gist into a new or fitting track, then clear
    match only against the declared project_id, a skill id and a folder name are not addresses by themselves
    non-matching or doubtful message stays in post/ untouched: no pull, copy, move, or clear
    addressee = id of a skill this project leads → report to the owner in one line, still do not pull
    message whose source_project is this project's project_id (same match rule) but addressee another's = our own emission, not an arrival: no pull, copy, clear
    *.bak never routed
  RecordIntakeAct:
    record the pass as a WRK
    into the fitting target track when the material landed in (or created) a product track
    service track (PV.Track T.5) only when no track fits (e.g. only atomic entities — DEC — with no operational line)
    never open a track solely to contain the intake WRK, the routed material's track/entity is the target of the pass
    pass that pulled a post/ message → WRK records the match basis: addressee = <value> ↔ project_id = <value>
    WRK also records where project_id comes from: the project_id: line of the root AGENTS.md
    pass that processed no material (empty inbox/, no matching post/ message) is not a WRK: report to the owner and stop

Stop:
  inbox/ empty, each material routed, source copy in sources/, intake pass recorded as a WRK

Checks:
  CC-IB.1: non-Markdown source converted to Markdown first, original never analysed directly
  CC-IB.2: every material routed by type: StateUpdate / ExternalResearch / Track
  CC-IB.3: inbox/ cleared after full processing, channel file deleted for every type
  CC-IB.4: no conversion tool or failed conversion → user asked, failure recorded
  CC-IB.5: *.bak ignored, not copied to sources/, not routed, removed without processing
  CC-IB.6: pass recorded as a WRK in the fitting target track, service track only when none fits
  CC-IB.7: .txt read with a filesystem reader, Cyrillic not transcoded "blindly"
  CC-IB.8: tool priority: installed skill → popular tool → ask the user, no binding to machine, script path, or program
  CC-IB.9: pass reads post/_projects.md first, pulls addressed messages into inbox/ before processing
    no project_id: line → no address, no line appended, nothing pulled, owner told in one line
  CC-IB.10: addressee = declared project_id verbatim or unambiguous spelling variant, skill id and folder name are not addresses
    doubtful or non-matching message not pulled, owner or manager asked in one line
    source_project = own project_id with another addressee → own emission, not pulled
  CC-IB.11: empty pass → report to the owner, not a WRK, not a track
  CC-IB.12: WRK after a pulled post/ message records match basis addressee = <value> ↔ project_id = <value> and the project_id: line of root AGENTS.md
  CC-IB.13: _-prefixed entries in post/ (_projects.md) are channel infrastructure: never pulled, copied, cleared
  CC-IB.14: source_project = sender's declared project_id or owner:<name>, no free text, existing messages not rewritten
  CC-IB.15: registry collision never resolved silently: no second line, no overwrite, nothing pulled, owner told in one line

Antipatterns:
  direct analysis of a non-Markdown source → convert to Markdown first
  skill bound to a script path or program → installed skill → popular tool → ask the user
  material without explicit routing → route the correct procedure
  inbox/ not cleared, incl. a retained post message file → delete it after the source copy
  *.bak processed as standalone material → ignore it
  Cyrillic .txt via console redirection or transcoded "blindly" → filesystem reader
  intake without a WRK, or a track opened just for it → WRK in the fitting target track, service track only when none fits
  own emission treated as an arrival → arrival only by addressee matching project_id
  addressee names the skill this project runs, or vault folder project-vault → not an arrival, not addresses
  doubtful addressee match pulled "just in case" → do not pull, leave in post/, ask in one line
  _projects.md or any _-prefixed entry pulled, copied, cleared → channel infrastructure, never pull it
  second registry line with the same project_id, or foreign line overwritten → no append, no overwrite, pull nothing by that id, report in one line
  root folder name taken as the project_id → only the project_id: <kebab-id> line of root AGENTS.md, no fallback
  source_project as free text (dialog name, agent nickname) → sender's declared project_id, non-project sender → owner:<name>
  WRK or track for an empty pass → report to the owner and stop

Continues:
  PV.StateUpdate / PV.ExternalResearch / PV.Track (route targets), PV.Post (pulled-in post messages)

Reopen:
  E.11 / C.2.1 revision, or a converter (pdf2md) change
```
