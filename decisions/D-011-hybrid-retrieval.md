---
id: D-011
title: Retrieve brain pages with a catalog, an alias router and tools; keep load-everything as the baseline
status: proposed
decided_by: pending: Bill to confirm after reviewing specs/brain-mcp.md
date: 2026-12-04
revisit_when: Measured latency or retrieval misses against the load-everything baseline
access: internal
---
## Decision
Proposed: the app retrieves pages through a small always-in-context catalog, a deterministic alias router that pre-fetches matches and their conflict sets, and get-page and search tools. Loading every page into the prompt stays as the eval baseline.

## Why
Loading everything is simplest and has no retrieval errors, but it grows with every page and cannot filter by user without building a different prompt per clearance level. Pure search tools add a model turn per hop and can miss the competing definition of a disputed term. A precomputed map is fast and filters cleanly, but only routes wording it knows. Combining them keeps disputed terms together and enforces access outside the model, and the baseline measures what retrieval loses.

## Options considered
- Load everything: kept as the baseline only.
- Search tools only: rejected as the main path because of latency and missed conflict sets.
- Precomputed map only: rejected because unfamiliar wording would route nowhere.

## Consequences
Needs aliases and summaries in the schema, an index builder in CI, and a retrieval mode in the eval runner. Latency and size figures in the spec are targets until measured.

## Evidence
Discussion 2026-12-03 and 2026-12-04; see `specs/brain-mcp.md`.
