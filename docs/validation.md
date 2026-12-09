# Validation evidence / Evidências de validação

Date / Data: 2026-12-09. Evidence is updated from actual execution; no unavailable agent is marked as tested.

## Skills monorepo / Monorepo Skills

The current implementation discovers skill packages dynamically. Local validation passed with **15 Python tests** covering the prior lifecycle cases plus multiple discovered skills, selective installation/removal, all-plan preflight, legacy copy manifests, duplicate package names, exact deployed folder naming, duplicate YAML keys and broken anchors. The source package is now `Frontend-Motion/`; installed name remains `frontend-motion`. / A validação local passou com 15 testes Python, incluindo descoberta dinâmica, seleção múltipla e preservação de conteúdo.

The executable React/Motion lab passed **four Chromium interaction tests**: interrupted drawer/focus restoration, keyboard tabs/live feedback, dynamic reduced-motion preference changes and mobile overflow. The Vite production build passed. Source and capture method are documented in [English](../Frontend-Motion/docs/demonstrations.md) and [Portuguese](../Frontend-Motion/docs/demonstrations.pt-BR.md). These tests do not constitute a complete accessibility audit or performance benchmark. / Quatro testes reais passaram no Chromium; não equivalem a auditoria completa ou benchmark.

The monorepo installer was also exercised in a fresh temporary Git project: its deployed `frontend-motion/` package passed skill-creator quick validation, then Antigravity CLI discovered and expanded `/frontend-motion`, read SKILL.md, the relevant pattern sections and Status.jsx without modifying files. This rechecks the new distribution path rather than relying only on the previous repository's smoke test. / A instalação do monorepo e a descoberta/leitura no Antigravity CLI foram novamente verificadas em projeto temporário.

The migrated monorepo passed [GitHub Actions run 48419328494](https://github.com/91wallace/Skills/actions/runs/48419328494), commit `75fe9b3`: **all 15 Python tests on Windows, Ubuntu and macOS 15 Intel**, wrapper checks, package/link validation, and a separate Linux job with the production Vite build and **all four Chromium tests**. Windows CI exposed an interpreter-selection issue; both wrappers now select an available Python with PyYAML rather than assuming a launcher shares the active environment. Current Actions releases removed the obsolete Node 20 runtime warnings. The prior arm64 macOS queue did not provide a test result; the successful macOS evidence is specifically Intel. / A matriz do monorepo passou nos três sistemas, com 15 testes em cada um e quatro testes Chromium no job do exemplo. O teste macOS confirmado é Intel; a fila ARM anterior não é apresentada como teste bem-sucedido.

Local strict HTTP audit passed after publishing the monorepo, including all catalog URLs, official agent documentation and workflow/badge endpoints. The public GitHub README was inspected in Chromium: banner, badges and demonstration images loaded. Social-preview `og:image` still uses GitHub's generated image; a custom PNG is prepared but the web UI upload remains pending as documented in [social-preview.md](social-preview.md). / Links e imagens foram verificados; o Open Graph personalizado continua pendente de upload pela interface.

Official references consulted for the discovery adapters: [Agent Skills specification](https://agentskills.io/specification), [Codex](https://developers.openai.com/codex/skills/), [Antigravity skills](https://antigravity.google/docs/skills/), [Antigravity discovery](https://antigravity.google/docs/customization-discovery/), [Claude skills](https://code.claude.com/docs/en/skills), [Claude settings](https://code.claude.com/docs/en/settings), [OpenCode skills](https://opencode.ai/docs/skills/), [OpenCode configuration](https://opencode.ai/docs/config/) and [Hermes skills](https://hermesagent.com/docs/user-guide/features/skills).

## Predecessor distribution: local environment / Distribuição anterior

- Windows, Python 3.13.17, Codex CLI 0.175.0, Antigravity CLI available.
- Eight isolated installer tests: copy lifecycle/idempotence, shared-root deduplication, preservation of foreign/modified files, project scope/spaces, custom targets/dry-run, forced symlink fallback, platform link-or-copy lifecycle, stale-file synchronization, profile variables, legacy roots, external Hermes roots and divergent-copy protection.
- YAML is parsed with PyYAML; naming, supported fields, metadata types, description limits, folder match, required structure and local reference containment/existence are validated.
- Windows PowerShell and Git Bash wrappers are tested separately. Git Bash on Windows is not a substitute for native Linux/macOS CI.
- Local result: all 11 tests passed (8 installer tests, 1 wrapper lifecycle test covering PowerShell and Bash, 2 validator tests); skill-creator quick validation also passed. / Resultado local: 11 testes e validação rápida aprovados.

## Agent discovery / Descoberta nos agentes

| Agent | Actual status / Situação real |
| --- | --- |
| Codex CLI | PARTIAL: 0.175.0 discovered the project skill and expanded `$frontend-motion`. On-disk reads failed with `approval request failed` in noninteractive read-only mode, including a retry with never-approval requested. Reference loading and implementation were not verified. / Descoberta confirmada; leitura bloqueada pelo ambiente |
| Antigravity CLI | PASS: `/frontend-motion` expanded; agent read installed SKILL.md, animation-patterns.md and Toggle.jsx in a temporary Git project, selected CSS for a simple visibility change, preserved status semantics and described reduced motion. No files changed. / Descoberta, invocação e leitura confirmadas |
| Antigravity IDE | Not runtime tested; documented format/path compatibility only / Sem teste de execução |
| Claude Code | Executable unavailable; not runtime tested / Executável indisponível |
| OpenCode | Executable unavailable; not runtime tested / Executável indisponível |
| Hermes Agent | Executable unavailable; not runtime tested / Executável indisponível |

These smoke tests check discovery, invocation and reading of progressive references, not production animation quality or browser performance. The skill's animation workflow still requires validation within each target frontend project. / Os smoke tests verificam descoberta, invocação e leitura de referências; não comprovam desempenho de animações em projetos reais.

All eight permanent catalog URLs returned HTTP 200 in the local Python link audit. The browser search tool could not fetch Motion Primitives, but the direct HTTP check succeeded. After publication, `python scripts/validate.py --strict-links` passed for all 18 unique URLs, including the published repository. / Após publicação, a auditoria estrita passou para as 18 URLs, incluindo o repositório.

## Automated matrix / Matriz automatizada

The repository workflow validates on Windows, Ubuntu and macOS, including both wrappers where available. Published run results should be checked in GitHub Actions. Remote URLs are audited separately: blocked/rate-limited URLs are reported as warnings rather than silently treated as valid. / Consulte os resultados publicados no GitHub Actions; falhas remotas aparecem como avisos.

Confirmed PASS on all three native runners: [validation run 48363247007](https://github.com/91wallace/frontend-motion-skill/actions/runs/48363247007), commit `dac1eca`. Each ran all 11 tests, YAML/structure/reference validation and PowerShell smoke checks; Linux/macOS also ran the Bash smoke check. Linux completed its external link audit. / Aprovação confirmada nos três sistemas, com 11 testes em cada um. Agent executables were not installed in CI; this matrix validates distribution and installers, not agent runtime integration.
