#!/usr/bin/env python3
"""Compaction measurer for a compacted carrier — figures only, no verdict.

Norm: PLAS.CompactedProjection:4 (self-contained surface; no fixed size bound)
and PLAS.QualityAndRefresh:4 item 11 (`CC-QR.13`): conformance of a compacted
carrier to the `episteme-compaction` requirements is judged by that skill's own
admission evaluation (`ECPF.6`). This script only reports the figures that feed
that evaluation.

It is a MEASURER, not a gate: it prints numbers and exits 0 whenever it could
measure. It applies no threshold and returns no pass/fail verdict.

Figures reported:
  * published files (`SKILL.md` + `references/*.md`; `scripts/` is never read
    as carrier text): bytes per file and the carrier total;
  * dispatcher share = SKILL.md bytes / carrier total bytes;
  * with `--source`: paired files — the same relative path present on both
    sides; `relations.md` and `scripts/` are excluded on both sides and listed
    as excluded — the byte ratio carrier / source over the paired set, per-file
    ratios, and the files present on one side only (listed, never counted);
  * lines inside ```episteme fences: content-line count, count above 200 / 250
    / 400 characters, the longest line, the longest lines listed as
    `file:line length`;
  * lines inside those fences that carry `;`: line count, clause count, share;
  * counts: cards, episteme blocks, content lines.

Usage:
    python scripts/check_compaction.py --root <carrier> [--source <carrier>]

Exit codes: 0 — measured; 2 — usage error (bad path or argument).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

FENCE_OPEN = "```episteme"
FENCE_CLOSE = "```"
EXCLUDED_PAIRED = ("references/relations.md",)


def published_files(root: Path) -> dict[str, Path]:
    """Published text of a carrier: SKILL.md + references/*.md (by relative path)."""
    files: dict[str, Path] = {}
    skill_md = root / "SKILL.md"
    if skill_md.is_file():
        files["SKILL.md"] = skill_md
    references = root / "references"
    if references.is_dir():
        for path in sorted(references.glob("*.md")):
            files[f"references/{path.name}"] = path
    return files


def episteme_lines(path: Path) -> tuple[list[tuple[int, str]], int]:
    """Return ([ (line_no, text) ] inside ```episteme fences, block count)."""
    lines: list[tuple[int, str]] = []
    blocks = 0
    inside = False
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = raw.strip()
        if not inside:
            if stripped.startswith(FENCE_OPEN):
                inside = True
                blocks += 1
            continue
        if stripped == FENCE_CLOSE:
            inside = False
            continue
        lines.append((line_no, raw))
    return lines, blocks


def measure_root(root: Path) -> dict:
    files = published_files(root)
    sizes = {rel: path.stat().st_size for rel, path in files.items()}
    total = sum(sizes.values())
    dispatcher = sizes.get("SKILL.md", 0)
    share = (dispatcher / total) if total else 0.0

    content_lines: list[tuple[str, int, str]] = []
    blocks = 0
    for rel, path in files.items():
        lines, n_blocks = episteme_lines(path)
        blocks += n_blocks
        for line_no, text in lines:
            content_lines.append((rel, line_no, text))

    lengths = [(rel, line_no, len(text)) for rel, line_no, text in content_lines]
    longest = sorted(lengths, key=lambda item: item[2], reverse=True)
    with_semicolon = [(rel, line_no, text) for rel, line_no, text in content_lines if ";" in text]
    clauses = sum(text.count(";") + 1 for _, _, text in with_semicolon)

    cards = [
        rel for rel in files
        if rel.startswith("references/")
        and rel not in ("references/INDEX.md", "references/relations.md")
    ]
    return {
        "files": files,
        "sizes": sizes,
        "total": total,
        "dispatcher": dispatcher,
        "share": share,
        "content_lines": len(content_lines),
        "blocks": blocks,
        "cards": len(cards),
        "over_200": sum(1 for _, _, n in lengths if n > 200),
        "over_250": sum(1 for _, _, n in lengths if n > 250),
        "over_400": sum(1 for _, _, n in lengths if n > 400),
        "longest": longest[:10],
        "max_len": longest[0][2] if longest else 0,
        "semicolon_lines": len(with_semicolon),
        "semicolon_clauses": clauses,
    }


def paired_ratio(carrier: Path, source: Path) -> dict:
    left = published_files(carrier)
    right = published_files(source)
    excluded = [rel for rel in EXCLUDED_PAIRED if rel in left or rel in right]
    paired = sorted((set(left) & set(right)) - set(EXCLUDED_PAIRED))
    only_left = sorted((set(left) - set(right)) - set(EXCLUDED_PAIRED))
    only_right = sorted((set(right) - set(left)) - set(EXCLUDED_PAIRED))
    rows = []
    carrier_bytes = source_bytes = 0
    for rel in paired:
        c = left[rel].stat().st_size
        s = right[rel].stat().st_size
        carrier_bytes += c
        source_bytes += s
        rows.append((rel, c, s, (c / s) if s else 0.0))
    return {
        "rows": rows,
        "excluded": excluded,
        "only_left": only_left,
        "only_right": only_right,
        "carrier_bytes": carrier_bytes,
        "source_bytes": source_bytes,
        "ratio": (carrier_bytes / source_bytes) if source_bytes else 0.0,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Compaction measurer (figures only, no verdict).")
    ap.add_argument("--root", default=None,
                    help="carrier root (dir with SKILL.md + references/); default: this skill")
    ap.add_argument("--source", default=None,
                    help="the carrier this one was rendered from; enables the paired-file ratio")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]
    if not root.is_dir():
        print(f"ERROR: not a directory: {root}", file=sys.stderr)
        return 2
    if not published_files(root):
        print(f"ERROR: no published files (SKILL.md, references/*.md) under {root}", file=sys.stderr)
        return 2

    m = measure_root(root)
    print(f"Carrier: {root}")
    print(f"Cards: {m['cards']}   episteme blocks: {m['blocks']}   content lines: {m['content_lines']}")
    print("")
    print("Published files (bytes):")
    for rel in sorted(m["sizes"]):
        print(f"  {rel:<44} {m['sizes'][rel]:>8}")
    print(f"  {'TOTAL':<44} {m['total']:>8}")
    print(f"Dispatcher share (SKILL.md / total bytes): {m['share']:.4f}"
          f"  ({m['dispatcher']} / {m['total']})")

    source = Path(args.source).resolve() if args.source else None
    if source is not None:
        if not source.is_dir() or not published_files(source):
            print(f"ERROR: source carrier not found or empty: {source}", file=sys.stderr)
            return 2
        r = paired_ratio(root, source)
        print("")
        print(f"Paired-file byte ratio to {source}: {r['ratio']:.4f}"
              f"  ({r['carrier_bytes']} / {r['source_bytes']} over {len(r['rows'])} paired files)")
        for rel, c, s, ratio in r["rows"]:
            print(f"  {rel:<44} {c:>8} / {s:>8} = {ratio:.4f}")
        for rel in r["excluded"]:
            print(f"  excluded from the count: {rel}")
        for rel in r["only_left"]:
            print(f"  carrier-only (not counted): {rel}")
        for rel in r["only_right"]:
            print(f"  source-only (not counted): {rel}")

    print("")
    print("Lines inside episteme fences:")
    print(f"  content lines: {m['content_lines']}")
    print(f"  > 200 chars: {m['over_200']}   > 250 chars: {m['over_250']}   > 400 chars: {m['over_400']}")
    print(f"  longest line: {m['max_len']} chars")
    for rel, line_no, n in m["longest"]:
        print(f"    {rel}:{line_no} {n}")
    print(f"  lines carrying ';': {m['semicolon_lines']}"
          f" (clauses: {m['semicolon_clauses']})")
    print("")
    print("Measured — figures only; no threshold applied and no verdict returned.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
