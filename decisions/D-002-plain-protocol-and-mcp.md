---
id: D-002
title: Agent protocol stays in plain AGENT.md; live system access goes through MCP tools
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-02
revisit_when: The client mandates a specific agent framework or tool layer
access: internal
---
## Decision
The answering protocol is plain instructions in `AGENT.md`, and access to live systems is through MCP tools.

## Why
Bill's concern was not boxing in the client as the brain grows. The real lock-in risks were the agent protocol and the tool layer, not storage. Plain instructions and MCP keep both swappable across model providers and agent clients.

## Options considered
- A vendor's agent framework: rejected as a lock-in risk.

## Consequences
The knowledge, protocol and tools can each be replaced without touching the others.

## Evidence
Design discussion, 2026-12-02 (date approximate; recorded from a voice session).
