"""
Generate work/_index.md and tracks/_index.md from frontmatter of
corresponding atomic files in a project-vault/ directory.
Also: allocate next entity IDs, and check for duplicate/mismatched IDs.

Usage:
  python vault.py [work|tracks|all]      # regenerate indexes (default: all)
  python vault.py next-id [TYPE]         # next free ID per type (or one type)
  python vault.py check                  # duplicate/mismatched IDs (errors);
                                         # DEC card body references (warn-only,
                                         # CC-SU.5: source paths/TRK/WRK/patterns belong
                                         # in the frontmatter, not the body)
  python vault.py verify                 # indexes on disk == regenerated content
                                         # (the `updated:` line is informational)
  python vault.py --version              # print SCRIPT_VERSION

  python vault.py all --path "D:/path/to/project-vault"

Exit codes: `check`/`verify` exit 1 on real problems; an unparsed frontmatter
block is a warning (exit 1 only with `--strict`).

The script lives in the skill (`<skill>/scripts/vault.py`), not inside a vault.
The optional `--path` (or `-p`) argument points at the project-vault directory
(the one containing `work/` and `tracks/`). When omitted, the script takes
`./project-vault` under the current directory, or the current directory itself
when it already holds `work/` or `tracks/`.

Call this after every WRK creation to keep indexes in sync with sources.

ID allocation (`next-id`) and duplicate detection (`check`) assume a FLAT vault:
each entity type lives in ONE directory (`decisions/`, `tracks/`). Closed entities
stay in place with `status` set in frontmatter — there is no separate `archive/`
mirror.
IDs are monotonic and never reused; `next-id` returns `max + 1` over the flat
directory, which is therefore collision-free by construction.
"""

import os
import sys
import re
import argparse
import yaml
from datetime import datetime

OUTPUT_ENCODING = 'utf-8'
INPUT_ENCODING = 'utf-8-sig'  # tolerate a BOM: it must not hide the frontmatter
SCRIPT_VERSION = '1.1.2'

# Entity types that carry a sequential numeric ID (single flat directory each).
ENTITY_TYPES = {
    'DEC': 'decisions',
    'TRK': 'tracks',
}


def resolve_vault_dir(cli_path):
    """Return the project-vault directory (containing work/ and tracks/)."""
    if cli_path:
        return os.path.abspath(cli_path)
    # The script lives in the skill (<skill>/scripts/vault.py), not in a vault:
    # default to ./project-vault under the current directory, or to the current
    # directory itself when it already holds work/ or tracks/.
    cwd = os.path.abspath(os.getcwd())
    if (os.path.isdir(os.path.join(cwd, 'work'))
            or os.path.isdir(os.path.join(cwd, 'tracks'))):
        return cwd
    return os.path.join(cwd, 'project-vault')


def parse_frontmatter(content):
    """Parse YAML frontmatter block from markdown content."""
    content = content.lstrip('\ufeff')
    if not content.startswith('---\n') and not content.startswith('---\r'):
        return {}, content
    m = re.match(r'^---\r?\n(.*?)\r?\n---', content, re.DOTALL)
    if not m:
        return {}, content
    fm_text = m.group(1)
    body = content[m.end():].strip()
    try:
        fm = yaml.safe_load(fm_text) or {}
    except yaml.YAMLError:
        fm = {}
    return fm, body


_UNPARSED = []


def note_unparsed(path):
    """Record a file whose frontmatter block did not parse."""
    _UNPARSED.append(os.path.basename(path))


def read_text(path):
    """Read a vault file tolerantly: a UTF-8 BOM is not content."""
    with open(path, 'r', encoding=INPUT_ENCODING) as f:
        return f.read()


def emit_unparsed_warnings():
    """Print one warning per file with an unparsed frontmatter block."""
    for name in sorted(set(_UNPARSED)):
        print(f'WARNING: {name}: frontmatter not parsed', file=sys.stderr)


def table_cell(value):
    """Make a value safe for one markdown table cell."""
    return (str(value).replace('|', r'\|')
            .replace('\r', ' ').replace('\n', ' '))


def extract_essence(body, max_len=250):
    """Extract first continuous text paragraph as essence, skipping headings."""
    lines = body.split('\n')
    paragraphs = []
    current = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('#'):
            if current:
                paragraphs.append(' '.join(current))
                current = []
            continue
        if not stripped:
            if current:
                paragraphs.append(' '.join(current))
                current = []
            continue
        if stripped.startswith('|') or stripped.startswith('- ') or stripped.startswith('* '):
            if current:
                paragraphs.append(' '.join(current))
                current = []
            continue
        current.append(stripped)
    if current:
        paragraphs.append(' '.join(current))

    essence = paragraphs[0] if paragraphs else ''
    if len(essence) > max_len:
        essence = essence[:max_len] + '…'
    return essence


