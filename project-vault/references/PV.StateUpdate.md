# PV.StateUpdate - State update from a source: DEC card from transcript, dialogue, or working document

> **Trigger:** When a new state source appears: meeting transcript (Input 1), dialog news (Input 2), or a working document already reflected in the vault (Input 3).

```episteme id="PV.StateUpdate" context="ProjectVault"
Grounding (FPF):
  builds_on: A.7, A.10, C.32.ADR, E.9

UseThisWhen:
  state source: meeting transcript (Input 1) | dialog news w/o transcript (Input 2) | repo working doc already in vault (Input 3)
  bring vault in line: capture source, create/close DEC cards (single state entity)
  reconcile open-card registry, retire a reflected working doc, do not re-create its entities
  never invent facts absent from the source

Result:
  vault in line with source: sources/ capture, DEC cards created/closed, correct status, open-card registry reconciled

Solution:
  Input1.MeetingTranscript:
    source → project-vault/sources/ by system move/rename, byte-exact, never read-and-re-write
    rename by sense, copy unchanged: no summary/header/provenance inside (that is in frontmatter + WRK)
    2–3 lines "what the source is about" → referring entity (intake WRK / track "Signal"), never the source copy
    open-card registry: grep -l "^status: open" project-vault/decisions/*.md, and ^status: proposed
    read the relevant cards
    open-card signal (closes / partially answers / contradicts) → card status/note + sources → capture
    "no signals" not recorded
    key positions (decision-to-be, question, risk, contradiction) → project-vault/decisions/DEC-NNNN.md
    template project-vault/decisions/_template.md, card sources → the capture
  Input2.DialogNews:
    no transcript
    source fixed in the entity: signal/problem/directive → track or card "Signal" section: direct quote + date + provenance
    key positions → card created/updated, sources → the dialog
    frontmatter: source_kind: user_dialogue, evidence_captured_at
    signals to open cards → write into the cards, no separate reconciliation record
  Input3.RepoWorkingDoc:
    working doc at repo root (e.g. PLAN.md), decisions already codenified in the vault → retire, do not re-capture
    capture: same byte-exact move/rename as Input1 → project-vault/sources/, by sense, unchanged
    2–3 line summary → referring entity (intake WRK / track), not the capture
    repoint sources/references citing the working doc → the capture
    still-live operational parts (procedures/commands) → AGENTS.md or a fitting artifact
    no duplicate DEC/TRK: remove the duplicate from repo root, sources/ capture is the canonical copy
  CardRules:
    no architectural-only gate: card for any bounded state position with a long-lived consequence
    positions: decision, question, risk, contradiction, difference = status
    horizon filter: one-off/weekly event-bound position, stale in ~a week → no standalone card
    instead: context in the referring entity (track/WRK) or a signal in the long-term card ("Related entities"/"External signals")
    fill all template sections, absent fact → "not discussed" / "unknown" / "not applicable", never invent
    status: open (default, no candidate) | proposed (candidate, not approved) | accepted (explicitly approved) | superseded | retired
    decision_type: adr | org | strategy | scope | process | procurement | product
    characteristic — only decision_type: adr
    decision_type + characteristic filled at creation, even for an open card
    decision_owner — appears at proposed (a specific person)
    decision_date + supersedes — together at the move to accepted
    before that: replacement link in words in "Revision history"
    unformed position (open) → work in place: fill the same card (options, comparison, solution), move open → proposed/accepted
    new card with supersedes only when an already-formed position (proposed/accepted) is replaced
    "Considered options" ≥ 2 → fill "Option comparison", one option → "single option"
    contradiction → laid out here: two incompatible positions, one card
    always fill "Revisit conditions": revisit_by or open-ended note
    body attribution: no personal names/surnames, never "the owner" (ambiguous), role or situation instead: "architect", "decided at the review"
    a specific person only in frontmatter decision_owner, never in the body
    source value vs decision: a source-named value/position is a source assertion, not a meeting decision
    check it against already-fixed positions on that line (open/proposed/accepted)
    divergence → no overwrite, no silent inheritance
    both positions stay on the one card (or "External signals") + revisit flag
    new value non-canonical until resolved
    mark in the card: decision vs source fact
    resolution order: significance/provenance (primary vs retelling), participant role/authority, groundedness/precision, currency
    never by freshness, meeting status, or "loudness"
    until resolved → revisit flag, after → edit in place + "Revision history" entry
  InsufficientInput:
    transcript not enough for a meaningful update → minimal summary in the referring entity (track/WRK), stop
    decision mentioned, not explicitly approved → status: proposed + "pending owner confirmation"
    position suspected, not asserted → status: open + "requires clarification"
    opinion/preference, not a position → no card, context in the referring entity (track/WRK) if needed
    dialog contradicts an existing accepted → note on the card + revisit_by flag
    applies to a whole card and to a single value inside a card of any status
    diverging value is flagged, not silently inherited or overwritten
  CommonSteps:
    after Input 1, 2, or 3
    card creation/closure: file created, closed (superseded/retired) stay in place with status, no archive/
    new external blocker → card status: open, risk position, strategic/long-lived only (a month/quarter)
    transient blocker → context in the referring entity (track/WRK) or a signal in a long-term card
    blocker spanning several entities → also a track with status: blocked
    new regulatory/architectural constraint → DEC card: constraint position, status open/proposed, decision_type per nature
    no separate constraints file
    track maintenance:
      every change ends with python <skill>/scripts/vault.py tracks
      new operational signal → project-vault/tracks/TRK-NNNN.md, status: cue, template tracks/_template.md
      status change → frontmatter status field, responsible/blockers = track inline fields
      track closed → status: retired, stays in tracks/
      track unblocked → previous active status
      lifecycle: cue → problem-framed → method-selected → work-planned → in-progress → performed → evaluated
      side: blocked, deferred, retired (terminal)
      no track per card: only operational lines with blockers spanning several related entities
    assignments to the repo owner (only one directly expressed, by name, no invention):
      read project-vault/tracks/_index.md, pick the most fitting track by topic
      assignment = new numbered item in "Next moves"
      deadline → (deadline YYYY-MM-DD), overdue → (deadline YYYY-MM-DD, overdue)
      "Next step" (singular) already taken → "Next moves": previous step first, new assignment second
      never a new track for a personal assignment, always an existing one
      no fitting track → record in the intake WRK, flag the owner
    discrepancy resolution one by one:
      trigger: accumulated list of discrepancies/ambiguities/contradictions vs fixed positions, the code, or the current state
      compose the list, resolve in order, one at a time
      per item: compact context in F.19 + agent-clarity style: source position, code/current-state position, consequence, 2–3 options
      decision at the review → edit the card → "Revision history" → next
      do not move on until the current item is fully closed
      an order of work, not a decision for the owner, the choice stays the owner's

Stop:
  every source-derived position is a card with correct status, accepted only on explicit approval
  open-card registry reconciled, reflected working docs retired, no invented fact

Checks:
  CC-SU.1: every new claim cites its source
  CC-SU.2: accepted only on explicit source approval (formed-unapproved → proposed, unformed → open)
  CC-SU.3: incompatible formulations → one card, both in "Considered options"
  CC-SU.4: no "architectural choice only" gate
  CC-SU.5: body allows own card ID, web-URLs, DEC-NNNN, req-/us-/uc- IDs only
    body-forbidden in all sections incl. "External signals", "Revision history":
      source path → frontmatter sources
      TRK/WRK ID → references / related_decisions
      pattern/framework ID (C.*, A.*, ME.*, PV.*) → verbal only
      signal text → verbal source name
  CC-SU.6: decision change = edit the card + "Revision history"
  CC-SU.7: card only for strategic/long-lived position
  CC-SU.8: body: no names/surnames, no "owner" attribution
  CC-SU.9: Input 3 retires a reflected working doc
  CC-SU.10: open position worked in place, then proposed/accepted
    supersedes only for an already-formed position
  CC-SU.11: supersedes + decision_date together at accepted
  CC-SU.12: after each DEC create/update run python <skill>/scripts/vault.py check
    agent: run_python_script(skill='project-vault', path='scripts/vault.py', args=['check', '--path', '<project-vault>'])
    scan reports every forbidden reference (CC-SU.5), legacy cards included, no silent tolerance
    owner decides remove-or-keep per flagged card explicitly, fix the card, never silence the check
  CC-SU.13: source value vs fixed position → contradiction on the card + revisit flag

Antipatterns:
  accepted without explicit approval → proposed
  editorial/summary content as card → context in the referring entity (track/WRK)
  duplicate card on a decision change → edit the same card
  supersedes card for an open position → work in place
  supersedes/decision_date on a proposed card → fill both at accepted
  source path / TRK/WRK ID in the body → verbal source name, sources in frontmatter, references/related_decisions
  update without vault.py check, silenced warning → check every time, fix the card or record the keep
  inline pattern/framework ID in the body → describe verbally
  standalone card for a one-off/weekly event → context or signal in a long-term card
  personal name or "owner" in the body → role/situation, person → frontmatter decision_owner
  transcript term as decision, no provenance check → compare with fixed positions, flag

Continues:
  PV.VaultSchema (schema/fields), PV.Track (operational signals), PV.WorkRecord (record the update)

Reopen:
  C.32.ADR / E.9 / A.10 revision
```
