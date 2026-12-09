![Skills — cross-agent AI Agent Skills collection with shared installation tooling](docs/assets/banner.svg)

# Skills — Cross-Agent AI Agent Skills

Independent, reusable skills for AI-assisted development. One canonical implementation per skill, shared cross-platform tooling, and explicit compatibility evidence.

[![MIT license](https://img.shields.io/github/license/91wallace/Skills?cacheSeconds=60)](LICENSE)
[![CI](https://github.com/91wallace/Skills/actions/workflows/validate.yml/badge.svg)](https://github.com/91wallace/Skills/actions/workflows/validate.yml)
[![Latest release](https://img.shields.io/github/v/release/91wallace/Skills?label=release)](https://github.com/91wallace/Skills/releases)
[![Installer compatibility](https://img.shields.io/github/actions/workflow/status/91wallace/Skills/validate.yml?label=cross-platform%20installers)](docs/validation.md)
[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skills-open_standard-687b55)](https://agentskills.io/specification)

[Quick start](#quick-start) · [Skill catalog](#skill-catalog) · [Architecture](#architecture) · [Compatibility](#cross-agent-compatibility) · [Documentation](#documentation) · [Português](README.pt-BR.md)

## Why this collection exists

Useful agent workflows often become tied to one tool, scattered prompt files or a single application. This collection packages focused engineering guidance as independent **AI Agent Skills**: portable instructions, supporting references loaded only when needed, and reproducible installation across agents.

The first package addresses frontend animation. The shared infrastructure handles discovery, installation and validation; the skill owns animation decisions. That separation lets new skills evolve without duplicating installers or expanding unrelated agent context.

## Skill catalog

| Skill | What it implements | Version | Documentation |
| --- | --- | --- | --- |
| **[Frontend Motion](Frontend-Motion/README.md)** | Frontend animation, React/Next.js transitions, Motion React springs, UI microinteractions and accessibility | `1.0.0` | [English](Frontend-Motion/README.md) · [Português](Frontend-Motion/README.pt-BR.md) |

This is the complete current catalog. The installer discovers immediate child folders containing `SKILL.md`; future packages need no hardcoded installer registration. Run `python scripts/install.py list` to inspect the live catalog.

## Real implementation, visible behavior

![Real React animation demonstration: shared tab indicator, reversible spring drawer and accessible button state feedback](Frontend-Motion/assets/motion-demo.gif)

Captured from the [executable React + Motion lab](Frontend-Motion/examples/motion-lab/README.md), with source and browser tests committed alongside it. [Static preview](Frontend-Motion/assets/demo-poster.png) · [WebM recording](Frontend-Motion/assets/motion-demo.webm) · [Capture method](Frontend-Motion/docs/demonstrations.md). This is a scripted real-time browser recording, not a performance benchmark or proof of every agent's runtime behavior.

## Quick start

Requirements: **Git, Python 3.10+ and PyYAML**. Node is needed only for the optional React lab.

```sh
git clone https://github.com/91wallace/Skills.git
cd Skills
```

**Windows PowerShell**

```powershell
py -3 -m pip install -r scripts/requirements-dev.txt
./scripts/install.ps1 install --skill frontend-motion --agent all
```

**Linux / macOS**

```sh
python3 -m pip install -r scripts/requirements-dev.txt
bash scripts/install.sh install --skill frontend-motion --agent all
```

Install everything available with `--skill all`. Select one agent with `--agent codex`, `claude`, `antigravity`, `opencode` or `hermes`; repeat either flag for subsets. Add `--project /path/to/repository` for project scope. Review destinations before writing with `status --dry-run`.

```sh
bash scripts/install.sh list
bash scripts/install.sh install --skill all --agent all
bash scripts/install.sh update --skill frontend-motion --agent all
bash scripts/install.sh uninstall --skill frontend-motion --agent all
```

On Windows substitute `./scripts/install.ps1`. Run `git pull --ff-only` before updating. [Installation guide](docs/installation.md) covers paths, profiles, symlinks, copy fallback, collision protection, version pinning and migration from the previous repository.

## Cross-agent compatibility

| Agent | Invocation for Frontend Motion | Evidence |
| --- | --- | --- |
| **Codex CLI** | `$frontend-motion` | Discovery/invocation confirmed; on-disk reading blocked in the recorded CLI environment |
| **Claude Code** | `/frontend-motion` | Documented format/path support; runtime not tested |
| **Antigravity CLI** | `/frontend-motion` | Discovery, expansion and reference reading tested |
| **Antigravity IDE** | `/frontend-motion` | Documented shared installation path; runtime not tested |
| **OpenCode** | Ask to use `frontend-motion` | Documented discovery support; runtime not tested |
| **Hermes Agent** | `/frontend-motion` | Documented skill support; runtime not tested |

Shared installation adapters target all five agent families. This does not imply equivalent agent permissions, tooling or successful runtime testing. The compatibility badge reflects installer CI. [Evidence and official documentation](docs/validation.md) distinguish distribution tests from agent smoke tests.

## Architecture

```text
Skills/
├── Frontend-Motion/
│   ├── SKILL.md              # name: frontend-motion; metadata.version
│   ├── references/           # Sources, animation patterns, performance
│   ├── README.md / README.pt-BR.md
│   ├── CHANGELOG.md / LICENSE
│   ├── assets/               # Identity and real demonstration captures
│   ├── docs/                 # Reproduction and evidence
│   └── examples/motion-lab/  # Working React implementation + browser tests
├── scripts/                  # Shared discovery, lifecycle, validation, tests
├── docs/                     # Installation, architecture and evidence
└── .github/workflows/        # Multi-OS validation + browser example checks
```

```mermaid
flowchart LR
    A[Skill folders with SKILL.md] --> B[Discover and validate metadata]
    B --> C[Select skills and agents]
    C --> D[Preflight existing destinations]
    D --> E[Canonical symlink or managed copy]
    E --> F[Agent discovers skill by name]
    F --> G[Load instructions when relevant]
    G --> H[Read only task-specific references]
    H --> I[Implement and validate in target project]
```

**Key decisions:**

- **One source, thin adapters.** Bash and PowerShell delegate to one Python engine; instructions do not fork per agent.
- **Discovery from package metadata.** The title-cased source folder is a repository convention. Installation maps it to the exact lowercase frontmatter name required by the Agent Skills Standard.
- **Progressive context loading.** Agents see metadata first, instructions when activated, and specialized references only for the current task. Repository docs and demo dependencies are not automatically injected into prompts.
- **Defensive lifecycle.** Hash manifests identify edited copies; preflight protects foreign content; updates stage replacements and preserve unrelated skills/configuration.
- **Independent evolution.** Each skill owns `metadata.version`, `CHANGELOG.md` and releases tagged `<skill-name>/v<version>`. Shared tooling evolves through ordinary repository commits. [Versioning and tradeoffs](docs/architecture.md).

## Engineering quality

| Concern | Concrete implementation | Verifiable artifact |
| --- | --- | --- |
| AI agent engineering | Scoped instructions and on-demand references | [Frontend Motion entrypoint](Frontend-Motion/SKILL.md) |
| Software architecture | Independent packages, shared discovery/lifecycle | [Discovery engine](scripts/skills.py) |
| DX and cross-platform integration | Same CLI arguments in Bash/PowerShell, symlink/copy fallback | [Installer](scripts/install.py) |
| Automation and CI/CD | Windows/Linux/macOS matrix and real browser interactions | [Workflow](.github/workflows/validate.yml) |
| Performance and accessibility | Transform-first patterns, interruption, keyboard and live reduced-motion example | [Example tests](Frontend-Motion/examples/motion-lab/tests/interactions.spec.js) |
| Open source maintenance | Bilingual docs, per-skill changes, reproducible captures, licensing boundaries | [Contribution guide](CONTRIBUTING.md) |

These are design decisions and testable artifacts, not claims of production adoption, universal frame rates or measured token savings.

## Validation

```sh
python -m pip install -r scripts/requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py' -v
python scripts/validate.py --links
```

Validation checks discovered packages, YAML, names, versions, local paths, Markdown anchors and SVG assets. Isolated tests exercise installation, updates, uninstall, shared-root reuse, profile paths, preservation and multi-skill selection. The CI matrix runs on Windows, Ubuntu and macOS; the React lab has a separate Chromium build/test job. Remote URL errors are warnings with `--links`, fatal with `--strict-links`.

## Roadmap

- Improve cross-agent smoke-test coverage when those agents and credentials are available.
- Extend meaningful interaction and accessibility checks as animation patterns are added.
- Keep discovery paths aligned with official agent documentation.
- Accept additional independent skills only with a concrete use case, bilingual documentation and validation.

No placeholder skill packages or scheduled release promises are included.

## Documentation

- [Frontend Motion](Frontend-Motion/README.md): React Animation, Next.js Animation, Motion/Framer Motion and supported catalogs.
- [Install and migrate](docs/installation.md) · [Português](docs/installation.pt-BR.md).
- [Architecture and versioning](docs/architecture.md) · [Português](docs/architecture.pt-BR.md).
- [Validation evidence](docs/validation.md) · [Contribution guide](CONTRIBUTING.md) · [Português](CONTRIBUTING.pt-BR.md).
- [Social preview asset and publishing instructions](docs/social-preview.md).

## License

[MIT](LICENSE) for original skill instructions, scripts, documentation and demo code. Third-party libraries and selected catalog assets retain their own licenses. No marketplace assets are bundled. See each skill's source/licensing guidance before adapting external material.
