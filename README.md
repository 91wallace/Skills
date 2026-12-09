# frontend-motion

[Português](README.pt-BR.md) · MIT · v1.0.0

A universal [Agent Skills](https://agentskills.io/specification) skill exclusively for implementing, refactoring and optimizing frontend animations. One canonical implementation lives in [skills/frontend-motion/SKILL.md](skills/frontend-motion/SKILL.md); installation adapters never duplicate agent instructions.

It edits the requested code, preserves design and business logic, reuses project motion conventions, researches suitable free examples and validates accessibility and performance using the tools available. It does not automatically activate other skills or require proprietary APIs, MCP servers or paid services.

## Supported work

React, Next.js, TypeScript, JavaScript, Tailwind CSS, Motion (`motion/react`), existing Framer Motion, spring physics, AnimatePresence, layout/layoutId, Rive (`@rive-app/react-canvas`), Lottie (`lottie-react`), CSS animations/transitions and Web Animations API. Select technology to fit the existing stack; no mandatory migration.

Drawers, accordions, dialogs, popovers, page transitions, dropdowns, tooltips, cards, lists, tables, buttons, tabs, skeletons, loaders, icons, notifications, drag/swipe, scroll, state/entry/exit transitions, vectors and shared components are covered in [animation patterns](skills/frontend-motion/references/animation-patterns.md). Reduced motion, keyboard/focus behavior, reversibility, cleanup and mobile costs are covered in [performance](skills/frontend-motion/references/performance.md).

Permanent catalogs: [Motion Examples](https://motion.dev/examples), [Motion React docs](https://motion.dev/docs/react), [Motion Primitives](https://motion-primitives.com/), [React Bits](https://reactbits.dev/), [Magic UI](https://magicui.design/docs/components), [Aceternity UI](https://ui.aceternity.com/components), [Rive Marketplace](https://rive.app/marketplace/) and [LottieFiles](https://lottiefiles.com/free-animations/). [Source selection and licensing](skills/frontend-motion/references/sources.md) loads only when needed; offline original implementations remain supported.

## Install

Requirements: Git and Python 3.10+. On Windows the `py` launcher is supported. PyYAML is needed for validation and inspection of existing Hermes YAML configuration (`python -m pip install -r scripts/requirements-dev.txt`; use `py -3 -m pip` on Windows). No Node or animation runtime is needed to install this text skill.

Clone once and keep the checkout at a stable location:

```sh
git clone https://github.com/91wallace/frontend-motion-skill.git
cd frontend-motion-skill
```

Windows PowerShell:

```powershell
./scripts/install.ps1 install --agent all
```

Linux / macOS:

```sh
bash scripts/install.sh install --agent all
```

Select individual agents with `--agent codex`, `--agent antigravity`, `--agent claude`, `--agent opencode` or `--agent hermes`. Repeat `--agent` to select several. Antigravity CLI and IDE share one installation. With no agent argument the default is all five agent families.

| Agent | Default global skill root | Project root |
| --- | --- | --- |
| Codex CLI | `~/.agents/skills` | `.agents/skills` |
| Antigravity CLI / IDE | `~/.gemini/config/skills` | `.agents/skills` |
| Claude Code | `~/.claude/skills` | `.claude/skills` |
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` |
| Hermes Agent | `~/.hermes/skills` | `.hermes/skills` |

Each root receives `frontend-motion/`. `--project /path/to/repository` selects project scope; run the agent from that project. For example:

```sh
bash scripts/install.sh install --agent all --project /path/to/repository
bash scripts/install.sh status --agent all --dry-run
bash scripts/install.sh install --agent codex --copy
bash scripts/install.sh install --agent hermes --target hermes=/path/to/profile/skills
```

The same arguments work with `./scripts/install.ps1` and `python scripts/install.py`. On Windows use quoted Windows paths and `py -3 scripts/install.py` if preferred.

Links point to the canonical checkout. Where symlinks are unavailable, the installer falls back to a managed copy; `--copy` forces this mode. Copy manifests enable synchronization and detect local modifications. Rerunning installation is idempotent. Existing foreign or modified installations are preserved and reported; back them up and resolve the collision explicitly rather than forcing overwrite. Only this skill's verified installation leaf is removed. Other skills and agent settings are untouched.

OpenCode can reuse `.agents/skills` or `.claude/skills`; Hermes can reuse project `.agents/skills` and configured external roots. The installer avoids creating an additional native installation when a recognized copy exists or is planned. A universal installation still exposes the same skill through both Codex and Claude compatibility roots to OpenCode; these required roots share identical content. Divergent copies stop preflight with a diagnostic. Installing globally and per project at the same time is intentionally left to the user; agent precedence applies.

## Profiles and alternate locations

The installer honors `CLAUDE_CONFIG_DIR`, `HERMES_HOME`, `XDG_CONFIG_HOME`, `OPENCODE_CONFIG_DIR` and `OPENCODE_CONFIG`. It inspects OpenCode JSON/JSONC local skill sources (array and legacy `skills.paths`) and Hermes `skills.create_dir` / `skills.external_dirs`, reusing an existing installation there. It detects existing Antigravity CLI legacy `~/.gemini/antigravity-cli/skills`, `~/.gemini/skills` and IDE `~/.gemini/antigravity/skills` roots. For one installation shared by CLI and IDE prefer the current default root.

Codex's documented user skill root is `~/.agents/skills`, independent of `CODEX_HOME` config profiles. Profile selection should happen before installation: set the agent's documented environment variable, or pass `--target AGENT=SKILLS_ROOT` for a root already configured for discovery. `--target` does not make an arbitrary folder discoverable. The installer does not guess an inactive profile or edit configuration, enterprise policy, trust stores, plugins, URL catalogs or discovery manifests. For complex Antigravity manifests, OpenCode sources or external Claude `--add-dir` setups, inspect the agent's active sources and pass that directory explicitly. Use `status --dry-run` to review the selected destinations.

Hermes project discovery requires a Git root and `hermes skills trust` from that project; this installer does not silently grant trust. Reload/restart the agent after installation; Antigravity CLI also supports `/skills reload`. Custom paths and agent security/version settings can affect discovery.

## Update and uninstall

```sh
git pull --ff-only
bash scripts/install.sh update --agent all
bash scripts/install.sh uninstall --agent all
```

Windows: substitute `./scripts/install.ps1` for `bash scripts/install.sh`. Repeat the same `--project` / `--target` and profile environment used at installation. Symlinks reflect checkout changes immediately; copies synchronize on update. Uninstall before moving/removing the checkout: link ownership is checked against its canonical source. User-edited managed copies are preserved on update and uninstall; save your edits and restore the original files/manifest or remove that specific backed-up installation manually. No cleanup of unrelated directories is performed.

## Invoke

| Agent | Invocation |
| --- | --- |
| Codex CLI | `$frontend-motion Animate the existing drawer; preserve its design.` |
| Antigravity CLI / IDE | `/frontend-motion Animate the existing drawer; preserve its design.` |
| Claude Code | `/frontend-motion Animate the existing drawer; preserve its design.` |
| OpenCode | Ask: `Use the frontend-motion skill to animate the existing drawer.` |
| Hermes Agent | `/frontend-motion Animate the existing drawer; preserve its design.` |

Examples: “Add an interruptible spring to the cart drawer and retain Escape/focus handling”; “Refactor these tabs to a shared selection indicator without changing colors”; “Optimize the mobile scroll reveal and honor reduced motion”; “Integrate this licensed local Rive icon using its state machine.” Missing vector assets are reported with an exact expected path and a static fallback; an absent asset is never presented as finished.

## Validate and compatibility evidence

```sh
python -m pip install -r scripts/requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py' -v
python scripts/validate.py --links
```

`--links` performs network checks and reports remote failures as warnings (CDNs, login walls and rate limits can block automation). `--strict-links` makes any such failure fatal. Structural/YAML/local-reference failures always fail. The GitHub Actions matrix runs Windows, Linux and macOS validation, isolated installer lifecycle tests and wrapper smoke tests; Linux also audits external links. See [validation evidence](docs/validation.md) for actual execution results and agent limitations. A text format compatibility claim is not a claim of successful runtime testing.

Official compatibility sources consulted on 2026-12-09: [Agent Skills specification](https://agentskills.io/specification), [Codex skills](https://developers.openai.com/codex/skills/), [Antigravity skills](https://antigravity.google/docs/skills/), [Antigravity discovery](https://antigravity.google/docs/customization-discovery/), [Claude skills](https://code.claude.com/docs/en/skills), [Claude settings](https://code.claude.com/docs/en/settings), [OpenCode skills](https://opencode.ai/docs/skills/), [OpenCode config](https://opencode.ai/docs/config/) and [Hermes skills](https://hermesagent.com/docs/user-guide/features/skills).

## License

[MIT](LICENSE) covers this skill, scripts and original documentation. No third-party catalog code or animation assets are bundled. Individual snippets, runtimes and marketplace assets retain their own terms; check each selected item and preserve required notices. Free access does not imply MIT licensing or unrestricted redistribution.