def generate_work_index(work_dir):
    """Generate <vault>/work/_index.md from WRK-*.md files."""
    wrk_files = sorted([
        f for f in os.listdir(work_dir)
        if f.startswith('WRK-') and f.endswith('.md') and f != '_index.md'
    ])

    rows = []
    for fname in wrk_files:
        filepath = os.path.join(work_dir, fname)
        content = read_text(filepath)

        fm, body = parse_frontmatter(content)
        if not fm:
            note_unparsed(filepath)
        wrk_id = fm.get('id', fname.replace('.md', ''))
        track = fm.get('performed_under', '—')
        if track is None:
            track = '—'
        method = fm.get('enacted_method', '—')
        if method is None:
            method = '—'
        if isinstance(method, list):
            method = ', '.join(method)
        essence = extract_essence(body)

        rows.append({
            'id': str(wrk_id),
            'filename': fname,
            'track': str(track),
            'method': str(method),
            'essence': essence,
        })

    today = datetime.now().strftime('%Y-%m-%d')

    lines = []
    lines.append('---')
    lines.append(f'updated: "{today}"')
    lines.append(f'generator: vault.py {SCRIPT_VERSION}')
    lines.append('generated: true')
    lines.append('---')
    lines.append('')
    lines.append('# Work log (completed moves)')
    lines.append('')
    lines.append(
        'An end-to-end chronological log: dated work entries '
        '(`U.Work`, A.15.1) within the project tracks. '
        'Atomic records — in `WRK-YYYY-MM-DD-hhmmss.md` files.'
    )
    lines.append('')
    lines.append(
        '> Auto-generated from the WRK files\' frontmatter '
        'by `vault.py` (project-vault skill). '
        'Run after each completed WRK (Procedure W.2).'
    )
    lines.append('')
    lines.append('## Summary')
    lines.append('')
    lines.append('| ID | Track | FPF-pattern | Gist |')
    lines.append('|----|------|-------------|------|')

    for r in rows:
        lines.append(
            f'| [{r["id"]}]({r["filename"]}) | {table_cell(r["track"])} '
            f'| {table_cell(r["method"])} | {table_cell(r["essence"])} |'
        )

    return '\n'.join(lines) + '\n'


def generate_tracks_index(tracks_dir):
    """Generate <vault>/tracks/_index.md from TRK-*.md files."""
    trk_files = sorted([
        f for f in os.listdir(tracks_dir)
        if f.startswith('TRK-') and f.endswith('.md') and f != '_index.md'
    ])

    rows = []
    for fname in trk_files:
        filepath = os.path.join(tracks_dir, fname)
        content = read_text(filepath)

        fm, body = parse_frontmatter(content)
        if not fm:
            note_unparsed(filepath)
        trk_id = fm.get('id', fname.replace('.md', ''))
        essence = extract_essence(body, max_len=200)

        rows.append({
            'id': str(trk_id),
            'filename': fname,
            'essence': essence,
        })

    today = datetime.now().strftime('%Y-%m-%d')

    lines = []
    lines.append('---')
    lines.append(f'updated: "{today}"')
    lines.append(f'generator: vault.py {SCRIPT_VERSION}')
    lines.append('generated: true')
    lines.append('---')
    lines.append('')
    lines.append('# Track index')
    lines.append('')
    lines.append(
        'A summary map of the project elaboration. A track is an operational line '
        'of work: from a signal to completed work and result evaluation.'
    )
    lines.append('')
    lines.append(
        '> Auto-generated from the TRK files\' frontmatter '
        'by `vault.py` (project-vault skill).'
    )
    lines.append('')
    lines.append('## Summary')
    lines.append('')
    lines.append('| Track | Gist |')
    lines.append('| ---- | ---- |')

    for r in rows:
        lines.append(
            f'| [{r["id"]}]({r["filename"]}) | {table_cell(r["essence"])} |'
        )

    return '\n'.join(lines) + '\n'


def _entity_files(directory, prefix):
    return sorted(
        f for f in os.listdir(directory)
        if f.startswith(prefix) and f.endswith('.md') and f != '_index.md'
    )


