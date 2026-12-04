# procore-readonly (DRAFT — verify endpoint names against current Procore API docs before building)

Backs: committed cost, change events, prime contract value, budget, schedule milestones.
Auth: Procore OAuth 2.0 (authorization code, per user). Scopes: read only. Company and project access follows the user's Procore permissions. Scheduled sweeps follow `proactive-work.md` section 6.

## Tools
| Tool | Params | Returns | Used for |
|---|---|---|---|
| `procore_list_projects` | `status?` | id, name, stage | Resolving project names |
| `procore_budget_summary` | `project_id`, `view`, `as_of?` | per cost code: original budget, approved changes, committed, projected | committed cost, forecast inputs |
| `procore_commitments` | `project_id`, `status?` | contract id, vendor, value, executed flag | committed cost, drill-down |
| `procore_change_events` | `project_id`, `status?` | event, status, estimated amount | pending exposure |
| `procore_prime_contracts` | `project_id` | contract value, executed flag/date | backlog (contract value) |

## Notes
- The budget **view** (column configuration) changes what "Projected Costs" means. The tool must return the view definition with the numbers, and the interview claim [[proposed.cost_to_date.operations]] must be verified against it.
- Executed vs draft prime contracts must be distinguishable, since it decides Finance vs Sales backlog.
- Procore is not authoritative for posted cost or recognized revenue (see `sources.yaml`).

## Open questions for the client
1. Which budget view is the reporting standard, and who configures it?
2. Are cost codes consistent with NetSuite's project cost accounts, and is there a mapping table?
3. Is a Procore–NetSuite integration already syncing anything? If so, which direction and what fields?
