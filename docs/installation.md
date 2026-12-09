# Installation and lifecycle

[Português](installation.pt-BR.md) · [Collection](../README.md)

## Requirements

Git, Python 3.10+ and PyYAML. Install the shared dependency once:

```sh
python -m pip install -r scripts/requirements-dev.txt
```

Windows: use `py -3 -m pip` when `python` is not on PATH. Node and animation libraries are **not** installation requirements. They are used only when running a skill's optional frontend examples.

## Select skills and agents

```sh
git clone https://github.com/91wallace/Skills.git
cd Skills
python -m pip install -r scripts/requirements-dev.txt
bash scripts/install.sh list
bash scripts/install.sh install --skill frontend-motion --agent codex
bash scripts/install.sh install --skill all --agent all
```

Windows PowerShell:

```powershell
py -3 -m pip install -r scripts/requirements-dev.txt
./scripts/install.ps1 list
./scripts/install.ps1 install --skill frontend-motion --agent codex
./scripts/install.ps1 install --skill all --agent all
```

Repeat `--skill` or `--agent` for subsets. Defaults are all discovered skills and all five agent families. Skill names and source folder names are accepted case-insensitively. `antigravity` covers CLI and IDE through one shared location.

## Global and project discovery roots

| Agent | Global root | Project root |
| --- | --- | --- |
| Codex CLI | `~/.agents/skills` | `.agents/skills` |
| Antigravity CLI / IDE | `~/.gemini/config/skills` | `.agents/skills` |
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` |
| Hermes Agent | `~/.hermes/skills` | `.hermes/skills` |

The installed leaf always matches the skill's frontmatter name, for example `frontend-motion/`. The human-facing source folder `Frontend-Motion/` is mapped to this standards-compliant discovery name by the installer. Do not copy the uppercase source folder directly into an agent skill root.

```sh
bash scripts/install.sh install --skill frontend-motion --agent all --project /path/to/repository
bash scripts/install.sh status --skill all --agent all --dry-run
bash scripts/install.sh install --skill frontend-motion --agent codex --copy
bash scripts/install.sh install --skill frontend-motion --agent hermes --target hermes=/path/to/profile/skills
```

On Windows use `./scripts/install.ps1` with the same arguments and quoted Windows paths. Direct Python invocation (`python scripts/install.py` or `py -3 scripts/install.py`) is equivalent.

## Canonical source and safe updates

Keep the clone in a stable location. Symlinks point at each canonical source folder. If link creation is unavailable, the installer creates a synchronizable copy with a content-hash manifest. `--copy` forces that fallback. Development caches, `node_modules`, build output and Git metadata are excluded from managed copies. They remain visible through symlinks but are never loaded automatically as skill context.

Before mutation, all selected destinations are checked for foreign or locally modified content. Collisions stop the plan before writes. Each copy update is staged with rollback if replacement fails; this is **not** a cross-directory transaction if an OS error interrupts a multi-skill install. Rerunning completes unchanged destinations idempotently. Uninstall removes only a verified managed leaf; other skills and settings remain untouched.

OpenCode reuses `.agents/skills` or `.claude/skills`; Hermes reuses project `.agents/skills` and configured external roots. No extra native copy is created when an existing/planned recognized source suffices. Universal installation still makes identical content visible through roots required independently by Codex and Claude. Divergent copies require explicit resolution. Global and project installations may coexist under each agent's precedence rules.

```sh
git pull --ff-only
bash scripts/install.sh update --skill frontend-motion --agent all
bash scripts/install.sh uninstall --skill frontend-motion --agent all
```

Repeat installation's `--project`, `--target` and profile environment. Symlinks reflect checkout changes immediately; copies synchronize on update. To pin a skill, check out its release tag before installation/update, for example `git checkout frontend-motion/v1.0.0`. A monorepo checkout pins the whole checkout; use separate clones if different installed skill versions must track different commits simultaneously. Do not remove/move the clone before uninstalling its links.

## Profiles and alternate roots

Recognizes `CLAUDE_CONFIG_DIR`, `HERMES_HOME`, `XDG_CONFIG_HOME`, `OPENCODE_CONFIG_DIR` and `OPENCODE_CONFIG`. Inspects local OpenCode JSON/JSONC sources (array and legacy `skills.paths`) and Hermes `skills.create_dir` / `skills.external_dirs`, reusing existing installations. Existing Antigravity legacy roots are detected at `~/.gemini/antigravity-cli/skills`, `~/.gemini/skills` and `~/.gemini/antigravity/skills`; prefer the current common root for CLI and IDE.

Codex's documented user skill root is independent of `CODEX_HOME` configuration profiles. Set the active profile environment before installation, or pass `--target AGENT=SKILLS_ROOT` for a directory the agent already scans. This flag does not configure discovery. Inactive profiles, complex discovery manifests, plugin policies, URL catalogs and enterprise settings are not rewritten. Inspect active agent sources and pass an explicit root when needed.

Hermes project skills require a Git root and `hermes skills trust` in that project; installation does not grant trust. Restart/reload agents after installation; Antigravity CLI also supports `/skills reload`.

## Migrating from frontend-motion-skill

The previous repository and releases remain available as history. Uninstall old symlinks with the old checkout's installer before replacing the clone. New installers deliberately preserve symlinks to another checkout as foreign. Unmodified managed copies with the original `.frontend-motion-install.json` manifest are recognized for update/uninstall; locally edited copies remain protected. Back up edits and resolve collisions explicitly. Never run broad deletion commands over an agent's skill directory.