def _without_updated_line(text):
    """Drop the informational `updated:` line (one line, whole line) from text.

    The line carries the day of regeneration, not the indexed content: a
    byte-for-byte comparison would report a false `stale` the day after the
    index was generated. Every other difference — a row, the header, the
    footer, a trailing newline — still counts.
    """
    lines = text.splitlines(keepends=True)
    return ''.join(line for line in lines if not line.startswith('updated:'))


def verify_indexes(vault_dir):
    """Compare on-disk indexes with regenerated content; return problem count.

    Read-only: never writes. A stale index (or a missing one) is a problem.
    The informational `updated:` line is ignored on both sides; the rest is
    compared verbatim.
    """
    problems = 0
    for label, gen, prefix in (
        ('work', generate_work_index, 'WRK-'),
        ('tracks', generate_tracks_index, 'TRK-'),
    ):
        d = os.path.join(vault_dir, label)
        if not os.path.isdir(d):
            print(f'Error: {label} directory not found: {d}', file=sys.stderr)
            problems += 1
            continue
        files = _entity_files(d, prefix)
        expected = gen(d)
        rows = sum(1 for line in expected.splitlines() if line.startswith('| ['))
        print(f'{label}: {len(files)} files -> {rows} rows', flush=True)
        path = os.path.join(d, '_index.md')
        if not os.path.exists(path):
            print(f'ERROR: {label}/_index.md is missing', file=sys.stderr)
            problems += 1
            continue
        if _without_updated_line(read_text(path)) != _without_updated_line(expected):
            print(f'ERROR: {label}/_index.md is stale '
                  '(differs from the regenerated content)', file=sys.stderr)
            problems += 1
    return problems


# --- ID allocation and duplicate detection (flat vault) ---

def _default_prefix(type_code):
    if type_code == 'DEC':
        return 'DEC-'
    return f"{type_code}-{datetime.now().year}-"


def parse_id_parts(id_str, type_code):
    """Split an entity id into (prefix, number), anchored to the type's shape.

    DEC ids are 'DEC-NNNN' (optionally with a slug): 'DEC-0057' /
    'DEC-0001-self-sufficient' -> ('DEC-', 57) / ('DEC-', 1). Other types
    ('TRK-2026-0001') are 'TYPE-YYYY-NNNN' (optionally with a slug) ->
    ('TRK-2026-', 1).

    The type-bound pattern reads the number before the slug, so a slug ending
    in digits ('DEC-0001-self-sufficient-2') can no longer donate its trailing
    digits as the sequence number and skew `next-id`.
    """
    s = str(id_str).strip()
    if type_code == 'DEC':
        m = re.match(r'^DEC-(\d+)(?:-|$)', s)
        if not m:
            return None, None
        return 'DEC-', int(m.group(1))
    m = re.match(rf'^{re.escape(type_code)}-(\d{{4}})-(\d+)(?:-|$)', s)
    if not m:
        return None, None
    return f'{type_code}-{m.group(1)}-', int(m.group(2))


def _collect_ids(vault_dir, type_code):
    """Return list of (filename, id_str, prefix, number) for a flat entity dir."""
    dirname = ENTITY_TYPES[type_code]
    d = os.path.join(vault_dir, dirname)
    items = []
    if not os.path.isdir(d):
        return items
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.md') or fn.startswith('_'):
            continue
        eid = None
        try:
            with open(os.path.join(d, fn), 'r', encoding=INPUT_ENCODING) as f:
                fm, _ = parse_frontmatter(f.read())
            if not fm:
                note_unparsed(os.path.join(d, fn))
            eid = fm.get('id')
        except Exception:
            eid = None
        if not eid:
            eid = fn[:-3]
        prefix, num = parse_id_parts(str(eid), type_code)
        items.append((fn, str(eid), prefix, num))
    return items


def next_id(vault_dir, type_code):
    """Return the next free ID for a type (max number + 1, prefix reused)."""
    items = _collect_ids(vault_dir, type_code)
    max_n = 0
    max_prefix = _default_prefix(type_code)
    for _fn, _eid, prefix, num in items:
        if num is None:
            continue
        if num > max_n:
            max_n = num
            if prefix is not None:
                max_prefix = prefix
    return f"{max_prefix}{max_n + 1:04d}"


