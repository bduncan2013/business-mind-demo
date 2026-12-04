---
id: D-003
title: The agent can never approve, certify or edit definitions and facts
status: decided
decided_by: Bill (consultant, design decision); non-negotiable
date: 2026-12-03
revisit_when: Never without the client's security team and the named owners agreeing
access: internal
---
## Decision
Agents write to `proposed/` only. Only a named human owner promotes anything to `definitions/` or `facts/`. This is enforced by repository permissions, not only by the prompt.

## Why
Accountability for what the brain asserts has to sit with a named person. An agent that could approve its own claims would turn a guess into a "fact" with no independent check. A rule that lives only in a prompt can be talked around; a permission cannot.

## Options considered
- Agent can approve low-risk findings: rejected.
- Rule enforced only in AGENT.md: rejected as the sole control.

## Consequences
Every certified page needs a named owner. The agent account has no approve or merge rights and no write path to `definitions/` or `facts/`.

## Evidence
Discussion 2026-12-03; see `AGENT.md` and `specs/proactive-work.md`.
