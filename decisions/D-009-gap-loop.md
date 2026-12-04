---
id: D-009
title: Unanswered and disputed questions are recorded as gaps and routed to owners
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-03
revisit_when: After the first weekly gap reports are used with real owners
access: internal
---
## Decision
Every "not established", unresolved dispute and stale answer writes a gap record. A weekly report routes gaps to named owners. A closed gap becomes a golden eval question.

## Why
The model does not learn from questions. The brain improves only when gaps become visible and reach someone who can answer them. Without this, the same question could end in "not established" repeatedly with no one hearing about it.

## Options considered
- Agent notifies owners directly: rejected. A person reviews and sends the report.
- Letting many askers promote an answer: rejected. Frequency sets priority only, never truth.

## Consequences
The app needs a gap record log. Raw questions stay in the client's tenant, and the register holds topic-level information only.

## Evidence
Discussion 2026-12-03; see `specs/gap-loop.md`.
