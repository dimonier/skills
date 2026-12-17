# PV.StateUpdate - State update from a source: DEC card (open/proposed/accepted) from a transcript, dialogue, or repository working document

> **Trigger:** When a new state source appears — a meeting transcript (Input 1), dialog news without a transcript (Input 2), or a repository working document already reflected in the vault (Input 3) — and the vault must be brought in line.

```episteme id="PV.StateUpdate" context="ProjectVault"
Grounding (FPF):
  builds_on: A.7, A.10, C.32.ADR, E.9

UseThisWhen:
  turning a meeting transcript, a dialogue briefing, or a repository working document already reflected in the vault into a verifiable vault update: capture the source, create/close decision cards (the single state entity), reconcile against the open registry, or retire the working document instead of re-creating its entities
  never by inventing facts absent from the source

Result:
  the vault in line with the source: sources/ capture, DEC cards created/closed with correct status, open registry reconciled, operational signals as tracks, reflected working documents retired

Solution:
  Input1.MeetingTranscript:
    save the source into project-vault/sources/ by moving the file (system move/rename — byte-exact, never read-and-re-write), renaming by sense; unchanged (no summary/header/provenance in the copy — that lives in the frontmatter and the WRK)
    record 2–3 lines of summary ("what the source is about") in the referring entity (the intake WRK / the track's "Signal"), never in the source copy
    open-card registry: find open cards via grep -l "^status: open" project-vault/decisions/*.md (and ^status: proposed), read the relevant ones; a signal on an open card (closes/partially answers/contradicts) → write it into the card (status/note + sources → capture); a negative outcome ("no signals") is not recorded
    key positions → create/update project-vault/decisions/DEC-NNNN.md from project-vault/decisions/_template.md; card sources → the capture, under the card rules (below)
  Input2.DialogNews(noTranscript):
    the source is fixed in the entity: a signal/problem/directive → a track (or a card) with a "Signal" section (direct quote + date + provenance)
    key positions → create/update a card with sources → the dialog (frontmatter: source_kind: user_dialogue, evidence_captured_at)
    signals to open cards → write them into the cards (no separate reconciliation record)
  Input3.RepoWorkingDoc:
    a working document at the repo root (e.g. PLAN.md) whose decisions are already codenified in the vault is not re-captured as new entities — it is retired:
      save the raw text as a capture into project-vault/sources/ by moving the file (system move/rename — byte-exact, never read-and-re-write), renaming by sense; unchanged (2–3 line summary goes to the referring entity — the intake WRK / the track, not into the capture)
      point the entities' sources / references citing the working document to the capture instead
      move still-live operational parts (procedures/commands) to AGENTS.md or a fitting artifact; do not create duplicate DEC/TRK
      remove the duplicate from the repo root (the capture in sources/ is now the canonical copy)
  CardRules:
    no architectural-only gate: a card for any bounded state position with a long-lived consequence (decision or open position — question/risk/contradiction), the difference is status
    horizon filter (transient positions): a one-off/weekly event-bound position that goes stale within ~a week → not a standalone card; file as context in the referring entity (track/WRK) or a signal in the long-term card ("Related entities"/"External signals"); check "will this still be relevant in a month/quarter?"
    fill all template sections; do not invent what is absent — write "not discussed"/"unknown"/"not applicable"
    status: open (default, no candidate) | proposed (candidate, not approved) | accepted (explicitly approved) | superseded | retired
    decision_type (adr | org | strategy | scope | process | procurement | product) and characteristic (only decision_type: adr) — filled at creation, even for an open card
    decision_owner — appears at proposed (a specific person); decision_date + supersedes — filled together at the move to accepted (before that, the replacement link is described in words in "Revision history")
    placeholder vs superseding card: a card opened for an unformed position (status: open) is worked in place — fill the same card (open → proposed/accepted); a new card with supersedes only when an already-formed position (proposed/accepted) is replaced
    "Considered options" ≥ 2 → fill "Option comparison"; one option → "single option"; a contradiction is laid out here (two incompatible positions, one card)
    always fill "Revisit conditions" (revisit_by or an open-ended note)
    body attribution: never personal names/surnames, never "the owner" (ambiguous) — attribute by role or situation (e.g. "architect", "decided at the review"); a specific person only in frontmatter decision_owner, never the body
    source value vs decision (contradiction check): a value/position named in the source is a source assertion, not a meeting decision — before writing it into a card, check it against already-fixed positions on that line (open/proposed/accepted); on a divergence do not overwrite or inherit silently: both positions stay on the one card (or in "External signals") with a revisit flag, the new value non-canonical until resolved; mark in the card what is a decision vs a source fact; resolution order: significance/provenance (primary vs retelling), role/authority of the participant, groundedness/precision, currency — never by freshness/meeting status/"loudness"; until resolved — a revisit flag, after — edit in place with a "Revision history" entry
  InsufficientInput:
    transcript not enough for a meaningful update → a minimal summary in the referring entity (track/WRK) and stop
    decision mentioned but not explicitly approved → status: proposed + "pending owner confirmation"
    position suspected but not asserted → status: open + "requires clarification"
    opinion/preference, not a position → no card; if needed, context in the referring entity (track/WRK)
    dialog contradicts an existing accepted → a note on the card + a revisit_by flag; applies not only to a whole card but to a single value inside a card of any status — a diverging value is flagged, not silently inherited/overwritten
  CommonSteps (after Input 1, 2, or 3):
    card creation/closure — file created; closed ones (superseded/retired) stay in place with status (no archive/)
    new external blockers → a card status: open (risk position), only for a strategic/long-lived one; transient → context or a signal; if it spans several entities → also a track status: blocked
    new regulatory/architectural constraints → a DEC card (constraint position; status open/proposed, decision_type per nature); no separate constraints file
    track maintenance — a new operational signal → project-vault/tracks/TRK-NNNN.md with status: cue (template tracks/_template.md), then python <skill>/scripts/vault.py tracks; a status change → update frontmatter (responsible/blockers — inline fields), then vault.py tracks; closed → status: retired (stays in tracks/), then vault.py tracks; unblocked → previous active status, then vault.py tracks
    lifecycle: cue → problem-framed → method-selected → work-planned → in-progress → performed → evaluated; side: blocked, deferred, retired (terminal); do not create a track for every card — only for operational lines with blockers spanning several entities
    assignments to the repo owner (only one directly expressed, by name, without invention): read project-vault/tracks/_index.md, pick the fitting track by topic, write the assignment as a new numbered item in "Next moves"; with a deadline → (deadline YYYY-MM-DD), overdue → (deadline YYYY-MM-DD, overdue); "Next step" (singular) already taken → turn into "Next moves" (plural); never a new track for a personal assignment; no fitting track → record in the intake WRK + flag the owner
    discrepancy resolution one by one: when a list of discrepancies/ambiguities/contradictions accumulates (against fixed positions, the code, or the current state) — resolve in order, one at a time: compose the list; per item a compact context in the F.19 + agent-clarity style (source position; code/current-state position; consequence; 2–3 options); decision at the review → edit the card → record in "Revision history" → next; do not move on until the current one is fully closed; this is an order of work, not a decision for the owner — the choice always remains the owner's

Stop:
  every source-derived position is a card with correct status (accepted only on explicit approval); the open registry is reconciled; reflected working documents are retired; no invented fact

Checks:
  every new claim references its source (capture/dialog)
  accepted only on explicit approval; formed-but-unapproved → proposed; unformed open → open
  two incompatible formulations → one card (the two positions under "Considered options"), not a separate kind
  a card for any bounded state position (decision/question/risk/contradiction); no "architectural choice only" gate
  card body may carry only the card's own ID, web-URLs, IDs of other DEC cards (DEC-NNNN), and requirement IDs (req-/us-/uc-); forbidden in the body — a source path (→ frontmatter sources), a TRK/WRK ID (→ references / related_decisions), and a pattern/framework ID (FPF/DPF: C.*, A.*, ME.*, PV.*) described verbally, never by its ID — applies to "External signals" and "Revision history" too; a signal's text holds only a verbal source name
  after creating or updating a DEC card → run python <skill>/scripts/vault.py check (agent: run_python_script(skill='project-vault', path='scripts/vault.py', args=['check', '--path', '<project-vault>'])); its body scan always reports every forbidden body reference (including legacy cards) — no silent tolerance; per flagged card the owner decides remove-or-keep, the choice explicit; resolve by fixing the card (path/TRK/WRK to frontmatter, pattern verbal), never by silencing the check
  a value from the source does not contradict a fixed position, or the contradiction is raised on the card with a revisit flag; no silent overwrite
  a decision change = edit the card + "Revision history", not a duplicate
  a repository working document already reflected in the vault is retired via Input 3 (capture → repoint references → move operational parts → remove the duplicate), not re-captured as new entities
  a card opened for an unformed position (status: open) is filled in place (open → proposed/accepted, recorded in "Revision history"), not replaced by a new card with supersedes; a new card with supersedes only when a formed position (proposed/accepted) is replaced
  supersedes and decision_date are filled together at the move to accepted; before that the replacement link is described in words in "Revision history"
  a card only for a strategic/long-lived position; a weekly/one-off one → context in the referring entity (track/WRK) or a signal, not a standalone card
  card body contains no personal names/surnames and no "owner"-style attribution; a specific person only in frontmatter decision_owner

Antipatterns:
  accepted without explicit approval → proposed + "pending owner confirmation"
  a card for editorial/summary content → context in the referring entity (track/WRK); no card
  duplicate card on a decision change → edit the same card + "Revision history"
  a new card with supersedes for a card that holds only an unformed position (open) → work the position in the same card; move open → proposed/accepted
  supersedes/decision_date filled on a proposed card → fill both at the move to accepted; describe the link in words before that
  a source path or TRK/WRK ID in the card body (incl. "External signals"/"Revision history") → verbal source name in text; path → frontmatter sources; TRK/WRK → references/related_decisions (DEC and req-/us-/uc- IDs are allowed in the body)
  skipping vault.py check after a card creation/update, or "silencing" a body warning → run the check every time; the scan always reports — fix the card or record the explicit keep, not silence
  an inline pattern/framework ID in the card body (e.g. ME.3, C.*) → describe the pattern verbally, never by its ID
  a standalone card for a one-off/weekly event → context in the referring entity (track/WRK) or a signal in a long-term card
  a personal name or "owner" attribution in the body → attribute by role/situation; person to frontmatter decision_owner
  a number/term from a transcript carried into the card as a decision without provenance check and without comparing to the already-fixed position → check the value against fixed positions; flag the divergence, never overwrite silently

Continues:
  PV.VaultSchema (schema/fields), PV.Track (operational signals), PV.WorkRecord (record the update)

Reopen:
  C.32.ADR / E.9 / A.10 revision
```