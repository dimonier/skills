# PV.Init - Vault initialization: scaffold copy, inbox + post channels

> **Trigger:** When a new repository needs a project-vault, or the skill scaffold must be (re)generated after a schema change.

```episteme id="PV.Init" context="ProjectVault"
Grounding (FPF):
  builds_on: C.33, E.4.DPF
  coordinates_with: E.11

UseThisWhen:
  new repo needs a project-vault, or scaffold (re)generated after a schema change
  copy scaffold tree: repo-root template, project-vault/ + inbox/, data only, no CLI
  connect shared post/ channel: symlink/junction to the owner's single post/ folder

Result:
  new vault with full schema + channels, reproducing PV.VaultSchema
  CLI stays in the skill, not in the vault

Solution:
  copyScaffold:
    from repo root, only if project-vault/ does not exist yet
    copy two scaffold trees
    no README in scaffold → repo files never overwritten
    cp -a <skill>/scaffold/project-vault ./project-vault
    cp -a <skill>/scaffold/inbox .
    scaffold = data only: templates, .gitkeep, requirements.txt
    CLI stays in skill: <skill>/scripts/vault.py, export_dec.py
    not copied, no scripts/ in the vault
  connectPost:
    post/ = one shared folder per owner, not per project
    connect at repo root: symlink, or directory junction on Windows
    target: owner's shared post/ folder
    create if missing
    ask the owner for the location
    never pick silently
  verify:
    run skill CLI against the new vault
    confirm it works
    agent: run_python_script(skill='project-vault', path='scripts/vault.py', args=['check', '--path', 'project-vault'])
    human: python <skill>/scripts/vault.py check --path project-vault
    CLI (vault.py, export_dec.py) requires PyYAML: pip install pyyaml
    or: uv run --with pyyaml python <skill>/scripts/vault.py check --path project-vault
    scaffold ships requirements.txt: pip install -r project-vault/requirements.txt
  createServiceTrack:
    permanent service track first: tracks/TRK-NNNN.md from tracks/_template.md
    kind: service, status: in-progress, title «Обслуживание хранилища» (PV.Track T.5)
    WRK container for maintenance runs fitting no product track
  tracking:
    empty scaffold dirs carry .gitkeep, git clone reproduces every dir before first file
  offerAGENTS:
    LPF in skill form → propose two root AGENTS.md entries
    (a) project_id: <kebab-id> = project's address in shared post/ channel
    unique among owner's projects, named by owner
    agent never invents it silently
    (b) instruction: project-vault skill mandatory for vault work, if none exists
    ask, never write silently, the owner decides
    post/ address = only the declared project_id: the project_id: line of root AGENTS.md
    no fallback: root folder name, vault folder name, skill id are not addresses
    declared project_id may spell same as skill id or folder name: declaration makes the address
    no project_id: line → no channel address: no post/ message, nothing pulled, no registry line → tell owner
    declared project_id → line in address book post/_projects.md
    own inbox pass appends it when missing (PV.Inbox), or right after init at owner's choice
    registry = directory
    source of truth = declaration in AGENTS.md

Stop:
  project-vault/ + inbox/ at repo root, post/ connected (junction), CLI runs, service track created, AGENTS.md entries offered

Checks:
  CC-IN.1: init copies scaffold (project-vault/ + inbox/), not a hand-built tree
  CC-IN.2: CLI stays in skill (<skill>/scripts/vault.py), not copied into the project
    dependency declared: requirements.txt with pyyaml
  CC-IN.3: inbox/ at repo root, post/ connected (symlink/junction to owner's shared folder)
  CC-IN.4: init asks, never writes silently
    root AGENTS.md entries: project_id: <kebab-id> (unique, owner-named) + mandatory-use instruction if none
  CC-IN.5: service track exists after init (kind: service, created first — PV.Track T.5)
  CC-IN.6: init tells owner: post/ address = only declared project_id (project_id: <kebab-id> line of root AGENTS.md)
    no fallback — root folder name, vault folder name, skill id not addresses
    no project_id: line → no channel address, no post/ message pulled, no registry line
  CC-IN.7: init tells owner: declared project_id → line in post/_projects.md (inbox pass appends when missing), no project_id: line → appends nothing
    address book = directory, source of truth = declaration (project_id: line in AGENTS.md)

Antipatterns:
  hand-built directory tree → copy the scaffold
  missing inbox/ / unlinked post/ → create inbox/, link post/ at init
  vault without anchoring the skill, or with no declared project_id: line → offer root AGENTS.md entries (ask owner)

Continues:
  PV.VaultSchema (the reproduced schema), PV.Inbox (the created channel), PV.Post (the linked channel)

Reopen:
  C.33 / E.4.DPF revision, or a vault schema change (regenerate the scaffold)
```
