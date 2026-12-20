# PV.VaultSchema - Markdown-vault entity schema: directories, ID allocation, discovery

> **Trigger:** When you need to know where an entity lives, how to allocate its ID, how to find it, or when the vault schema changes.

```episteme id="PV.VaultSchema" context="ProjectVault"
Grounding (FPF):
  builds_on: A.7, C.33, C.2.1, E.4.DPF
  coordinates_with: F.14, F.18, C.32.ADR

UseThisWhen:
  lay out or maintain the vault entity model: entities, homes, ID allocation, discovery

Result:
  entity model definitive: carrier, entity kinds, ID allocation, discovery, CLI

Solution:
  TopLevelStructure:
    canonical carrier project-vault/
    two channels at repo root: inbox/ (per-project, PV.Inbox), post/ (one shared folder via junction, PV.Post)
    project-vault/ layout:
      decisions/ — atomic cards (DEC-NNNN.md), single state entity
      tracks/ — tracks (TRK-NNNN.md) + auto _index.md
      work/ — work records (WRK-YYYY-MM-DD-hhmmss.md) + auto _index.md
      artifacts/ — artifacts bound to tracks (YYYY-MM-DD-slug.md)
      sources/ — raw sources (flat captures)
      scripts/ — project-specific scripts only, the vault CLI lives in the skill (<skill>/scripts/), not here
  Entities:
    atomic .md = YAML frontmatter (id, status, updated, sources) + Markdown body
    closed entities stay in place, frontmatter status, no archive/ mirror
    post/ message: exception — one file = one message
      frontmatter: created, addressee, source_project, source_context, status (pending)
      addressee = receiving project's declared project_id = the project_id: line of its root AGENTS.md (PV.Post)
      field set unchanged, no monotonic ID, no _index.md
      post/ = one shared folder via junction (PV.Post)
    inbox/ holds raw incoming sources, cleared after processing (PV.Inbox)
    service track: tracks/TRK-NNNN.md in the same flat TRK namespace, kind: service frontmatter
      WRK container for repeating maintenance (PV.Track T.5)
  Discovery (no manual indexes):
    semantic: SocratiCode codebase_search over project-vault/
    exact: grep -l "^status: open" project-vault/decisions/ (open registry)
    exact: grep -l "^status: proposed" project-vault/decisions/ (formed-but-unapproved)
    full list: Get-ChildItem / ls
    indexes: only work/_index.md, tracks/_index.md, auto by vault.py
      after each WRK — vault.py all
      after a track status change — vault.py tracks
  IDAllocation:
    new ID (DEC/TRK) = first free number in its flat directory: list files, highest used + 1
    monotonic, not reused, closing does not free the number
    slug suffix allowed (DEC-0001-slug), number read before slug
    number only from the directory file list at creation time — never memory, _index.md, past pass
    CLI where available: python <skill>/scripts/vault.py next-id, or next-id TRK
      agent: run_python_script(skill='project-vault', path='scripts/vault.py', args=[...])
      mechanical, preferred, a convenience not an obligation
    integrity: same script, command check (no duplicates, no ID desync, no id without number)
  CLI:
    one copy in the skill: <skill>/scripts/vault.py (with export_dec.py — runtime scripts only)
    build_relations.py, check_frontmatter.py serve the full skill, not this runtime projection
    not copied into the vault: project-vault/scripts/ holds only project-specific scripts, if any
    human: python <skill>/scripts/vault.py <command> [--path <path-to-project-vault>]
    agent: run_python_script(skill='project-vault', path='scripts/vault.py', args=[...])
    no --path → ./project-vault under cwd, or cwd itself when it holds work/ or tracks/, else pass --path
    commands:
      work / tracks / all — regenerate indexes
      next-id [TYPE] — next free ID
      check — duplicate/mismatched IDs = errors, card-body references = warn-only
      verify — on-disk vs regenerated indexes, ignore informational updated: line, exit 1 on other drift
      --version prints SCRIPT_VERSION
    index header: updated: "<date>", generator: vault.py <SCRIPT_VERSION>, generated: true
    unparsed frontmatter → warning, never silent fallback
    --strict → exit 1
    input UTF-8 with optional BOM, a BOM does not hide the frontmatter

Stop:
  every entity kind has a home, discovery, ID, integrity answerable without manual indexes

Checks:
  CC-VS.1: every entity an atomic file in its kind directory
  CC-VS.2: no manual _index.md in entity directories, only work/_index.md, tracks/_index.md auto-generated
  CC-VS.3: IDs = first free number in the flat directory, from the actual file list, never memory/_index.md/past pass, monotonic, not reused
  CC-VS.4: discovery reachable via grep / SocratiCode / ls
  CC-VS.5: closed entities stay in place with a status, no archive/ mirror
  CC-VS.6: vault.py check passes (no duplicates, no ID desync, no id without number)

Antipatterns:
  manual _index.md in an entity directory → remove, discover via grep/SocratiCode
  ID from memory / _index.md / past pass → number from the current file list, CLI where available
  closed entity moved to archive/ → leave in place, set a status
  duplicate schema copy in several places → one canonical body, the rest refer to it

Continues:
  PV.Init (scaffold copy), PV.Migration (retire kinds/directories), PV.StateUpdate/PV.Track (entity use)

Reopen:
  A.7 / C.33 / F.14 revision, or a search-tool change
```
