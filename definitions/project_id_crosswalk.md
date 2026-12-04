---
id: metric.project_id_crosswalk
tier: 2
owner: TBD-client-to-assign
source: Not established. No SME has yet described how projects are identified across systems.
verified_on: 2026-12-01
valid_until: 2027-03-01
status: draft
access: internal
---
## Purpose
Map each project's identifier across Procore, NetSuite and the Excel workbooks so tier 1 tools can be compared for the same project. Without it, any cross-system answer (actual vs committed, Finance vs Operations forecast) is unreliable.

## Intended shape (structure only; no real mappings exist)
| Field | Procore | NetSuite | Excel (WIP / cost-to-complete / pipeline) |
|---|---|---|---|
| Project key | project id | job/project internal id | project name or number as typed |
| Display name | name | name | free text |
| Cost code scheme | cost codes | accounts / segments | free text |

## Status
**No claims recorded.** Nothing here may be used to answer questions. If asked, the agent answers "not established" and names this page's owner gap.

## To establish (from interviews and client admins)
1. Is there a shared project number used in both systems?
2. Who creates a project in each system, and in what order?
3. Do Excel files key on name, number, or something else? Any known mismatches?
4. Are cost codes mapped to NetSuite accounts, and where is the mapping kept?

## Leads (unverified testimony, not claims)
- Project number is created in Procore and synced to NetSuite; renumbering is manual in both: [[proposed.procore.project_number_origin]]
- Cost codes map to GL accounts through a table in a data-team database: [[proposed.procore.cost_code_gl_crossref]]
