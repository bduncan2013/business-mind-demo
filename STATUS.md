# STATUS (history of what is done; the running list is TODO.md)
Updated 2026-12-01.

## Done
- Scaffold: README, client-profile, sources.yaml, AGENT.md, INTERVIEWER.md, schema + validator, golden evals (12 at scaffold; 15 now)
- Interviews int-001..003 (round 1) and int-004..005 (round 2). All synthetic.
- proposed/: 9 pages. Conflicts: cost to date, percent complete, backlog (2 points), forecast dual entry
- definitions/project_cost_to_date.md (draft, disputed)

## Findings from round 2
- Backlog differs on LOIs AND on billed vs recognized. Controller didn't know.
- Forecast cost is entered twice (Ops workbook, Finance WIP); no check that they match.

## Also done
- specs/ (README, procore-readonly, netsuite-readonly) drafted; evals g10-g12 added

- definitions/project_id_crosswalk.md (structure only, no claims; interview question 8 added)
- leadership-decision-brief.md
- specs/definition-governance.md: git first (Phase A), Databricks metric views later (Phase B/C) with drift check. DECIDED for the demo.
- Schema: implemented_in / implemented_on / drift_test (all-or-none, certified tier 2 only). Validator negative-tested (missing owner, bad date, partial implementation).
- Verification by an independent blind-test agent (14 questions, no access to answer key): all 12 golden answers matched expected behavior; abstained on 2 trap questions. Its defect list drove these fixes: future-dated files corrected; stale backlog pointer; validator now fails on future dates, unknown interview ids and TBD owners on certified pages, warns on TBD owners and unresolved links; AGENT.md edge cases added; draft definition pages for backlog, percent complete, forecast at completion, project margin.
- int-006 Jackie (Procore SME, role-played by Bill): 12 questions, 9 new proposed pages (integration scope, direction of flows, cost-code-to-GL table, project number origin, commitment status rule, change events, direct costs feed, PM Excel trackers, PM health need). Evals g13-g15 added.

- Platform and security questions added to leadership-decision-brief.md (repo hosting, model provider and data terms, Azure Foundry hosting type, approved-model policy, retrieval logs, per-user MCP credentials).
- specs/demo-app-scope.md drafted: thin client-hosted chat app, session-only chat, persistent retrieval log, deployment name from config. DECIDED for the demo; not built.
- evals/run_evals.py (v0.1): runs golden questions against a model; hard checks plus optional fresh-context judge; logs the model the API reports. Harness self-tested with mock providers (abstaining mock fails the 7 content questions; guessing mock fails all 15). NOT yet run against a real model: needs EVAL_API_KEY and EVAL_MODEL.
- specs/gap-loop.md drafted: gap record from the app, derived register, weekly report, closing a gap via interview/PR then golden question. Demo app scope item 6 added. Design only; no script yet.
- specs/proactive-work.md drafted: agent as non-approving assistant to a named owner, read-only on their behalf; findings delivered as owner-assigned pull requests with attestation (what evidence they checked), author-vs-approver separation, expiry not default approval. Schema: tier 4 pages now take interview_id OR source_run (+ on_behalf_of, as_of, query_id, expires_on, reviewed_by/on, evidence_checked, decision); validator enforces and was negative-tested (7 cases). Brief: proactive-review questions added.
- proactive-work.md section 6 revised after checking Procore and NetSuite docs: Procore per-owner consent preferred, read-only service account (read-only by tool, admin-revocable; stated by Bill) as fallback; NetSuite per-user OAuth not suited to unattended runs (7-day refresh), machine-to-machine certificate with a view-only role preferred. Open: NetSuite refresh renewal; M2M mapping to owner entity.
- decisions/ added (README, template, D-001..D-010 seeded with the whys: git as source of truth, plain protocol + MCP, non-approving agent, owner-assistant proactive work, thin demo app, model choice by eval, measure cost-to-resolution, eval runner first, gap loop; D-010 credential routes is PROPOSED, pending client security). Validator checks required fields and that a Why exists (negative-tested). Brief: routing table of where each answer is recorded.
- Mechanical fixes after the four-lens review (2026-12-03): duplicate page id fixed; validator rejects duplicate ids/keys and only treats ' #' as a comment; tier 4 pages now carry `access`; sweep findings split into creation (pending_review) vs merge fields; credential wording reconciled across specs; eval runner v0.2 (abstention must open the answer, judge sees cited pages only, pages wrapped as data, restricted/unlabelled pages excluded, endpoint allow-list, results gitignored, eval fingerprint). Not fixed (design decisions): no git repo/CI yet, access enforcement in retrieval, brain MCP spec, ownership model, repo split.
- specs/brain-mcp.md and SAFEGUARDS.md drafted (2026-12-04). Runner v0.2 now loads SAFEGUARDS.md, supports `--golden` and per-question poison pages, and has a `mock-injected` self-test. Gap-loop gained a `security_flag` outcome. D-011 and D-012 recorded as proposed.
- D-013: owner and SME interfaces are web-based; desktop app ruled out (decided 2026-12-04).

## Follow-ups owed by Jackie
- Which budget view is the reporting standard, and what "Projected Costs" includes
- Integration frequency, maintainer, failure handling; whether open periods flow
- Conflict: prime contracts NetSuite->Procore vs Finance/Sales saying Procore
- Registry/spec follow-up: sources.yaml lists Procore as authoritative for prime contract value; unresolved

## Known limits
- Interview answers int-004/005 are authored by the demo builder, not real SMEs.
- No tier 1 tools exist yet; every live-figure question ends in "unavailable".
- Owners are unassigned (TBD) on every page; the client must name them.

## Next
See `TODO.md`, the running list.

## Open items from the four-lens review
Moved to `TODO.md` (sections A to D) on 2026-12-04 so there is one list.
