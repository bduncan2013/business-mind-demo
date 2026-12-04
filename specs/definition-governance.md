# Definition governance: git first, then Databricks (DRAFT)

**Decision (demo):** Tier 2 definitions start in git. Once a definition is certified and the data pipelines exist, it is ported to a Databricks Unity Catalog metric view. Git remains where definitions are agreed and recorded; Databricks becomes where they are computed.

## Phase A — Git only (starts with Phase 1 of the engagement)
**Goal:** agree what terms mean. No data platform dependency.

- One markdown file per term in `definitions/`, with required frontmatter (`schema/`).
- **Change flow:** edit on a branch → pull request → CI validator passes → named owner approves → merge to `main`.
- **CODEOWNERS:** each file maps to its owner, so GitHub requires that person's review. Example:
  ```
  /definitions/project_cost_to_date.md   @controller @project-exec-lead
  /definitions/backlog.md                @cfo @vp-sales
  ```
- **Branch protection on `main`:** require PR, require owner review, require passing CI, no direct pushes, no force-push.
- **Agent permissions:** read `main`; may open PRs that add or edit files under `proposed/` only. A CI rule rejects any agent-authored PR touching `definitions/` or `facts/`.
- **Non-technical owners:** provide a simple path, e.g. GitHub web editor, or a form that opens a PR on their behalf. Track *promotion latency* (time from proposed to decision). If it grows, the process is failing.
- **Expiry:** a scheduled CI job opens an issue for any page within 30 days of `valid_until`, assigned to its owner.
- **Exit criteria:** every term in scope has a named owner and a certified (or explicitly disputed) page; golden evals run against these pages.

## Phase B — Compute in Databricks (after pipelines exist)
**Pre-conditions:** Procore and NetSuite data landed in Databricks; project crosswalk certified; at least one definition certified in Phase A.

1. Pick the certified definitions in priority order (e.g. cost to date, backlog).
2. For each, build a Unity Catalog **metric view** implementing the formula, owned by the same person as the markdown page.
3. Update the markdown page: `source:` points to the metric view's full name; add `implemented_in: databricks:<catalog.schema.view>`, `implemented_on` and `drift_test` (the validator requires all three together, and only on certified tier 2 pages).
4. Add a **drift check** in CI: a scheduled test computes a known value (a fixed project and period) from the metric view and compares it to the expected value in the page's frontmatter or a test file. A mismatch fails CI and notifies the owner.
5. Switch the agent's tier 1 tool for that metric from the raw-system tool to a query against the metric view. Raw-system tools stay for drill-down and reconciliation.

**Rule:** a definition is only "implemented" once the drift check exists. Until then the page is the authority and the metric view is unofficial.

## Phase C — Mature state
- Git holds the human-readable agreement and history; Databricks holds the calculation.
- Changing a certified definition means a PR *and* a metric view change, deployed together (same PR or linked PRs).
- Deprecated terms keep their pages with `status: deprecated` and `supersedes` links so old reports remain interpretable.

## Phase gates
| Gate | Required |
|---|---|
| A → B | Pipelines landed and reconciled to source; crosswalk certified; owner signed off on at least one definition |
| B → C | Drift check passing for each implemented metric; agent tool switched over; golden evals pass on metric-view answers |

## Risks
- Text and calculation diverge → drift check is the control; don't skip it.
- Owners avoid PRs → provide the simple edit path; measure latency.
- Databricks adopted before definitions are agreed → bakes disputed numbers into dashboards. Don't start Phase B on a disputed term.

## Open questions for the client
1. Which git host (GitHub, Azure DevOps) and SSO do they use?
2. Who administers Databricks, and is Unity Catalog enabled with metric views available in their workspace tier?
3. Who owns the landing of Procore/NetSuite data, and on what schedule?
