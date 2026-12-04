---
id: D-008
title: Build the eval runner before any per-answer reviewer
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-03
revisit_when: The first evals against a real model show guessing the hard checks cannot catch
access: internal
---
## Decision
Build `evals/run_evals.py` first: deterministic checks plus an optional fresh-context judge. A per-answer runtime reviewer was discussed and is not built.

## Why
The runner is the cheapest way to measure grounding and abstention, and any later reviewer would build on it. A reviewer adds latency and cost per answer for protection that is not yet needed at demo scale, with synthetic content and no live tools.

## Options considered
- A runtime reviewer on every answer: deferred, not rejected.
- Manual scoring: replaced by the runner.

## Consequences
Quality is measured on a fixed question set rather than checked on every live answer. The runner records which model answered and a fingerprint of the brain.

## Evidence
Discussion 2026-12-03; see `evals/README.md`.
