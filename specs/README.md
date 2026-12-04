# Phase 2: tier 1 tool specs (DRAFT)
Read-only MCP tools over systems of record. Common rules for every tool:
- **Identity:** interactive questions run as the asking user (OAuth on-behalf-of / per-user token), never a shared service account. Scheduled sweeps run under a per-assignment, read-only credential bound to a named owner (see `proactive-work.md` section 6 and decision D-010), never a shared account. If a system can do neither, the tool is not shippable for a client.
- **Read-only:** no write endpoints are exposed; the integration credential has read scopes only.
- **Provenance in every response:** `system`, `as_of` (system timestamp), `query_id`, `basis` (e.g. `actual` or `committed`), `record_count`.
- **Never silently choose a disputed basis.** Tools take a required `basis`/`measure` parameter; there is no default for terms in `proposed/` conflict.
- **Audit:** log user, tool, parameters, `query_id`, timestamp; no response bodies with restricted data.
- **Failure:** return an explicit error object. The agent must treat errors as "not established", never as zero.
- **Rate limits and pagination** handled inside the tool; responses cap at N rows and say when truncated.
