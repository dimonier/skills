#!/usr/bin/env python3
"""Kitchen-free gate: scan a DPF-skill's published surface for internal-kitchen leaks.

Norm: PLAS.SkillLayout:4 item 14 (CC-SL.16) + PLAS.QualityAndRefresh:4 item 10
(CC-QR.11) — edition 2026-10-20 (DEC-0049). This is the maintainer-only
reference implementation shipped with the PLAS skill carrier.

Placement contract (hybrid):
  * the CONTRACT is primary and lives in PLAS.QualityAndRefresh:4 item 10;
  * this file is the reference implementation (edition-labeled above);
  * a local copy in another carrier's scripts/ is a PINNED DERIVATIVE: keep this
    edition label, never edit PATTERNS independently (E.4.PFR:3.2 — one
    assertion, derived copies); only ALLOW_LIST is carrier data — maintain the
    entries for YOUR carrier there;
  * the compacted projection ships a PINNED COPY of this file — a reference for
    downstream authors and an in-place gate against its own root
    (--root <compact-carrier>); both carriers ship the same file under the same
    edition label.

Scanned surface (published): SKILL.md + references/*.md, including generated
surfaces (relations.md, INDEX.md). NOT scanned: scripts/, evals/, assets/ —
maintainer/dev material; scripts/ necessarily contain the banned patterns
(this file is itself the enumeration).

Exit codes: 0 — clean; 1 — unallow-listed kitchen hit(s) (or, with
--strict-allowlist, stale allow-list entries).

Usage:
    python scripts/check_kitchen_free.py [--root <skill-or-projection-root>]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# --- norm edition pin (do not edit in local copies; see module docstring) -----
NORM_EDITION = "PLAS kitchen-free norm, edition 2026-10-20 (DEC-0049)"

# --- kitchen pattern class (canonical; pinned with the norm edition) ----------
# (id, compiled regex, human description). The regexes are norm text naming the
# banned patterns — this file is outside the scanned surface by design.
PATTERNS: list[tuple[str, re.Pattern[str], str]] = [
    ("vault-path", re.compile(r"project-vault/"), "authoring record-vault path"),
    ("sources-path", re.compile(r"(?<![\w./-])sources/"), "record-directory pointer"),
    (
        "vault-word",
        re.compile(r"(?i)\b(?:project[- ]vault|vaults?)\b"),
        "record-vault as a place / vocabulary",
    ),
    (
        "infra-word",
        re.compile(r"(?i)\b(?:\u0438\u043d\u0431\u043e\u043a\u0441|inbox|outbox)\b"),
        "infrastructure vocabulary as a data notion",
    ),
    (
        "work-id",
        re.compile(r"\b(?:WRK|TRK|DEC|RISK|CON|Q)-\d"),
        "work-entity id of the authoring project",
    ),
    ("session-id", re.compile(r"\bses_[A-Za-z0-9]"), "session id"),
    ("tool-name", re.compile(r"(?i)\bopencode\b"), "authoring tool name"),
    # a drive letter must not be preceded by an alphanumeric character, so the
    # `s:/` inside `https://…` (a licence URL) is not a machine path
    (
        "machine-path",
        re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/]"),
        "machine path (drive letter)",
    ),
    ("home-path", re.compile(r"~/"), "machine-specific home path"),
]

# --- allow-list (CARRIER DATA — maintain per carrier; not the norm) -----------
# (file, pattern-id): justification. A hit is excused only when its file and
# pattern are listed here AND the justification names the exception (norm text
# enumerating what it forbids, or a named-source citation). An entry that
# matches nothing in the scanned run is reported as stale (error only with
# --strict-allowlist; expected noise when scanning a different carrier root,
# since the list is shared across carriers by relative path).
ALLOW_LIST: dict[tuple[str, str], str] = {
    ("references/PLAS.SelfSufficient.md", "vault-word"): "norm text: item 7 / CC-SS.6 / anti-pattern name the banned vocabulary to forbid it",
    ("references/PLAS.SelfSufficient.md", "vault-path"): "norm text: item 7 / CC-SS.6 enumerate the banned path form",
    ("references/PLAS.SelfSufficient.md", "sources-path"): "norm text: item 7 / CC-SS.6 enumerate the banned path form",
    ("references/PLAS.SelfSufficient.md", "infra-word"): "norm text: item 7 / CC-SS.6 enumerate the banned notions",
    ("references/PLAS.SkillLayout.md", "vault-word"): "norm text: item 14 / CC-SL.16 name the banned vocabulary to forbid it",
    ("references/PLAS.SkillLayout.md", "sources-path"): "norm text: item 14 enumerates the banned pointer class",
    ("references/PLAS.SkillLayout.md", "infra-word"): "norm text: item 14 / CC-SL.16 enumerate the banned notions",
    ("references/PLAS.QualityAndRefresh.md", "sources-path"): "norm text: item 10 / CC-QR.11 enumerate the banned pointer class",
    ("references/PLAS.QualityAndRefresh.md", "infra-word"): "norm text: item 10 / CC-QR.11 enumerate the banned notions",
    ("references/PLAS.CompactedProjection.md", "vault-word"): "named skill source citation in :11 SoTA (the project-vault skill), name+edition form",
}


def scan_file(path: Path, rel: str) -> list[tuple[int, str, str, str]]:
    """Return [(line_no, pattern_id, description, line_text)] for every hit."""
    hits: list[tuple[int, str, str, str]] = []
    text = path.read_text(encoding="utf-8")
    for line_no, line in enumerate(text.splitlines(), start=1):
        for pid, regex, desc in PATTERNS:
            if regex.search(line):
                hits.append((line_no, pid, desc, line.strip()))
    return hits


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--root",
        default=None,
        help="carrier root (dir containing SKILL.md + references/); default: this skill",
    )
    ap.add_argument(
        "--strict-allowlist",
        action="store_true",
        help="fail on stale (hitless) allow-list entries, not just report them",
    )
    args = ap.parse_args(argv)

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]
    targets: list[Path] = []
    skill_md = root / "SKILL.md"
    if skill_md.exists():
        targets.append(skill_md)
    references = root / "references"
    if references.is_dir():
        targets.extend(sorted(references.glob("*.md")))
    if not targets:
        print(f"ERROR: no published files found under {root}", file=sys.stderr)
        return 1

    print(f"Norm edition: {NORM_EDITION}")
    print(f"Scanning {len(targets)} published file(s) under {root}")

    failures: list[str] = []
    used: set[tuple[str, str]] = set()
    for path in targets:
        rel = str(path.relative_to(root)).replace("\\", "/")
        for line_no, pid, desc, line_text in scan_file(path, rel):
            if (rel, pid) in ALLOW_LIST:
                used.add((rel, pid))
                continue
            failures.append(
                f"{rel}:{line_no}: [{pid}] {desc}: {line_text[:120]}"
            )

    stale = sorted(set(ALLOW_LIST) - used)
    for entry in stale:
        print(
            f"WARNING: stale allow-list entry (no hit this run; expected when "
            f"scanning a different carrier root): {entry[0]} / {entry[1]}",
            file=sys.stderr,
        )

    if failures:
        for f in failures:
            print(f"KITCHEN: {f}", file=sys.stderr)
        print(
            f"FAILED: {len(failures)} unallow-listed kitchen hit(s); "
            f"fix the text or add a justified allow-list entry",
            file=sys.stderr,
        )
        return 1
    if stale and args.strict_allowlist:
        print(
            f"FAILED: {len(stale)} stale allow-list entr(ies) under --strict-allowlist",
            file=sys.stderr,
        )
        return 1

    print(f"OK: kitchen-free ({len(targets)} file(s), {len(used)} allow-listed pattern class(es) in use)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
