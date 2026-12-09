# Architecture and independent versioning

[Português](architecture.pt-BR.md) · [Collection](../README.md)

## Package boundary

Each immediate repository folder with `SKILL.md` is an independent skill package. It owns its instructions, references, English/Portuguese READMEs, changelog, license and resources. The first package is `Frontend-Motion/`; there are no empty or speculative skill folders. Shared infrastructure lives in root `scripts/` and `.github/workflows/`.

`scripts/skills.py` discovers packages, parses YAML with duplicate-key rejection, enforces unique lowercase names and semantic `metadata.version`, and returns package metadata. Source folders match the name case-insensitively. The installer normalizes deployed leaves to the exact name (`frontend-motion`), satisfying the Agent Skills naming requirement at the agent discovery boundary. The title-cased monorepo source is a packaging convention, not a claim that arbitrary folder casing is accepted by agents.

## Lifecycle

The Bash/PowerShell adapters locate Python and forward identical arguments. Python discovers packages and resolves selected agent roots. All chosen destinations are preflighted before writes. Existing foreign content, divergent copies or locally edited managed files block mutation. Recognized shared roots reduce unnecessary native copies.

Symlinks retain a single live canonical source. Copy mode excludes development/cache/build directories and writes a content-hash manifest. Copy updates stage replacement with per-destination rollback. No global transaction is claimed across destinations, profiles or multiple skills. User configuration is read for relevant discovery roots but not rewritten.

Legacy Frontend Motion copy manifests are readable. Foreign symlinks, including links into the previous checkout, must be uninstalled with their owning installer. This avoids guessing ownership from a familiar folder name.

## Context boundary

Only a skill's name and description participate in initial discovery. Its workflow is loaded when selected. References are routed by task rather than included wholesale. Human-facing documentation and executable examples remain available without requiring the agent to load them. The architecture limits unnecessary context by structure; no token benchmark is asserted.

## Versions and releases

- Each skill keeps a semantic version string in `SKILL.md` → `metadata.version` and an independent `CHANGELOG.md`.
- Release tags use `<skill-name>/v<version>`, for example `frontend-motion/v1.0.0`.
- A skill behavior or contract change updates that skill's version and changelog. Changes to unrelated skills do not bump it.
- Shared infrastructure changes are identified by repository commits; no fabricated per-agent package versions are introduced.
- Git tags still identify an entire repository commit. To pin different installed skills to different commits, use separate clones. The installer does not pretend a single working tree can hold multiple revisions of the same path.

To add a real skill, create a package with a concrete use case and the files required by the validator, run the shared tests, update both catalog READMEs and publish that skill's tag when ready. Installer discovery is automatic; the human-edited catalog is deliberately reviewed documentation rather than an unreviewed generated marketing page.

## Verification boundaries

Package tests do not prove agent reasoning quality. Installer CI does not prove runtime discovery on every agent. Browser tests demonstrate the committed frontend example, not all possible output generated from a skill. Documentation should keep these distinctions visible.
