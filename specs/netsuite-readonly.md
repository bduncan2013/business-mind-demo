# netsuite-readonly (DRAFT — verify record and field names with the client's NetSuite admin)

Backs: posted actual cost, AP, GL balances, recognized revenue.
Auth: NetSuite OAuth 2.0 / token-based auth mapped to a role with view-only permissions; interactive calls must run under the asking user's role; scheduled sweeps use a per-assignment machine-to-machine mapping to a dedicated view-only role (see `proactive-work.md` section 6). Query via SuiteQL or saved searches exposed through a RESTlet; no write endpoints.

## Tools
| Tool | Params | Returns | Used for |
|---|---|---|---|
| `ns_project_actual_cost` | `project_id`, `period_end`, `include_types[]` | cost by account / cost code, posted only | Finance cost to date |
| `ns_revenue_recognized` | `project_id`, `period_end` | cumulative recognized revenue | Finance backlog |
| `ns_open_ap` | `project_id` | invoices received, not yet posted or paid | gap between actual and committed |
| `ns_period_status` | `period` | open / closed | whether a figure is final |

## Notes
- `include_types` must be explicit (vendor bills, journals, payroll allocations). The interview claim [[proposed.cost_to_date.finance]] says AP and payroll; confirm the real transaction types.
- Every response includes whether the period is closed. An open period figure is flagged provisional.
- Project identifiers need a mapping to Procore project ids. This is a tier 2 definition to create: `definitions/project_id_crosswalk.md`.
- NetSuite is not authoritative for commitments or schedule.

## Open questions for the client
1. Is NetSuite project accounting (jobs) used, or are projects tracked through classes/departments?
2. How is revenue recognized on milestone-billed jobs?
3. Who administers roles, and can an integration role be scoped per user?
