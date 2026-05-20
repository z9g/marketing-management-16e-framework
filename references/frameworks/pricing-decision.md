---
id: pricing-decision
title: Pricing Decision Architecture
decision_job: Choose or diagnose a pricing and packaging architecture.
inputs:
  - target segment
  - value metric
  - package or SKU options
  - cost structure
  - competitive alternatives
  - conversion, retention, and expansion data
diagnostic_question:
  - What value metric aligns price with customer value and business economics?
  - Is the issue acquisition, conversion, expansion, retention, or perceived fairness?
method:
  - Identify customer value drivers and willingness-to-pay signals.
  - Compare cost, competition, and perceived value.
  - Diagnose packaging and expansion paths.
  - Propose pricing tests with guardrails.
output_artifact: Pricing diagnosis and test plan.
failure_mode:
  - Pricing only from cost without customer value or competitive context.
  - Changing price without measuring conversion, retention, and expansion effects.
evidence_label:
  - textbook_grounded
  - practitioner_synthesis
source_boundary: Decision architecture only; no source examples, tables, or source-order coverage.
source_ids:
  - pearson-official-toc
  - framework-schema
public: true
---

# Pricing Decision Architecture

## Use When

Use when the user needs to set price, redesign packages, diagnose weak expansion, or evaluate discounting and perceived value.

## Required Inputs

- Target segment
- Offer and package structure
- Cost and margin constraints
- Competitor or alternative pricing
- Customer value drivers
- Conversion, retention, expansion, and discount data

## Diagnostic Questions

- Which customer value metric should price track?
- Is the current price blocking acquisition or undercapturing value?
- Does packaging create a natural upgrade path?
- Are discounts training customers to wait?

## Method

1. Identify the decision type: entry price, packaging, expansion, discounting, or price perception.
2. Map value drivers and economic constraints.
3. Compare alternatives and customer switching costs.
4. Define pricing hypotheses and guardrails.
5. Design a test with segment, offer, metric, duration, and decision rule.

## Output Artifact

A pricing diagnosis and test plan with issue type, value metric, options, risks, and measurement plan.

## Failure Modes

- Treating price as a finance-only decision.
- Ignoring how channel, brand, and packaging change perceived value.
- Testing price without a clean measurement window.
- Discounting in ways that damage long-term willingness to pay.

## Evidence Boundary

Evidence labels: `textbook_grounded`, `practitioner_synthesis`. This is an original decision workflow and does not reproduce source examples or source structure.

## Prompt Hooks

- Diagnose our pricing.
- Should we price by seat or usage?
- Expansion revenue is weak.
- Should we discount this offer?
