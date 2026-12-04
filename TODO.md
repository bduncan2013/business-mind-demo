# TODO (running list)

Updated 2026-12-04. This is the one place to see what is open. `STATUS.md` is the history of what is done. `decisions/` holds the why behind choices.

**Status:** `[ ]` not started, `[~]` drafted or in progress, `[?]` waiting on someone else, `[x]` done (moves to the log at the bottom).
**Owner:** Bill, Claude (drafts and builds), Client. Item numbers are stable; refer to them as T-nn.

## Where things are
| I want to see... | Look at |
|---|---|
| What is open | this file |
| What is done and the history | `STATUS.md` |
| Why we chose something | `decisions/` (D-001 to D-013) |
| What the client must decide or answer | `leadership-decision-brief.md` |
| The answering rules | `AGENT.md`, `SAFEGUARDS.md` |
| Design specs | `specs/` (retrieval, demo app, gap loop, proactive work, tools, governance) |
| Tests | `evals/` (`golden.yaml`, `injection.yaml`, `run_evals.py`) |
| The brain's content | `definitions/`, `facts/`, `proposed/`, `sources.yaml` |

## Suggested next three (Claude's suggestion, your call)
1. **T-06** triage the adoption gaps; the buyer-side review rated these the biggest risk to the pilot.
2. **T-03** access model: it feeds the server build (T-13).

## A. Decide and review (Bill)
- [ ] **T-03** Access model. Separate access (who may see, enforced in retrieval), memory horizon (session vs brain) and response depth (quick, detail, explanation, training). Decide levels, then it feeds T-13. See `specs/brain-mcp.md` section 3.
- [ ] **T-04** Ownership and maintenance charter. Steward team of 2 to 3; owners assigned top-down by the client with a named deputy; orphan rule (owner leaves, deputy, then sponsor); role metrics (pages in date, time to decision, gaps closed, share of terms certified, not approve or reject rates); cap on open proposed items per owner; archive expired proposed pages. Bill decides, Claude drafts.
- [ ] **T-05** Reuse and handover. Engine repo (ours, licensed) vs client-content repo (theirs); who owns golden questions, logs and eval results; generic improvements flow back with no client content; pricing TBD; needs counsel for the wording.
- [ ] **T-06** Triage the adoption gaps: a real reconciliation demo (Ops workbook vs Finance WIP), three pilot KPIs with baselines, a one-page pilot offer (scope, weeks, fee, run cost, exit), and a one-page "what you will touch" view for buyers.
- [ ] **T-07** Review the leadership brief as a whole before the session. It has grown, and the buyer-side review suggested splitting IT and security questions into their own meeting and defaulting disputed terms to "both numbers, named distinctly, plus a bridge".

## B. Build
- [ ] **T-11** Schema and validator: `aliases`, `summary`, alias uniqueness, unresolved links on certified pages become errors; disputed terms must link both ways (stage 1); tier 4 writing-rule checks from SAFEGUARDS section 6 (no URLs or HTML, only `[[page-id]]` links, 200-character quote limit, size outliers). Also: tie page id to filename, validate `interviews/` and `sources.yaml`. Claude. See `specs/brain-mcp.md` section 4.
- [ ] **T-12** Index builder as a CI artifact. Claude; needs T-11.
- [ ] **T-13** Brain MCP server, stage 1 first (access filter, load permitted pages, `withheld` flag, persona tests); stage 2 adds: catalog, get-page with conflict sets, keyword search, alias router, access filter, persona tests. Claude; needs T-12 and T-03.
- [ ] **T-14** Eval runner: retrieval mode, new golden cases (withheld-page abstention wording, synonym, multi-hop, disputed term, zero results, unprivileged persona), prompt caching, scheduled runs. Claude.
- [ ] **T-15** First real eval run: Sonnet-class vs Opus-class, plus the injection set. Needs an endpoint, key and model name from Bill; Claude runs it. See D-006.
- [ ] **T-16** Portability: second provider adapter (OpenAI-compatible) and goldens on at least one non-Claude model. Claude and Bill.
- [ ] **T-17** Demo app (SvelteKit; output as plain text with safe markdown, no external images or links, content-security policy): single sign-on, deployment name from config, citation and tier display, retrieval log stamped with brain commit, protocol hashes, tool-spec version, hops and tokens, gap records. See `specs/demo-app-scope.md`, D-005, D-013.
- [ ] **T-18** Gap-record writer and weekly register and report script; closed topic vocabulary. Claude; retention depends on T-37. See `specs/gap-loop.md`.
- [ ] **T-19** Proactive-work plumbing: assignment files, pull request template with attestation, CI attestation check. Claude; needs T-10. See `specs/proactive-work.md`.
- [ ] **T-20** Tier 1 tools (Procore, NetSuite read-only), project-ID crosswalk tool first, and an auth and environment matrix for dev, sandbox and production. Phase 2. See `specs/`, D-010.
- [ ] **T-21** If chosen in T-06: reconciliation demo on synthetic data showing a mismatch caught and cited. Claude.

