---
id: D-011
title: Retrieve brain pages with a catalog, an alias router and tools; keep load-everything as the baseline
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-04
revisit_when: Measured latency or retrieval misses against the load-everything baseline
access: internal
---
## Decision
Decided 2026-12-04, built in stages. Stage 1 (demo): a server filters pages by the caller's access and loads every permitted page, with no router or search. Stage 2 (when page count or measured cost justifies it): the app retrieves pages through a small always-in-context catalog, a deterministic alias router that pre-fetches matches and their conflict sets, and get-page and search tools. Loading every page into the prompt stays as the eval baseline.

## Why
Loading everything is simplest and has no retrieval errors, but it grows with every page and cannot filter by user without building a different prompt per clearance level. Pure search tools add a model turn per hop and can miss the competing definition of a disputed term. A precomputed map is fast and filters cleanly, but only routes wording it knows. Combining them keeps disputed terms together and enforces access outside the model, and the baseline measures what retrieval loses.

Withheld pages are flagged to the agent (no content, no count), which answers "not established in the pages you can access" and records an access gap. The validator also requires disputed terms to link both ways, so a conflict set cannot silently return one side.

## Options considered
- Load everything: kept as the baseline, and used in stage 1 behind the access filter.
- Search tools only: rejected as the main path because of latency and missed conflict sets.
- Precomputed map only: rejected because unfamiliar wording would route nowhere.

## Consequences
Stage 1 needs only the access filter, the withheld flag and the disputed-link rule. Stage 2 needs aliases and summaries in the schema, an index builder in CI, and a retrieval mode in the eval runner. Latency and size figures in the spec are targets until measured.

## Evidence
Discussion 2026-12-03 and 2026-12-04; see `specs/brain-mcp.md`.