# --- DEC card body reference scan (CC-SU.5, warn-only) ---
#
# The card body may carry only: the card's own ID, web-URLs, IDs of other DEC
# cards, and requirement IDs (req-/us-/uc-). Forbidden in the body (and flagged
# here): a source path, a TRK/WRK ID, and a pattern/framework ID (a pattern is
# described verbally). The scan is WARN-ONLY by design — it always reports every
# flagged reference (including on legacy cards); the owner then decides per card
# whether to remove or keep the reference. Run `vault.py check` after creating
# or updating a DEC card.

URL_SCAN_RE = re.compile(r'\b(?:https?|ftp)://[^\s)\]"\']+', re.IGNORECASE)
VAULT_PATH_SCAN_RE = re.compile(
    r'(?<![\w./-])(?:sources|artifacts|tracks|work|decisions|project-vault)/'
)
PARENT_PATH_SCAN_RE = re.compile(r'\.\./')
ENTITY_ID_SCAN_RES = (
    ('TRK', re.compile(r'\bTRK-[0-9]{4}-[0-9]+')),
    ('WRK', re.compile(r'\bWRK-[0-9]{4}-[0-9]{2}-[0-9]{2}-[0-9]+')),
)
PATTERN_ID_SCAN_RE = re.compile(
    r'\b(?:[A-G]\.[0-9]+(?:\.[0-9]+)*|ME\.[0-9]+|'
    r'PV\.[A-Za-z][A-Za-z0-9.]*|PLAS\.[A-Za-z][A-Za-z0-9.]*)\b'
)


def scan_dec_bodies(vault_dir):
    """Return CC-SU.5 findings in DEC card bodies as (filename, kind, token).

    Warn-only: the caller prints them as warnings, never fails the exit code.
    Web-URLs are masked before scanning (allowed); the card's own ID is
    removed from the text (allowed); IDs of other DEC cards and requirement IDs (req-/us-/uc-) are not flagged (allowed); `_template.md` is never scanned (its
    reminder block legitimately names the forbidden ID classes).
    """
    findings = []
    decisions_dir = os.path.join(vault_dir, 'decisions')
    if not os.path.isdir(decisions_dir):
        return findings
    for fn in sorted(os.listdir(decisions_dir)):
        if not fn.startswith('DEC-') or not fn.endswith('.md'):
            continue
        try:
            with open(os.path.join(decisions_dir, fn), 'r',
                      encoding=INPUT_ENCODING) as f:
                content = f.read()
        except OSError:
            continue
        fm, body = parse_frontmatter(content)
        if not fm:
            note_unparsed(os.path.join(decisions_dir, fn))
        card_id = str(fm.get('id') or fn[:-3])
        text = URL_SCAN_RE.sub(' ', body)
        text = text.replace(card_id, ' ')
        for m in PARENT_PATH_SCAN_RE.finditer(text):
            findings.append((fn, 'parent-path', m.group(0)))
        for m in VAULT_PATH_SCAN_RE.finditer(text):
            findings.append((fn, 'vault-path', m.group(0)))
        for prefix, rx in ENTITY_ID_SCAN_RES:
            for m in rx.finditer(text):
                findings.append((fn, f'{prefix}-id', m.group(0)))
        for m in PATTERN_ID_SCAN_RE.finditer(text):
            findings.append((fn, 'pattern-id', m.group(0)))
    return findings


def format_body_finding(fname, kind, token):
    return (f'CC-SU.5 body reference ({kind} {token!r}) in decisions/{fname}: '
            f'path/TRK/WRK to frontmatter, pattern described verbally')


def check_duplicates(vault_dir):
    """Return a list of duplicate-id and filename/id-mismatch problems."""
    problems = []
    for type_code, dirname in ENTITY_TYPES.items():
        items = _collect_ids(vault_dir, type_code)
        by_id = {}
        for fn, eid, _prefix, _num in items:
            by_id.setdefault(eid, []).append(fn)
        for eid, files in by_id.items():
            if len(files) > 1:
                problems.append(
                    f"duplicate id '{eid}' in {dirname}/: {', '.join(files)}"
                )
        for fn, eid, _prefix, num in items:
            if num is None:
                problems.append(
                    f"unparseable id in {dirname}/{fn}: '{eid}' has no number"
                )
        for fn, eid, _prefix, _num in items:
            base = fn[:-3]
            if base != eid and not base.startswith(str(eid) + '-'):
                problems.append(
                    f"filename/id mismatch in {dirname}/{fn}: file '{base}' vs id '{eid}'"
                )
    return problems


