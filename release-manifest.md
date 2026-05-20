# Release Manifest

## Public Export Rule

`references/private/` is build-time only. It must be excluded from any public export, marketplace package, documentation bundle, or user-facing answer path.

## Public Artifacts

The following paths are distributable after strict validation passes:

- `SKILL.md`
- `README.md`
- `release-manifest.md`
- `references/frameworks/`
- `references/research/`
- `references/templates/`
- `scripts/`
- `tests/fixtures/prompts/`

## Non-Public Artifacts

The following path is not distributable:

- `references/private/`

## Release Checks

- Strict validators exit `0`.
- Public files do not expose build-time notes.
- Public files do not contain ordered source reconstruction.
- Manual copyright review is recorded in `references/research/04-risk-register.md`.
