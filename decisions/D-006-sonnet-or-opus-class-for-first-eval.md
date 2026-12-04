---
id: D-006
title: Compare Sonnet-class and Opus-class models, Azure-hosted where the client uses Azure; choose by eval
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-02
revisit_on: 2027-01-31
access: internal
---
## Decision
The first evals compare a Sonnet-class and an Opus-class Claude model. The final choice is made on the results, with correct abstention and unsupported figures watched first.

## Why
The brain matters more than the model, because answers must come from cited sources. What the model needs is strong instruction following (the abstain rule), reliable tool use, and resistance to prompt injection from documents. Cheaper models tend to guess more, so abstention rate is the number to compare. Microsoft's documentation lists Sonnet and Opus models in an Azure-hosted version, which keeps the model inside the client's Azure environment, as opposed to the Anthropic-hosted version.

## Options considered
- Top-tier models for every question: not needed to start.
- Fixing a model before measuring: rejected.

## Consequences
Whether the client uses the Azure-hosted or Anthropic-hosted version is an open question in the leadership brief. An approved-model policy and a named deployment make any model change visible.

## Evidence
Microsoft Foundry documentation on Claude models, checked 2026-12-02; discussion 2026-12-02.
