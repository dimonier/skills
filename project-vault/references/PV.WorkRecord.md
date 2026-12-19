# PV.WorkRecord - Work record (WRK): atomic capture of a substantive track step

> **Trigger:** When a substantive step with a new result (artifact, decision, analysis, structural change) is completed inside a track.

```episteme id="PV.WorkRecord" context="ProjectVault"
Grounding (FPF):
  builds_on: A.7, A.15.1, A.15.2, E.23, G.11

UseThisWhen:
  record each completed substantive step in a track as an atomic WRK (U.Work, A.15.1), traceable via discovery tools
  not for reconnaissance, small admin actions, obvious error fixes

Result:
  atomic work/WRK-*.md marking the step, a "Completed moves" line, regenerated indexes, on a signal a post message

Solution:
  W1.WhenToCreate:
    substantive step with a new result (artifact via PV.Artifact, decision, analysis, structural vault change) completed inside a track
    traceable via grep / SocratiCode / generated work/_index.md
    performed_under = container: fitting product track, or service track for a maintenance run fitting no product track (PV.Track T.5)
    not for: item 0 in "Next moves" (reconnaissance, freshness check), small admin actions, obvious error fixes (typos, formatting)
  W2.CreatingAWRK:
    hhmmss = completion moment
    retroactive, exact moment unrecoverable → most probable time, best estimate from evidence
      agree with the owner when available, use it
      no placeholder (00:00:00), no separate field, recorded as-is
    create project-vault/work/WRK-YYYY-MM-DD-hhmmss.md from work/_template.md
    frontmatter: id, completed (YYYY-MM-DD hh:mm:ss), performer, performed_under, plan_item_ref, enacted_method, input_refs, output_refs, status
      plan_item_ref — number of the completed "Next moves" item, optional for thin form
      enacted_method — applied FPF pattern(s), comma-separated
      input_refs — incoming entities, optional for thin form
      output_refs — created/changed entities
      status: performed | partial | probe (reconnaissance) | rework-needed | capture-pending (material routed, source copy not yet captured/verified)
    body: 1–3 paragraphs about the work done, not duplicating the output artifact
    run the method-feedback pass at closure (W.4) before finalizing
      substantive signal → post/, else omit the section
    add a "Completed moves" line: [[WRK-YYYY-MM-DD-hhmmss]] — FPF-pattern: the gist
    regenerate indexes: skill CLI, command all
      agent: run_python_script(skill='project-vault', path='scripts/vault.py', args=['all', '--path', '<project-vault>'])
      human: python <skill>/scripts/vault.py all (updates work/_index.md and tracks/_index.md)
      then same invocation, command verify (exit 1 if an index is stale)
      work touches vault tooling → record vault.py --version in the WRK body
      never edit these files by hand
    step closes a PlanItem → remove it from "Next moves" (renumber if needed), never strike through, never [x]
      WRK recorded in "Completed moves"
      partial → leave with a clarification
    new entities (DEC/TRK) → no separate index (grep/SocratiCode find them)
    a new track → vault.py tracks
  W3.TrackResumption:
    reading order on return: ProblemCard@Context (problem side, context, scope cut) → "Next moves" (remaining PlanItems) → "Completed moves" (WRKs, open the atomic file if needed)
      then item 0 in "Next moves" (resumption actions, if present)
  W4.MethodFeedbackAtClosure (optional pass):
    private projection of the improvement loop (E.23) + refresh telemetry (G.11) at WRK closure: skill-gap signal not lost
    recall "rethink events":
      decision revisited ≥2 times
      skill rule that proved ambiguous
      first version corrected after checking the source (fpf-core/DPF)
      owner clarification that removed an ambiguity
    emit only if ≥1 threshold holds (light, no token counters):
      closes a gap in the skill (missing rule) or corrects a wrong rule — not a one-off fact of the case
      a clearer/more precise rule would cut decision time, error rate, or reasoning length on the next pass
      the same "rethink" recurred ≥2 times across different cases
    do not emit: situational trivia (typos, cosmetics, one-off puzzlement), anything not changing speed/accuracy/reasoning cost
    substantive signal → one message file into post/ (PV.Post): WRK id, rule locus (PatternID/section), essence, proposed fix
      never emit, on the owner's behalf, a decision requiring the owner's choice — list the options
    no signal → "Method feedback" section absent ("no gaps found"), an absent section is a result, not an omission

Stop:
  step recorded as an atomic WRK with full frontmatter, a "Completed moves" line, regenerated indexes, on a signal a filled "Method feedback" section

Checks:
  CC-WR.1: WRK only for a substantive step with a result, not trifles/reconnaissance
  CC-WR.2: atomic file, full frontmatter
  CC-WR.3: body 1–3 paragraphs, not duplicating the artifact, optional "Method feedback" block
  CC-WR.4: "Completed moves" line added, indexes regenerated by vault.py all
  CC-WR.5: closed PlanItem removed from "Next moves"
  CC-WR.6: method-feedback pass (W.4) ran at closure, signal → post/, else section absent
  CC-WR.7: retroactive WRK completion time assumed, never fabricated or placeholder

Antipatterns:
  a WRK for reconnaissance/a typo → do not create
  WRK body = a copy of the artifact → 1–3 paragraphs about the work
  indexes edited by hand → only vault.py all
  PlanItem struck through instead of removed → remove it, the WRK records it
  method feedback as a mandatory ritual → only at closure, only when the threshold fires
  signal emitted on the owner's behalf → list options, do not decide
  fabricated or placeholder completion time → most probable time, agreed with the owner when available

Continues:
  PV.Track (container), PV.Post (method-feedback emission), PV.Artifact (recorded output)

Reopen:
  A.15.1 / A.7 / E.23 / G.11 revision
```
