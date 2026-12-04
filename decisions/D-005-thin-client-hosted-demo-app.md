---
id: D-005
title: The demo is a thin client-hosted chat app; session-only chat, persistent retrieval log
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-02
revisit_when: The client commits beyond the demo, or needs conversation history
access: internal
---
## Decision
Build a small chat front end hosted in the client's environment. It signs users in through the client's single sign-on, reads the model deployment name from configuration, connects to the brain over MCP, and shows citation and tier with every answer. Chat lives in the session only. The retrieval log persists.

## Why
One place wires together the model deployment, the tools, the logging and sign-in, so staff cannot point a personal tool at the brain and bypass the controls. Taking the deployment name from configuration keeps model choice with the client. Demo content is synthetic, so the full flow, including abstention, can be shown safely. History was left out because it would hold question text and cited content that needs the same protection as everything else.

## Options considered
- Staff use a desktop client such as Claude or Codex directly: rejected, because controls could be bypassed.
- Self-hosted open-source chat front end that supports MCP: kept as a fallback.
- Custom thin app on Node and SvelteKit: chosen for the demo.

## Consequences
We own a small product to maintain. Scope is in `specs/demo-app-scope.md`.

## Evidence
Discussion 2026-12-02 and 2026-12-03.
