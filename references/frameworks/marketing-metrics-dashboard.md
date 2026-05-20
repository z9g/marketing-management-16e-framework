---
id: marketing-metrics-dashboard
title: Marketing Metrics Dashboard
decision_job: Choose metrics that connect marketing activity to customer and business outcomes.
inputs:
  - business objective
  - customer journey or funnel
  - marketing activities
  - available data
  - decision cadence
diagnostic_question:
  - Which metrics will change the next marketing decision?
  - Are leading, lagging, and guardrail metrics separated?
method:
  - Define the decision cadence.
  - Map customer stages and business outcomes.
  - Select leading, lagging, and guardrail metrics.
  - Define interpretation rules and next actions.
output_artifact: Marketing metrics dashboard specification.
failure_mode:
  - Tracking vanity metrics without a decision rule.
  - Mixing brand, acquisition, retention, and revenue metrics without stage context.
evidence_label:
  - textbook_grounded
  - practitioner_synthesis
source_boundary: Original dashboard specification workflow; no source tables, cases, or source-order coverage.
source_ids:
  - pearson-official-toc
  - framework-schema
public: true
---

# Marketing Metrics Dashboard

## Use When

Use when the user needs to choose marketing KPIs, diagnose growth, or connect campaigns and customer behavior to business outcomes.

## Required Inputs

- Business objective
- Customer journey or funnel
- Marketing activities
- Available data sources
- Decision cadence
- Known constraints or attribution limits

## Diagnostic Questions

- What decision will this dashboard support?
- Which metrics are leading signals, lagging outcomes, and guardrails?
- What threshold triggers action?
- Which metric could be misleading without context?

## Method

1. Define the management decision and cadence.
2. Map journey stages to customer actions.
3. Select leading indicators, lagging outcomes, and guardrails.
4. Add interpretation rules and action thresholds.
5. Identify data gaps and next instrumentation work.

## Output Artifact

A dashboard specification with metric name, definition, source, cadence, owner, threshold, and decision action.

## Failure Modes

- Tracking metrics no one uses for decisions.
- Optimizing acquisition while ignoring retention or margin.
- Treating attribution estimates as certainty.
- Failing to separate activity metrics from outcome metrics.

## Evidence Boundary

Evidence labels: `textbook_grounded`, `practitioner_synthesis`. This is a management dashboard workflow, not source content.

## Prompt Hooks

- Choose marketing metrics for this plan.
- Build a dashboard for growth diagnosis.
- Which KPIs should marketing own?
- Our metrics do not explain the problem.
