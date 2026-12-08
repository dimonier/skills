# PV.Init - Vault initialization: scaffold copy, inbox + post channels

> **Trigger:** When a new repository needs a project-vault, or when the scaffold of the skill must be (re)generated after a schema change.

```episteme id="PV.Init" context="ProjectVault"
Grounding (FPF):
  builds_on: C.33, E.4.DPF
  coordinates_with: E.11

UseThisWhen:
  initializing a new project-vault: copy the scaffold tree (repository-root template — project-vault/ + inbox/, incl. project-vault/scripts/) and connect the shared post/ channel (symlink/junction to the owner's single post/ folder)

Result:
  a new vault with the full schema + channels + CLI in one copy, reproducing PV.VaultSchema

Solution:
  copyScaffold:
    from the repository root, when project-vault/ does not yet exist, copy the two scaffold trees (no README in the scaffold, so nothing overwrites the repo's own files)
    cp -a <skill>/scaffold/project-vault ./project-vault
    cp -a <skill>/scaffold/inbox .
    the scaffold already carries the CLI (project-vault/scripts/vault.py, export_dec.py) — no separate step
  connectPost:
    post/ is one shared folder per owner (not per project): connect it into the repo root with a symlink (or directory junction on Windows) pointing at the owner's shared post/ folder — create the folder first if it does not exist; ask the owner for the location, do not pick it silently
  verify:
    python project-vault/scripts/vault.py check (or next-id) to confirm the CLI works; the CLI (vault.py, export_dec.py) requires PyYAML — install it (pip install pyyaml) or run via uv run --with pyyaml python project-vault/scripts/vault.py check; the scaffold ships requirements.txt declaring the dependency, so a fresh copy runs after pip install -r project-vault/requirements.txt (or the equivalent install)
  createServiceTrack:
    create the permanent service track first — tracks/TRK-NNNN.md from tracks/_template.md with kind: service, status: in-progress, title «Обслуживание хранилища» (PV.Track T.5); it is the WRK container for maintenance runs that fit no product track
  tracking:
    empty scaffold directories carry a .gitkeep placeholder so git tracks the full tree; git clone reproduces every directory before its first file
  offerAGENTS:
    when the LPF is used in skill form in a project, propose adding to the project's AGENTS.md an instruction that the project-vault skill is mandatory for vault work (if none exists); ask, do not write silently — the owner decides

Stop:
  project-vault/ + inbox/ exist at the repo root, post/ is connected (junction), the CLI runs, the service track is created, and the AGENTS.md offer is made (asked)

Checks:
  init copies the scaffold (project-vault/ + inbox/), not a hand-built tree
  the CLI comes with the scaffold copy (project-vault/scripts/vault.py) and its dependency is declared (requirements.txt with pyyaml)
  inbox/ exists at the repo root and post/ is connected (junction) after init
  init proposes (asks, does not silently write) an AGENTS.md instruction on mandatory use of the project-vault skill
  the service track exists after init (kind: service, created first — PV.Track T.5)

Antipatterns:
  hand-built directory tree → copy the scaffold
  missing inbox/ / unlinked post/ → create inbox/, link post/ at init
  a vault initialized without anchoring the skill → offer the AGENTS.md mandatory-use instruction (ask the owner)

Continues:
  PV.VaultSchema (the reproduced schema), PV.Inbox (the created channel), PV.Post (the linked channel)

Reopen:
  C.33 / E.4.DPF revision, or a vault schema change (regenerate the scaffold)
```