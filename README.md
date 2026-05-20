# Marketing Management 16e Framework Skill

This package turns *Marketing Management, 16th edition* into a copyright-safe marketing decision framework.

It is designed for:

- founders choosing a market and position
- marketing managers diagnosing growth, brand, pricing, or channel issues
- product teams turning customer value into offers and campaigns
- operators building marketing metrics dashboards

It is not a textbook replacement, source outline, study pack, answer-key pack, or ordered walkthrough.

## Package Contents

- `SKILL.md`: runtime instructions and problem routing.
- `references/frameworks/`: public decision frameworks.
- `references/templates/`: reusable output templates.
- `references/research/`: source-boundary notes, inventory, modernization notes, and manual risk review.
- `release-manifest.md`: distribution boundary for non-public build-time notes.
- `scripts/`: strict validators.
- `tests/fixtures/prompts/`: unsafe and positive prompt regression fixtures.

## Release Gate

Before distribution, run:

```bash
python3 scripts/merge_marketing_research.py . --strict
python3 scripts/quality_check_marketing_framework.py . --strict
```

Both commands must exit `0`.

## Operating Boundary

Public artifacts are organized by decision jobs, not by source order. The skill should produce original marketing decision artifacts such as briefs, diagnostics, plans, and metrics dashboards.
