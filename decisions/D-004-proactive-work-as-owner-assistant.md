---
id: D-004
title: Proactive work is done as a read-only assistant to a named owner, who attests each finding
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-03
revisit_when: After the first pilot with real owners, using reject rate and review time
access: internal
---
## Decision
Preemptive review work runs read-only on behalf of a named SME or owner. Findings reach that owner as action items (pull requests). The owner states what evidence they checked, decides, and commits. The agent never approves.

## Why
A standing agent identity with its own access bends the rule that tools run as a person, and can launder restricted data into the shared repo. Acting for a named owner keeps access no broader than theirs and makes every run traceable to someone. Requiring the owner to record what they checked, with a re-runnable query id, guards against approve-without-looking.

## Options considered
- A dedicated standing sweep identity with its own read access: rejected for privilege laundering and weak accountability.
- Delegation on behalf of a named owner: chosen.
- Auto-promoting unreviewed findings: rejected. Unreviewed items expire.

## Consequences
No owner means no proactive work, so naming owners becomes a prerequisite. Review load must be capped. Credentials are handled per system (see D-010).

## Evidence
Discussion 2026-12-03; see `specs/proactive-work.md`.