def main():
    parser = argparse.ArgumentParser(
        description='Generate work/_index.md and tracks/_index.md for a project-vault; '
                    'allocate next IDs; check for duplicate IDs.'
    )
    parser.add_argument(
        'command', nargs='?', default='all',
        choices=['work', 'tracks', 'all', 'next-id', 'check', 'verify'],
        help="'work'|'tracks'|'all' — regenerate indexes (default: all); "
             "'next-id [TYPE]' — print next free ID; 'check' — duplicate detection "
             "and DEC body scan; 'verify' — indexes on disk vs regenerated content",
    )
    parser.add_argument(
        'entity_type', nargs='?', default=None,
        help="for 'next-id': one of DEC, TRK (omit to list all)",
    )
    parser.add_argument(
        '--path', '-p', dest='project_vault', default=None,
        help='path to the project-vault directory (containing work/ and tracks/). '
             'Default: ./project-vault under the current directory, or the '
             'current directory itself when it holds work/ or tracks/.',
    )
    parser.add_argument(
        '--strict', action='store_true',
        help='exit 1 on warnings, not only on errors (e.g. unparsed frontmatter)',
    )
    parser.add_argument(
        '--version', action='version',
        version=f'vault.py {SCRIPT_VERSION}',
        help='print the script version and exit',
    )
    args = parser.parse_args()

    vault_dir = resolve_vault_dir(args.project_vault)
    if not os.path.isdir(vault_dir):
        print(f'Error: project-vault directory not found: {vault_dir} '
              '(pass --path <dir>)', file=sys.stderr)
        sys.exit(1)

    if args.command == 'next-id':
        if args.entity_type:
            t = args.entity_type.upper()
            if t not in ENTITY_TYPES:
                print(f'Error: unknown entity type "{args.entity_type}"', file=sys.stderr)
                sys.exit(1)
            print(next_id(vault_dir, t))
        else:
            for t in ENTITY_TYPES:
                print(f"{t:5s} {next_id(vault_dir, t)}")
        return

    if args.command == 'check':
        body_findings = scan_dec_bodies(vault_dir)
        for fname, kind, token in body_findings:
            print(f'WARNING: {format_body_finding(fname, kind, token)}',
                  file=sys.stderr)
        problems = check_duplicates(vault_dir)
        emit_unparsed_warnings()
        for p in problems:
            print(f'ERROR: {p}', file=sys.stderr)
        if problems or (args.strict and (body_findings or _UNPARSED)):
            sys.exit(1)
        if body_findings:
            print('OK: no duplicate or mismatched IDs '
                  f'({len(body_findings)} CC-SU.5 body warning(s))')
        else:
            print('OK: no duplicate or mismatched IDs; no CC-SU.5 body findings')
        return

    if args.command == 'verify':
        problems = verify_indexes(vault_dir)
        emit_unparsed_warnings()
        if problems or (args.strict and _UNPARSED):
            sys.exit(1)
        print('OK: indexes are up to date')
        return

    # Index generation (work/tracks/all). Also run warning-only checks.
    for p in check_duplicates(vault_dir):
        print(f'WARNING: {p}', file=sys.stderr)
    for fname, kind, token in scan_dec_bodies(vault_dir):
        print(f'WARNING: {format_body_finding(fname, kind, token)}',
              file=sys.stderr)

    work_dir = os.path.join(vault_dir, 'work')
    tracks_dir = os.path.join(vault_dir, 'tracks')

    if args.command in ('work', 'all'):
        if not os.path.isdir(work_dir):
            print(f'Error: work directory not found: {work_dir}', file=sys.stderr)
            sys.exit(1)
        work_index = generate_work_index(work_dir)
        work_path = os.path.join(work_dir, '_index.md')
        with open(work_path, 'w', encoding=OUTPUT_ENCODING) as f:
            f.write(work_index)
        print(f'Generated: {work_path}')

    if args.command in ('tracks', 'all'):
        if not os.path.isdir(tracks_dir):
            print(f'Error: tracks directory not found: {tracks_dir}', file=sys.stderr)
            sys.exit(1)
        tracks_index = generate_tracks_index(tracks_dir)
        tracks_path = os.path.join(tracks_dir, '_index.md')
        with open(tracks_path, 'w', encoding=OUTPUT_ENCODING) as f:
            f.write(tracks_index)
        print(f'Generated: {tracks_path}')

    emit_unparsed_warnings()
    if args.strict and _UNPARSED:
        sys.exit(1)


if __name__ == '__main__':
    main()
