---
id: D-001
title: Markdown with frontmatter in git is the source of truth; no database for definitions
status: decided
decided_by: Bill (consultant, design decision)
date: 2026-12-02
revisit_when: Thousands of pages with many relationships, or retrieval becomes slow
access: internal
---
## Decision
Definitions, facts and proposed claims live as markdown files with frontmatter in git. Any database, search or vector index is derived from them and can be rebuilt.

## Why
Git gives pull requests, owner approval, diffs and an audit trail for free; a database would make us rebuild all of that. A client's definitions will number in the dozens or low hundreds, which loads from disk in milliseconds. Files are the least locked-in format: anything can be built from them later and thrown away without losing the record.

## Options considered
- MongoDB as the primary store: rejected. It adds a system to run, secure and explain to the client's IT team, and loses the review workflow.
- MongoDB or a vector store as a derived search index: kept open for later.
- A build step compiling markdown to one JSON index: the first answer if speed ever matters.
- Databricks metric views as the fast layer for certified metrics: planned later (see `specs/definition-governance.md`).

## Consequences
Every index is disposable. Live figures (tier 1) are never stored. Access is controlled at repo level, so different visibility needs separate repos.

## Evidence
Design discussion, 2026-12-02 (date approximate; recorded from a voice session).
