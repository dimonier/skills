# SA.SecurityMapping - Security mapping

> **Trigger:** the architecture and the data model exist and the security layer must be specified against them, not alongside them.

```episteme id="SA.SecurityMapping" context="SystemAnalysis"
Grounding (FPF):
  builds_on: A.10, B.3
  coordinates_with: E.21

UseThisWhen:
  an analysis artifact must map the security posture of the target solution: trust boundaries, the threats that cross them, the countermeasures with their exact implementation locus, the governing policy, compliance with the organization's requirements, and the residual risks that remain after all countermeasures
  not for: the design has no boundary that changes the trust level — say that in one line instead of building an empty apparatus; the work is a security code review of an existing implementation rather than a mapping of a designed target

Result:
  a map that can be audited: every countermeasure has a place, every compliance claim has an enumeration, and every remaining risk has an owner and a decision

Solution:
  1. Trust boundaries: draw the regions of the target architecture — client, service, store, external systems — and the boundaries between them. A boundary is where the trust level changes, and every later item hangs on one.
  2. Threats as edges: for each boundary, the threats that cross it — spoofing, tampering, repudiation, information disclosure, denial of service, elevation — as applicable. A threat without a boundary edge is not in this layer.
  3. Countermeasures with locus: for each threat, the countermeasure and the exact place it lives — component, check, middleware. "We validate input" is a claim; "component X validates at entry Y" is a countermeasure.
  4. Policy stated separately: the organizational policy that governs — audience width, verification timing, retention — cited as policy, with what the code does about it, so policy and implementation are auditable against each other.
  5. Compliance enumeration: the security requirements that apply, each marked covered, partially covered or open, with the covering countermeasure named.
  6. Residual risks: after all countermeasures, what risk remains, with likelihood, impact and accepted-or-mitigated status. A zero-residual claim is rejected by construction.
  Recurring failures: boundary-less threats (injection and disclosure listed without saying between which regions each crosses, so countermeasures land in the wrong component or nowhere); policy smuggled as code (an organizational policy stated as if it were an implementation fact, or implemented silently without the policy being cited); unchecked compliance (the artifact claims compliance with security requirements that were never enumerated); residual risk hidden (after the countermeasure list the artifact implies zero risk, and the real question — what remains — is never answered).
  Order: boundaries first, then threats as edges, then loci, then policy, then compliance, then residual — the order follows the audit trail a reviewer will actually walk. The separate policy column is deliberate: policy and code diverge silently when written in one voice, and keeping them apart means a policy change can be seen as a policy change instead of an implementation diff.
  Boundaries: the reach is bounded by the boundary list — a region that was not drawn produces no threats, and the map's silence about it looks like safety; a missing region is a defect rather than a coverage choice. The card maps a designed system; applied after the fact it produces a description of what the code happens to do, and the policy column then reads as a decision that was never taken.

Checks:
  CC-SA.SecurityMapping.1 Every threat hangs on a named boundary edge.
  CC-SA.SecurityMapping.2 Every countermeasure names its locus; prose-only countermeasures are flagged.
  CC-SA.SecurityMapping.3 Policy is cited separately from implementation, with its owner.
  CC-SA.SecurityMapping.4 Compliance is enumerated per requirement, not claimed wholesale.
  CC-SA.SecurityMapping.5 Residual risks exist as a list; a claim of none fails the check.

Antipatterns:
  a threat list without boundaries → draw the regions first; the list is an output of the map, not a brainstorm
  "HTTPS and auth" as the security section → those are countermeasures on specific edges, not the layer
  policy implemented silently → cite the policy with its owner; silent implementation is unauditable
  residual risk omitted → the acceptance gate has nothing to accept without it; a list with an accepted item is the minimum
  a taxonomy-complete, architecture-empty map → one row per boundary edge that changes the design, not one row per threat category
  checklist bias (one threat item per taxonomy category, complete per taxonomy and unmapped per architecture) → a threat without a boundary edge is removed from this layer, however familiar it is
  comfort bias (residual risk reads as an admission, so the list is emptied) → zero residual is rejected by construction; an accepted risk with a stated reason is the honest form
  compliance-claim bias ("we comply with the security requirements" is shorter than an enumeration) → enumeration per requirement, with the covering countermeasure named, is the only accepted form
  card bias (applied after the fact it maps what the code happens to do, not a designed target) → non-use boundary

Continues:
  SA.AnalysisRun — the full run (this body is its step 13)
```
