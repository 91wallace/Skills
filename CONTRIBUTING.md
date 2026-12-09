# Contributing

[Português](CONTRIBUTING.pt-BR.md)

Contributions should solve a concrete agent workflow or improve an existing one. Open an issue to discuss broad behavior changes; small fixes can go directly to a pull request. Never include secrets, private project data, personal machine paths or copied assets with unclear licensing.

## Work locally

1. Fork/clone the repository and create a focused branch.
2. Install shared Python dependencies with `python -m pip install -r scripts/requirements-dev.txt`.
3. Keep each skill's instructions canonical. Do not introduce agent-specific duplicates or mandatory proprietary tools.
4. Run `python scripts/validate.py` and `python -m unittest discover -s scripts -p 'test_*.py' -v`.
5. Run the affected skill's example checks when its executable code changes. [Frontend Motion lab](Frontend-Motion/examples/motion-lab/README.md).
6. Update English and Portuguese documentation together. Describe actual tests and material limitations in the PR.

## Add or evolve a skill

Use an immediate root folder containing `SKILL.md`, `README.md`, `README.pt-BR.md`, `CHANGELOG.md` and `LICENSE`, plus only the references/resources the skill needs. The frontmatter `name` is lowercase kebab-case and globally unique; `metadata.version` is a quoted semantic version. Match source folder spelling case-insensitively; installed folders must match the name exactly. Discovery is automatic, but update both root catalog tables for human readers.

Keep the entrypoint concise and load specialized references progressively. Add tests for observable behavior or fragile lifecycle invariants. Test fixtures for extra skills belong only in temporary directories; do not commit fictional packages. Bump the affected skill's version when its behavior/contract changes and record that change in its changelog. Release tags follow `<skill-name>/v<version>`.

## Demonstrations and evidence

Commit the real implementation and reproduction commands before claiming a demo. Keep media small, provide a static alternative and disclose capture methodology. Do not invent users, downloads, benchmarks, accessibility certification or agent runtime results. Distinguish official documentation from executed tests.

## License

Contributions are provided under [MIT](LICENSE), with required third-party notices retained. Check the exact source and license before adapting examples; marketplace visibility is not permission to redistribute.
