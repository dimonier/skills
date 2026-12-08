## ECPF.7 - Reconstruction from Episteme Notation to Prose

> **Trigger:** When a compact episteme block (```episteme id="..." context="..."``` code fence) must be reconstructed into prose, and the result must recover the source's claims without leaking FPF-computed metadata or FPF-internal terminology.

```episteme id="ECPF.7" context="EpistemeCompaction"
Grounding (FPF):
  builds_on: A.6.3.RT, A.6.3.CR, A.6.3.CSC, A.6.3.NAR
  coordinates_with: E.17.EFP
UseThisWhen:
  a compact episteme block must be reconstructed into prose — the reverse direction of ECPF.2 — and the reconstruction must recover the source's claims and, where the source is narrative, its form, without leaking FPF-computed metadata or FPF-internal terminology into the prose
  first useful move: apply the reconstruction rules — reverse render (A.6.3.RT) with A.6.3.CR discipline applied only to sourceClaims; omit all fpfMetadata; translate FPF-internal terms back to plain domain language; restore connected narrative form via A.6.3.NAR / [style]
  not when the task is forward compaction only (use ECPF.2) or when no notation is involved (use the upstream NSTD patterns for general prose rendering)
Result:
  an idempotent round-trip — reconstructed prose indistinguishable in form from fresh original text, and re-compaction reproduces the same sourceClaims and fpfMetadata
  ReconstructionFromNotationToProse@Context — the reverse render mapping a compact episteme (typed-slot notation) back into source-genre prose
Solution:
  ReverseRender:
   apply A.6.3.RT (notation → prose) with A.6.3.CR conservative discipline applied only to sourceClaims; fpfMetadata is omitted entirely
   the type of transformation is RT (a representation-scheme change, not same-regime rewording); CR is the fidelity discipline layered on top of it, not the transformation type
  Rule1 SourceClaimsOnly:
   reconstructed prose carries only sourceClaims; fpfMetadata is omitted
   the prose MUST NOT contain: F_eff, R_eff, G_eff, R_raw values; Quintet invariant names or assessments; emergence descriptions (MHT, etc.); Assurance blocks; aggregation formulas; graph dependency descriptions; cutset names; SCR references that were computed rather than sourced
  Rule2 TermTranslation (FPF-internal terms → plain domain language):
   U.MethodDescription(X) → "X", "description of X", "X as a method" — no U. prefix
   U.Work, U.Method → "work", "method", "execution" — no U. prefix
   Tᴰ / Tᴿ → omit entirely unless an equivalent domain concept exists ("design", "execution")
   [confidence: high/medium/low] → omit; if needed, use ordinary qualifiers ("likely", "confirmed") — never bracket form
   [src: scr://...] → omit; source tracking is FPF-internal
   [pending] → omit; do not render "unverified" or "pending evidence" in prose
   ComponentOf, ConstituentOf, PortionOf, PhaseOf → "part of", "belongs to", or restructure the sentence — no mereological term
   PhaseOf → "during", "at time", or restructure the sentence
   PortionOf → "part of", "amount of"
   Γ_epist, Γ_sys, etc. → never appear in prose
   valid_until: null, ED: 0, Evidence block content → never appear in prose — Evidence is fpfMetadata
  Rule3 FormRestoration (A.6.3.NAR):
   reconstruction MUST be connected narrative in the genre and voice of the source (a tale reads as a tale, a diagnostic as a diagnostic), not a labelled dump of Episteme sections
   section labels (Setup:, Encounters:) dissolve into narrative flow; no headings
   pattern-compressed claims (pattern: Predator threatens → sings → rolls away) re-expand — each encounter as its own passage
   generalized repetition (each encounter extends escaped-from list by one) actually lists the growing sequence per encounter
   factored hoists (FACTORING, ECPF.2) re-expand the same way: re-attach the parent line to each sub-claim, restoring each full original proposition
   section names of the Episteme are scaffolding, not prose headings; do NOT emit them as titles/labels
  Rule4 StyleConsumption:
   if [style] is present, the reconstruction MUST adopt its genre, register, voice, and devices, and reproduce any signature verbatim
   [style] is read as a form instruction (the one [bracketed] section consumed-not-dropped); its lines never appear as labelled claims
   all other [bracketed] sections remain omitted
  Rule5 SourceReturn:
   reconstruction is classified as SourcePinnedExplanation (E.17.EFP) with bounded use = orientation only
   operative claims return to the FPF form or the original source, never to the reconstruction (E.17:5.1c)
Checks:
  CC-ECPF7.1 source-claims only — reconstructed prose contains only sourceClaims; no fpfMetadata content (F_eff, R_eff, Quintet, emergence, Assurance, cutset)
  CC-ECPF7.2 terms translated — no U.*, Tᴰ/Tᴿ, [confidence], [src], [pending], Γ_*, or mereological terms remain in prose
  CC-ECPF7.3 scaffolding dissolved — Episteme section names are not emitted as headings or labels
  CC-ECPF7.4 pattern re-expanded — pattern-compressed repetition re-expanded into concrete instances; factored hoists re-attach the parent to each tail
  CC-ECPF7.5 connected narrative — reconstruction reads as connected prose in the source's genre/voice, not a labelled dump
  CC-ECPF7.6 [style] consumed — if [style] present, its genre/register/voice/devices are adopted and signature reproduced verbatim
  CC-ECPF7.7 source-return stated — reconstruction is classified SourcePinnedExplanation (orientation only)
Antipatterns:
  metadata-as-content — fpfMetadata rendered as prose claims; omit all [bracketed] sections except [style]
  jargon retention — FPF-internal terms left in prose; apply the term-translation table (Rule 2)
  scaffolding-as-headings — section names emitted as titles; dissolve into narrative flow (Rule 3)
  summary-of-pattern — pattern-compression left as a description; re-expand each instance
  self-sufficient reconstruction — reconstruction treated as operative; source-return (Rule 5)
  over-inclusion — the reconstructor renders fpfMetadata as prose content, treating computed metrics as claims; the omit-all-brackets rule — sourceClaims only
Continues:
  ECPF.TG when the round-trip spans multiple passes or agents
Reopen:
  the sourceClaims/fpfMetadata split changes; FPF A.6.3.NAR revision
```

### ECPF.7:End
