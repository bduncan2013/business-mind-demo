---
id: D-010
title: Credential routes for owner-delegated read-only access
status: proposed
decided_by: pending: the client's security team and system administrators
date: 2026-12-03
revisit_when: The client answers the credential questions in the leadership brief
access: restricted
---
## Decision
Proposed: Procore uses per-owner consent with token rotation, with a read-only service account as the fallback. NetSuite uses a machine-to-machine certificate mapped to a dedicated view-only role, ideally bound to the owner's entity.

## Why
Procore's authorization code grant inherits the owner's entitlements; its refresh tokens rotate until used. NetSuite's authorization code refresh token lasts seven days, so unattended per-user runs would need weekly re-consent. Procore's read-only-by-tool service account and administrator revocation were stated by Bill from Procore administration experience.

## Options considered
- NetSuite per-user OAuth: unsuitable for unattended runs.
- A single shared service account: rejected.

## Consequences
Open: whether a NetSuite refresh extends the seven-day window, and whether the mapping can be tied to an individual owner's entity.

## Evidence
Procore and NetSuite documentation checked 2026-12-03; see `specs/proactive-work.md`.
