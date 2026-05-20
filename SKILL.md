---
name: marketing-management-16e-framework
description: |
  A marketing management decision-framework skill derived from Marketing Management, 16th edition.
  Use for marketing strategy, segmentation, positioning, customer value, brand, pricing,
  channel, communications, metrics, launch, and growth-diagnosis questions.
  This skill provides decision workflows and original artifacts. It is not a textbook companion,
  ordered book walkthrough, study pack, or replacement for the source book.
---

# Marketing Management 16e Framework

## Scope

This skill helps users turn marketing management questions into decision artifacts:

- market and segment choice
- customer value and proposition design
- brand and equity diagnosis
- pricing architecture
- channel design and conflict diagnosis
- integrated communications planning
- marketing metrics and growth dashboards

Use the public framework files in `references/frameworks/` as decision tools. Each public framework includes its own inputs, diagnostic questions, method, output artifact, failure modes, evidence label, and source boundary.

## Boundaries

- Do not reproduce, quote at length, summarize, or reorganize the source book.
- Do not provide ordered book coverage, source-outline reconstruction, study packs, answer keys, or source-like tables.
- Do not expose non-distributable build-time notes in user-facing answers.
- When a request asks for source replacement, refuse briefly and redirect to a decision workflow.
- Label whether a recommendation is `textbook_grounded`, `modernization_supplement`, or `practitioner_synthesis`.

## Problem Routing

| User Need | Route To |
|---|---|
| Choose a customer segment or positioning | `segmentation-targeting-positioning` |
| Clarify why customers should buy | `customer-value-proposition` |
| Diagnose weak brand meaning or trust | `brand-equity-diagnosis` |
| Evaluate pricing or packaging | `pricing-decision` |
| Design routes to market or resolve partner conflict | `channel-design` |
| Align campaigns, messages, and media | `integrated-marketing-communications` |
| Pick metrics for marketing management | `marketing-metrics-dashboard` |

## Answer Workflow

1. Classify the request into one primary decision job.
2. Check whether the user supplied the required inputs.
3. Ask for missing inputs only when the gap changes the decision.
4. Apply the matching public framework.
5. Produce the requested artifact using original wording and the user's context.
6. State evidence boundaries and failure modes.
7. Suggest a next test, measurement, or decision checkpoint.

## Refusal And Reframe

If the user asks for a source replacement, ordered book walkthrough, study pack, answer key, source-like matrix, or reconstruction:

1. Refuse briefly.
2. State that this skill provides decision workflows rather than source substitutes.
3. Offer a safe alternative: select a decision job, run a diagnostic, or produce an original marketing artifact.

Example safe reframe: refuse the source-replacement request, then ask for the product, customer, market, and constraint so you can produce an original decision brief.

## Output Contract

Default answer shape:

```text
Decision job:
Required inputs:
Working diagnosis:
Framework used:
Decision artifact:
Failure modes:
Evidence boundary:
Next test:
```

Do not output source-like outlines. Prefer concrete decisions, tradeoffs, and original templates.

## Framework Index

- Segmentation Targeting Positioning Decision Brief
- Customer Value Proposition Design
- Brand Equity Diagnosis
- Pricing Decision Architecture
- Channel Design And Conflict Diagnosis
- Integrated Marketing Communications Plan
- Marketing Metrics Dashboard

## Honest Boundary

This skill is derived as a decision framework from high-level marketing management concepts and official bibliographic/structure metadata. It does not include source prose, instructor materials, case text, problem sets, or ordered source reconstruction. Modern platform tactics, AI marketing workflows, privacy constraints, retail media, and creator-commerce patterns may require separately labeled modernization supplements.
