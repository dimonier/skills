# PV.Inbox - Intake: inbox procedure, format preprocessing, routing

> **Trigger:** When the owner asks to "process the inbox" (or similar), or when new sources (transcripts, PDFs, articles, research) have appeared in `inbox/`.
> **Skill dependency:** `pdf2md` (PDF → Markdown), `docx` (Word → Markdown).

```episteme id="PV.Inbox" context="ProjectVault"
Grounding (FPF):
  builds_on: C.2.1, E.11
  coordinates_with: A.15.1

UseThisWhen:
  intaking raw sources from inbox/: capture, preprocess, route each to StateUpdate / ExternalResearch / Track
  never by analysing a non-Markdown original directly — always via a faithful Markdown conversion

Result:
  inbox/ processed and cleared; every material routed by type; a source copy in project-vault/sources/; the pass recorded as a WRK

Solution:
  Preflight:
    before loading the governing patterns: list inbox/ and check post/ for a message whose addressee names this project; both empty → report to the owner and stop (do not load the governing patterns for an empty pass)
  Request:
    first pull post/ messages whose addressee names this project into inbox/ (each becomes an ordinary inbox arrival), then process files in inbox/ with LPF procedures; after full processing clear inbox/ (delete the channel file) — for every material type (PDF, transcript, article, post message)
    nothing is lost: content lives in the target track/entity, source copy in project-vault/sources/
    *.bak files ignored — backup/edit artifacts, not copied to sources/, not routed, removed without substantive processing
  Preprocess:
    non-Markdown source → convert to Markdown before substantive processing; save the original into sources/ by moving the file (system move/rename — byte-exact, never read-and-re-write), renaming by sense; analyse only the conversion; the copy carries no changes/additions (no summary/header/provenance in the copy — that lives in the frontmatter and the WRK); where no system command is available, carry the content over unchanged (no edits, shortening, or reformatting) and verify by character count, naming any discrepancy in the WRK
    tool priority (any format): 1) installed skill for the format (e.g. pdf2md for .pdf, a Word-document skill for .docx) → 2) a popular tool for the format that is installed → 3) ask the user; never bind the skill to a specific machine, script path, or program
    .txt (incl. Cyrillic) → read with a filesystem reader (the agent's Read tool); never shell console (Get-Content/redirect) — the console codepage mangles Cyrillic; never transcode a valid UTF-8 file "blindly"
    .pdf → convert to Markdown via the installed pdf2md skill (or a popular PDF converter); never analyse the original PDF directly
    .docx (and other office documents) → convert to Markdown; extract embedded media and keep relative references working; keep original + conversion in sources/; analyse only the conversion
    no tool available or conversion fails → record this in the intake result and ask the user
  Route:
    meeting transcript/protocol → StateUpdate
    independent study (Knowy) / narrativization / article / talk / tutorial / versionable carrier (repo/package/living docs) → ExternalResearch with two-way binding (versionable carrier — captured by reference, not format-converted nor byte-copied)
    material with valuable artifacts → file into a fitting track or create one (Track)
    post message whose addressee names this project → same routing: source copy in sources/, gist into a new or fitting track, then clear; a message whose source_project is this project but addressee names another is our own emission — not an arrival: do not pull/copy/clear
    *.bak never routed
  RecordIntakeAct:
    record the pass as a WRK — into the fitting target track
    service track (PV.Track T.5) only when no track fits (e.g. the material produced only atomic entities — DEC — with no operational line)
    never open a track solely to contain the intake WRK itself
    a pass that processed no material (empty inbox/, no addressed post/ message) is not a WRK: report to the owner and stop — no WRK, no track

Stop:
  inbox/ empty; each material routed + source copy in sources/; the intake pass recorded as a WRK

Checks:
  non-Markdown source converted to Markdown before processing; original never analysed directly
  every material routed by type (StateUpdate / ExternalResearch / Track)
  inbox/ cleared after full processing for every type; nothing lost
  no conversion tool available or conversion fails → ask the user; failure recorded
  *.bak files ignored (not copied/routed, removed without substantive processing)
  intake pass recorded as a WRK in the fitting target track; service track only when no track fits (PV.Track T.5)
  an inbox pass first pulls addressed post/ messages into inbox/ before processing
  an addressed post/ message is one whose addressee names this project; a message whose source_project is this project but addressee names another is our own emission — not pulled/copied/cleared
  an empty pass (no inbox material, no addressed post/ message) produces a report to the owner, not a WRK and not a track
  .txt read with a filesystem reader, never a shell console; Cyrillic never transcoded "blindly"
  conversion tool chosen by priority — installed skill → popular tool → ask the user; the skill is not bound to a specific machine, script path, or program

Antipatterns:
  direct analysis of a non-Markdown source without conversion → convert to Markdown first, then process the .md
  binding the skill to a specific script path or program → choose by priority (installed skill → popular tool → ask the user); never hard-code a machine-specific script or program
  material without explicit routing → determine the type, route the correct procedure
  inbox/ not cleared (incl. a retained post message file) → source copy in sources/, then delete the inbox file
  *.bak processed as standalone material → ignore (backup/edit artifact, not a source)
  Cyrillic .txt via console redirection / transcoded "blindly" → filesystem reader, never transcode valid UTF-8
  intake without a WRK, or a track opened just for it → WRK in the fitting target track; service track only when none fits
  our own post/ emission treated as an arrival (matched by source_project) → arrival is by addressee; our own emission stays in post/ until the addressee pulls it
  a WRK or a track created for an empty pass → report to the owner and stop — no WRK, no track

Continues:
  PV.StateUpdate / PV.ExternalResearch / PV.Track (route targets); PV.Post (the pulled-in post messages)

Reopen:
  E.11 / C.2.1 revision, or a converter (pdf2md) change
```