## C. Needed from the client
- [?] **T-30** Leadership session: a named owner and written definition per disputed term; sponsor as tie-breaker.
- [?] **T-31** Name owners and deputies for every term and system. Every page is TBD today, which blocks certification and all owner-assisted work.
- [ ] **T-32** Interview Stan (NetSuite SME): GL structure, project accounting, revenue recognition, period close, the cost-code crossref, integration view. Bill.
- [?] **T-33** Inventory the three Excel workbooks.
- [?] **T-34** Jackie's follow-ups: which budget view is the reporting standard and what "Projected Costs" includes; integration frequency, maintainer, failure handling and whether open periods flow; the prime contract source conflict; whether `sources.yaml` should list Procore as authoritative for prime contract value.
- [?] **T-35** Platform and security answers: git platform, single sign-on, guest access review and lead time; model provider, deployment and contract terms; Azure-hosted vs Anthropic-hosted Claude; approved-model policy; which access labels may reach an external model; off-limits data list; git features (separate author and approver, CODEOWNERS, signed commits); who provisions, rotates and revokes credentials. All in the brief.
- [?] **T-36** Credential routes (D-010): Procore per-owner consent vs read-only service account; NetSuite machine-to-machine certificate to a view-only role; whether a NetSuite refresh extends the seven-day window; whether the mapping can bind to an owner's entity.
- [?] **T-37** Gap-loop answers: who owns the weekly review, where the register lives and how owners are notified, retention for raw questions, who maintains the topic vocabulary, escalation for unassigned gaps.
- [?] **T-38** Cost-to-resolution sample (30 to 50 recent costs and known discrepancies, dated per stage) and monthly reconciliation hours. See D-007.
- [?] **T-39** Review load: findings per owner per week and how long before an unreviewed finding expires.

## D. Parked or ruled out
- Per-answer runtime reviewer (deferred, D-008). Revisit after real eval results.
- Databricks metric views, Phase B (`specs/definition-governance.md`).
- Embeddings and reranking (only at many thousands of pages, D-011).
- Conversation history, admin screens, automatic owner notification (out of scope for the demo).
- Seeded-error audits of reviewers; an owner-written held-out eval set.
- **Ruled out:** desktop app for owners and SMEs (D-013); MongoDB as primary store (D-001).

## Recently done
- 2026-12-04: **T-02** D-012 decided with changes: no restricted ids in Caveats, no external images or links in output, live-vs-planned table in SAFEGUARDS section 7, four new injection cases (i06 to i09), judge required for real-model injection runs.
- 2026-12-04: **T-01** D-011 decided with three changes: staged build (stage 1 filtered load-all, stage 2 router and tools), withheld flag so the agent says "not established in the pages you can access", and a validator rule that disputed terms link both ways. Edited `specs/brain-mcp.md`, D-011, `AGENT.md`, `specs/gap-loop.md`.
- 2026-12-04: **T-10** demo repo `bduncan2013/business-mind-demo` (public) live with ruleset on `main`: PR required, 1 approval, code owner review (author and reviewer), `validate` check required, no force push or deletion. Tested: direct push refused; reviewer auto-requested; author cannot self-approve; reviewer approval unlocks merge. Note: ruleset cost and plan limits recorded for the platform questions.
- 2026-12-04: `specs/brain-mcp.md`, `SAFEGUARDS.md`, `evals/injection.yaml` drafted; D-011, D-012, D-013 recorded.
- 2026-12-03: four-lens review; mechanical fixes (duplicate id, validator rules, access labels, sweep fields, credential wording, eval runner v0.2); decision log D-001 to D-010; gap loop and proactive-work specs; eval runner v0.1.
