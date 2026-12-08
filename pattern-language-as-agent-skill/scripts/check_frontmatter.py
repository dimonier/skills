#!/usr/bin/env python3
"""Parametrized frontmatter check for a DPF/LPF-skill full carrier.

Norm: PLAS.QualityAndRefresh:4 item 4 (CC-QR.6). This file is the reference
implementation shipped with the PLAS full and compacted carriers. The CONTRACT is
normative, not this file path: a carrier may host its own implementation; this
reference is for authors to copy.

The check is parametrized by carrier — the `id`-prefix/template and the valid
status set are ARGUMENTS (an FPF-grounded carrier checks `seed`/`stable`; a
self-sufficient carrier checks `source-faithful`/`case-validated`; a
self-sufficient external-standard carrier may extend the set with a declared
local method mode, e.g. `method-guidance`, only by the PLAS.SelfSufficient
declared-local-mode procedure — pass the declared set as `--statuses`). Verify:

  1. every card frontmatter — and the `SKILL.md` `description` — parses as YAML;
     a `description` with a bare `:` + space breaks the whole frontmatter
     (ScannerError), and this catches it mechanically;
  2. every card `id` matches the prefix/template and its `status` is in the
     valid set;
  3. `INDEX.md` is consistent with `references/` (each body once, no orphans);
  4. no `readiness:` key and no body cue block (`Governing FPF patterns`).

A COMPACTED projection carries no card frontmatter; its identity is the filename
stem + body H1, and losslessness is measured by the code-coverage check
(CC-QR.10), not by this script's slot checks — run this script against a full
carrier only.

Usage:
    python scripts/check_frontmatter.py [--root <carrier-root>]
        [--id-prefix <prefix>] [--statuses seed,stable]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

CUE_BLOCK = "Governing FPF patterns"


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    try:
        import yaml  # type: ignore

        return (yaml.safe_load(parts[1]) or {}), text
    except ImportError:
        raise SystemExit("PyYAML is required: pip install pyyaml")
    except Exception as exc:  # noqa: BLE001
        raise SystemExit(f"YAML parse error in {path}: {exc}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=None, help="carrier root (dir with references/)")
    ap.add_argument("--id-prefix", default=None, help="required id prefix/template (e.g. PV.)")
    ap.add_argument(
        "--statuses",
        default="seed,stable",
        help="comma-separated valid status set (default: seed,stable)",
    )
    args = ap.parse_args(argv)

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]
    valid_status = {s.strip() for s in args.statuses.split(",") if s.strip()}

    errors = []

    # SKILL.md description YAML-safety.
    skill_md = root / "SKILL.md"
    if not skill_md.exists():
        errors.append("SKILL.md not found")
    else:
        fm, _ = parse_frontmatter(skill_md)
        if fm is None:
            errors.append("SKILL.md: no frontmatter block")
        else:
            if not fm.get("name"):
                errors.append("SKILL.md: frontmatter `name` is missing")
            if "description" not in fm:
                errors.append("SKILL.md: frontmatter `description` is missing")

    references = root / "references"
    if not references.is_dir():
        errors.append("references/ not found")
        _report(errors)
        return 1

    card_files = sorted(
        p for p in references.glob("*.md")
        if p.name not in ("INDEX.md", "relations.md")
    )
    index_files = _index_listing(references / "INDEX.md")

    seen_ids = {}
    for path in card_files:
        fm, text = parse_frontmatter(path)
        if fm is None:
            errors.append(f"{path.name}: no card frontmatter (a full carrier requires it)")
            continue
        cid = fm.get("id")
        if not cid:
            errors.append(f"{path.name}: frontmatter `id` is missing")
        else:
            if args.id_prefix and not str(cid).startswith(args.id_prefix):
                errors.append(
                    f"{path.name}: id `{cid}` does not match prefix `{args.id_prefix}`"
                )
            seen_ids[str(cid)] = path.name
        status = fm.get("status")
        if status is None:
            errors.append(f"{path.name}: frontmatter `status` is missing")
        elif valid_status and status not in valid_status:
            errors.append(
                f"{path.name}: status `{status}` not in valid set {sorted(valid_status)}"
            )
        if "readiness" in fm:
            errors.append(f"{path.name}: forbidden `readiness:` key")
        if _has_cue_block(text):
            errors.append(f"{path.name}: body cue block `{CUE_BLOCK}` present")

    # INDEX.md <-> references/ consistency.
    if index_files is not None:
        on_disk = {p.name for p in card_files}
        listed = set(index_files)
        for extra in on_disk - listed:
            errors.append(f"REFERENCES-INDEX: {extra} is not listed in INDEX.md")
        for orphan in listed - on_disk:
            errors.append(f"REFERENCES-INDEX: {orphan} is listed but missing from references/")

    return _report(errors)


def _index_listing(index_path: Path):
    if not index_path.exists():
        return None
    text = index_path.read_text(encoding="utf-8")
    names = set()
    for line in text.splitlines():
        m = _md_link(line)
        if m:
            names.add(m)
    return names or None


def _has_cue_block(text: str) -> bool:
    """True if a `Governing FPF patterns` heading appears in the body.

    The cue block is a *heading* (the frontmatter dependencies cue block repeated
    inside a card body), not the bare phrase in inline code or prose.
    """
    for line in text.splitlines():
        heading = line.strip().lstrip("#").strip()
        if heading == CUE_BLOCK or heading == f"{CUE_BLOCK}:":
            return True
    return False


def _md_link(line: str):
    """Return the link target of a markdown link `[...](file.md)` if present."""
    start = line.find("](")
    if start == -1:
        return None
    end = line.find(")", start)
    if end == -1:
        return None
    target = line[start + 2 : end].strip()
    return target.split("/")[-1] if target.endswith(".md") else None


def _report(errors):
    if errors:
        for e in errors:
            print(f"FRONTMATTER: {e}", file=sys.stderr)
        print(f"FAILED: {len(errors)} frontmatter problem(s)", file=sys.stderr)
        return 1
    print("OK: frontmatter check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())