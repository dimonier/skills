# PV.Track - Track: mandatory container for productive work, statuses, continuation

> **Trigger:** When a request for productive activity (research, analysis, synthesis, architecture, an artifact) arrives, or a track must be continued, created, or closed.

```episteme id="PV.Track" context="ProjectVault"
Grounding (FPF):
  builds_on: C.22.2, G.5, A.15.1, A.15.2, E.23

UseThisWhen:
  guard productive work in a track: create at cue, advance step-by-step, continue/retire without skipping statuses
  not for a small one-step request (do without a track), not for every card position

Result:
  productive work resumable, auditable inside a track, one current status, advanced only on owner confirmation

Solution:
  T1.RequestArrival:
    productive activity (research, analysis, synthesis, multi-step) vs small one-step request
    small task → do without a track, report
    no track named ("let's continue"): top-5 tracks by modification time:
      Get-ChildItem project-vault\tracks\TRK-*.md | Sort-Object LastWriteTime -Descending | Select-Object -First 5
    review all active tracks (not performed/evaluated/retired) for (deadline YYYY-MM-DD)
    highlight deadline within 3 days of today, overdue included
    show top-3 by freshness + approaching deadline, order: overdue, nearest deadline, fresh
    propose most urgent, await confirmation
    explicit topic → find fitting track: SocratiCode codebase_search or grep -l "<keyword>" project-vault/tracks/TRK-*.md
    one → "Continuing track TRK-NNNN (name), status — X. Moving to Y", await confirmation
    several → show candidates with statuses, propose fitting one
    none → "Creating a new track for [gist of the request]", await confirmation
  T2.TrackCreation:
    new track always starts status: cue
    draft plan in "Next moves" while cue: marked "draft" (intended, not committed)
    = U.WorkPlan intended-work (A.15.2): no Work occurrence asserted, does not advance or skip ladder
    status advances only on owner confirmation, never by the draft's presence
    advancement per fpf-core: cue → problem-card (C.22.2 ProblemCard@Context) → problem-framed → method choice (G.5/A.15) → method-selected → work plan (A.15.2) → work-planned → execution (A.15.1) → performed → evaluation → evaluated
    each transition: announce in chat + brief justification → await confirmation → update
    status changed → vault.py tracks
    batch sanction: explicit owner directive prescribing/delegating content of several consecutive transitions sanctions them all at once
      record in track "Signal": directive quote + covered transitions
      each transition still recorded: status fields + WRK trace
      first transition the directive neither prescribes nor delegates → announce + await confirmation again
    create TRK-NNNN.md from tracks/_template.md, then vault.py tracks
  T3.TrackContinuation:
    continuation: report current → next status + brief justification, await confirmation
    confirmed: update status in frontmatter (inline block: only responsible + blockers), vault.py tracks
    new artifacts (artifacts/) → track "Related entities"
    substantive step with result → WRK (PV.WorkRecord) + line in "Completed moves"
    step closing a PlanItem → remove from "Next moves", never strike through, never [x]
    trace = WRK line in "Completed moves" (PV.WorkRecord W.2 step 8), "Next moves": only remaining PlanItems
    blocker → blocked, into status fields, unblocking → previous active status
  T4.InboxProcessing:
    material with research/valuable artifacts → existing or new track (T.1–T.2)
    transcript/protocol → per StateUpdate, update related DEC
    meeting affecting a track → update status/blockers/next moves
  T5.ServiceTrack:
    repeating maintenance run (PV.Inbox ingestion, vault maintenance) recorded as WRK
    fitting product track → there, else under permanent service track
    created once at vault init (PV.Init), none found → create before recording the WRK
    frontmatter kind: service, permanent while the procedure exists
    starts directly status: in-progress (sanctioned exception to "always from cue"), no ProblemCard@Context (standing procedure, not a problem)
    exempt from "at least one blocker", "Next moves" hold recurring procedure steps
  Lifecycle:
    cue → problem-framed → method-selected → work-planned → in-progress → performed → evaluated
    side: blocked (from any active), deferred (from any active), retired (terminal)
    one current status, frontmatter status: only, inline block: responsible + blockers
    service track (T.5) created directly in-progress, stays there

Stop:
  every track status current: frontmatter status, inline block responsible + blockers
  every transition owner-confirmed and recorded

Checks:
  CC-TR.1: productive work only in a track, small requests without a track
  CC-TR.2: one current status, frontmatter only, inline block responsible + blockers
  CC-TR.3: always from cue, no status skipped (exception — service track, T.5)
  CC-TR.4: at least one blocker (exception — service track, T.5)
  CC-TR.5: tracks never deleted, retired stay in tracks/ with status: retired
  CC-TR.6: every transition announced and confirmed (individually or by owner batch directive, T2), then vault.py tracks
  CC-TR.7: "Next moves" only uncompleted PlanItems, completed one removed, never struck through

Antipatterns:
  work outside a track → create/bind a track first
  skipping statuses → always from cue, step by step
  a track per entity → only an operational line with blockers
  deleting a retired track → leave with status: retired
  several ProblemCards in a track → child track with own ProblemCard
  a track per inbox pass / one-step maintenance act → WRK under the service track (T.5)
  service track forced through cue or given fake blocker → starts in-progress, no own blocker (T.5)
  re-asking transitions an owner directive covers → batch sanction (T2), recorded in "Signal"
  silently passing an uncovered transition → directive covers only what it prescribes/delegates, first uncovered → announce

Continues:
  PV.WorkRecord (steps), PV.Artifact (artifacts), PV.StateUpdate (signals/status from sources)

Reopen:
  C.22.2 / A.15.2 / E.23 revision
```
