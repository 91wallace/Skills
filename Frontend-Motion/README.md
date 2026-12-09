![Frontend Motion — accessible React and Next.js animation engineering for AI agents](assets/banner.svg)

# Frontend Motion — Frontend Animation for AI Agents

Create, implement, refactor and optimize animations inside existing interfaces. A focused Agent Skill for React Animation, Next.js Animation and stack-aware UI microinteractions, distributed through the [Skills monorepo](../README.md).

[![License](https://img.shields.io/github/license/91wallace/Skills?cacheSeconds=60)](LICENSE)
[![Skill version](https://img.shields.io/github/v/tag/91wallace/Skills?filter=frontend-motion%2Fv*&label=frontend-motion)](https://github.com/91wallace/Skills/releases)
[![CI](https://github.com/91wallace/Skills/actions/workflows/validate.yml/badge.svg)](https://github.com/91wallace/Skills/actions/workflows/validate.yml)
[![Installer compatibility](https://img.shields.io/github/actions/workflow/status/91wallace/Skills/validate.yml?label=cross-platform%20installers)](../docs/validation.md)

[Install](#install) · [Demo](#see-the-implementation) · [Workflow](#how-the-skill-works) · [Compatibility](#agent-compatibility) · [Examples](#usage-examples) · [Português](README.pt-BR.md)

## The problem

An animation snippet can look right in isolation and still break focus, change a component's layout, add unnecessary dependencies or leave stale state when interrupted. Frontend Motion gives an agent a bounded implementation workflow: inspect the existing component, reuse its conventions, select an appropriate pattern, implement it and verify the actual behavior.

The outcome is a code change in the requested component. Visual identity, colors, layout, public APIs and business logic stay within the user's scope. The skill does not turn an animation request into a redesign or automatically activate other skills.

## See the implementation

![Browser-captured Motion React demo showing layoutId tabs, an interruptible spring drawer and live status feedback](assets/motion-demo.gif)

This recording comes from [real React source](examples/motion-lab/src.jsx), not a mockup. The lab uses `motion/react`, a `{ type: "spring", stiffness: 300, damping: 24 }` baseline, `AnimatePresence`, a shared tab indicator and keyboard-operable controls. Its reduced-motion handling also listens for preference changes while the page is open.

[Static alternative](assets/demo-poster.png) · [Run the lab](examples/motion-lab/README.md) · [Capture provenance](docs/demonstrations.md) · [Browser tests](examples/motion-lab/tests/interactions.spec.js)

The drawer is deliberately non-modal; it does not demonstrate a focus trap or claim to be a complete production dialog primitive. Browser tests cover its actual semantics. The recording is not a frame-rate benchmark, an audit certification or a guarantee of output from every agent.

## Install

From the monorepo root, using Git, Python 3.10+ and PyYAML:

```sh
git clone https://github.com/91wallace/Skills.git
cd Skills
```

Windows PowerShell:

```powershell
py -3 -m pip install -r scripts/requirements-dev.txt
./scripts/install.ps1 install --skill frontend-motion --agent all
```

Linux / macOS:

```sh
python3 -m pip install -r scripts/requirements-dev.txt
bash scripts/install.sh install --skill frontend-motion --agent all
```

Choose one agent with `--agent codex`, `claude`, `antigravity`, `opencode` or `hermes`. Use `--project /path/to/repository` for project scope, or `--copy` to force a managed copy instead of a link. Node is only required to run the optional lab. [Full installation, update, uninstall and migration guide](../docs/installation.md).

## Agent compatibility

Frontend Motion can be installed as **Codex Skills, Claude Code Skills, Antigravity Skills, OpenCode Skills and Hermes Agent Skills** without duplicating its instructions. Agents use their own available file, shell, web, registry and MCP tools; no proprietary API or paid service is required by the skill.

| Agent | Invoke | Actual evidence |
| --- | --- | --- |
| Codex CLI | `$frontend-motion` | Discovery/expansion confirmed; reference reads blocked by the recorded CLI approval environment |
| Claude Code | `/frontend-motion` | Official discovery format documented; runtime not tested |
| Antigravity CLI | `/frontend-motion` | Discovery, slash expansion and reference reading tested |
| Antigravity IDE | `/frontend-motion` | Shared global/project paths documented; runtime not tested |
| OpenCode | `Use the frontend-motion skill…` | Official discovery documented; runtime not tested |
| Hermes Agent | `/frontend-motion` | Official skill support documented; runtime not tested |

The source folder is `Frontend-Motion/`; installed folder and invocation name are always `frontend-motion`. [Compatibility evidence and official sources](../docs/validation.md) qualify these claims. The badge reflects installer validation, not runtime certification of all agents.

## Technologies and animation patterns

| Stack | Selection strategy |
| --- | --- |
| React / Next.js, JavaScript / TypeScript | Keep existing component boundaries and types; isolate Motion interactions behind narrow App Router client boundaries |
| Motion React / Framer Motion | Reuse installed versions, spring settings and hooks; coordinate presence and shared layout without imposing a migration |
| Tailwind CSS | Preserve existing tokens/utilities and static class discovery; avoid broad transition utilities |
| CSS animations/transitions | Prefer for simple state changes when no orchestration library is needed |
| Web Animations API | Feature-detected imperative effects with cancellation, cleanup and current-state reversal |
| Rive / Lottie | Licensed real `.riv` / `.json` assets through `@rive-app/react-canvas` / `lottie-react`, with static fallbacks |

Covered patterns: drawers, accordions, dialogs, popovers, page transitions, dropdowns, tooltips, cards, lists, tables, buttons, tabs, skeletons, loaders, icons, notifications, drag/swipe, scroll, state/entry/exit transitions, vectors and shared components. [Pattern reference](references/animation-patterns.md).

## Animation catalogs

| Source | Useful for |
| --- | --- |
| [Motion Examples](https://motion.dev/examples) | Free spring, gesture, scroll and layout examples |
| [Motion React documentation](https://motion.dev/docs/react) | Installed-version API verification and integration guidance |
| [Motion Primitives](https://motion-primitives.com/) | Small composable interaction patterns |
| [React Bits](https://reactbits.dev/) | Expressive components; JS/TS and CSS/Tailwind variants |
| [Magic UI](https://magicui.design/docs/components) | Text reveals, highlights, borders and interactive cards |
| [Aceternity UI](https://ui.aceternity.com/components) | Rich interaction patterns adapted into an existing design |
| [Rive Marketplace](https://rive.app/marketplace/) | Vector state machines and interactive assets |
| [LottieFiles](https://lottiefiles.com/free-animations/) | Free vector loaders, icons and feedback animations |

Selection considers fit, compatibility, mobile cost and the exact item's license. Paid/gated content is not required. If a relevant licensed example or research tool is unavailable, the agent can write an original implementation and report that limitation. [Source policy](references/sources.md).

## How the skill works

```mermaid
flowchart LR
    A[Identify component] --> B[Inspect stack and reusable motion]
    B --> C[Research relevant free examples]
    C --> D[Select by fit, cost and license]
    D --> E[Adapt and implement in code]
    E --> F[Check interaction, accessibility and performance]
    F --> G[Report changes and actual evidence]
```

The [entrypoint](SKILL.md) holds the workflow and scope. [Sources](references/sources.md), [patterns](references/animation-patterns.md) and [performance](references/performance.md) are separate references loaded only for the task. The README, demonstration media and development dependencies do not become mandatory agent context. This is progressive context loading by structure; no measured token-saving claim is made.

## Performance and accessibility

- Prefer `transform` and `opacity`; evaluate `clip-path` paint cost instead of assuming GPU acceleration.
- Avoid per-frame React state and repeated geometry writes. Keep blur static when possible; preserve virtualization and bound concurrent effects on mobile.
- Preserve native semantics, keyboard equivalents, focus restoration and existing accessible primitives.
- Honor reduced motion, including changes during the session. Disable spatial/decorative motion while keeping immediate state feedback.
- Treat interruption, reversal, cancellation and unmounting as normal paths; clean up observers, listeners and runtime handles.
- Use real licensed vector assets. If an asset is missing, report its exact path and retain a working static fallback.

[Performance and accessibility reference](references/performance.md). These are implementation requirements, not claims of guaranteed compositing, universal frame rates or a completed audit of a user's application.

## Usage examples

```text
$frontend-motion Add an interruptible spring to the cart drawer.
Preserve its design, Escape handling and focus restoration.
```

```text
/frontend-motion Refactor the existing tabs to use a shared selection
indicator with layoutId. Preserve colors, keyboard navigation and API.
```

```text
Use frontend-motion to optimize this mobile scroll reveal.
Reuse our hooks, honor reduced motion and implement the change in code.
```

```text
/frontend-motion Integrate our licensed /assets/status.riv icon.
Use the existing Rive runtime and provide a static reduced-motion state.
```

## Validation and technical decisions

Shared infrastructure validates the package and installation paths. The lab adds browser-level evidence for drawer reversal/focus, arrow-key tabs, live feedback, dynamic reduced motion and mobile overflow. [Run those checks](examples/motion-lab/README.md) and inspect [recorded evidence](docs/demonstrations.md).

The code demonstrates a practical boundary between agent engineering and frontend engineering: a portable task policy, a stack-aware implementation, testable accessibility behavior and cross-platform distribution. Architecture and CI details live in the [monorepo](../README.md#architecture), keeping this skill independent from any target application.

## Roadmap and contribution

Next work should extend interaction tests for demonstrated patterns, add real agent runtime smoke tests when available and refine references against supported library versions. Additional examples should address a concrete animation problem and include reproducible source; there is no commitment to ship every catalog component.

See the shared [contribution guide](../CONTRIBUTING.md). Versions are independent through `metadata.version`, [CHANGELOG.md](CHANGELOG.md) and `frontend-motion/v<version>` release tags. Documentation changes do not silently change the skill's invocation contract.

## License

[MIT](LICENSE) for original instructions, references, lab code and identity assets. The recording is generated from this repository's example. React, Motion, Vite, Playwright and all future reused external code/assets retain their own licenses. No Rive or Lottie marketplace assets are bundled, and free access does not establish redistribution permission.
