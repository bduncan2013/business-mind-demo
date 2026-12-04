# Leadership decision brief (DRAFT, for the ABC NuCo working session)

Purpose: get named owners and one definition for each disputed term. The brain does not settle these. It surfaces them, and leadership decides.

| Term | Option A | Option B | Decision needed | Suggested owner role |
|---|---|---|---|---|
| Project cost to date | Actual cost, NetSuite (Finance) | Committed + spend, Procore (Operations) | Which is the headline figure? Consider reporting both under distinct names | Controller + Project Exec |
| Percent complete | Cost-to-cost (Finance) | Physical progress (Operations) | One method for external reporting? Is the other kept as a labelled secondary measure? | Controller |
| Backlog | Contracts + LOIs − billed (Sales) | Executed contracts − recognized (Finance) | LOI treatment; billed vs recognized | CFO / VP Sales jointly |
| Forecast at completion | Entered in Ops workbook | Re-entered in Finance WIP | One entry point; who owns it | Project Exec per job |

Evidence: `proposed/` pages and `interviews/int-001` to `int-005`. All testimony; none verified against systems.

## Ground rules for the session
- Deliverable is a named owner and written definition per term, not consensus on everything.
- Anything not decided stays `draft` with the disagreement recorded.
- Decisions get written to `definitions/` with `verified_on` and `valid_until`.
- Decisions about how the system is built and run get a record in `decisions/` with the reasons and a revisit trigger.

## Questions to bring
1. Is there any single report leadership trusts today? What makes it trusted?
2. Which decisions are currently delayed because the numbers disagree?
3. Is any data off-limits to agents?

## Platform and security questions (for client IT and security)
These decide where the brain lives and what leaves the client's environment.

**Repository hosting and access**
- Which platform will host the brain repository: GitHub Enterprise, Azure DevOps or GitLab?
- Is it behind single sign-on, and does guest access for the consultant need a security review? If so, how long does that usually take?
- Agree in the engagement terms that the repo belongs to the client, with the consultant's schema, validator and eval harness kept as separately licensed tooling.

**Model provider and data terms**
- Which AI model provider and deployment will agents use: a direct vendor account, or a model hosted inside the client's own cloud tenant (Azure, AWS or Google)?
- What contract terms apply: no training on client data, retention limits, and data processing location?
- Which access labels, if any, may be sent to an external model at all?
- Will the client's security team review and sign off on the agent protocol, including per-user credentials, retrieval logging, and handling of untrusted document text?

**If using Claude through Azure Foundry**
- Which deployment type will be used, and does the model run inside the client's Azure tenant or on Anthropic's infrastructure? (Microsoft offers both an Azure-hosted version and an Anthropic-hosted version; not every model is in both.)
- Will the security team enforce an approved-model policy in Azure, restricting this project to a specific Claude model and version?
- Will the agent configuration name that exact deployment, so any model change shows up in the logs and eval results?

**Other places something internal could quietly reach outside**
- Retrieval logs contain question text and cited content, so they should live in the client's tenant.
- Which agent client will staff use (client-hosted chat front end, or a desktop tool)? Does it call the model through the client's own deployment?
- MCP tool credentials should be per-user, not a shared service account. Who owns and maintains the MCP tools after handover?

## Cost-to-resolution time: measure it, don't assume it
Question: how long does a cost take to go from the date of the expense, through reporting, to someone finding an error or problem, to that problem being resolved? No published industry average covers this end to end, so the client's own data is the evidence.

**Stages to time**
1. Expense date (incurred or committed) to first appearance in Procore, NetSuite and the Excel forecast.
2. Appearance in a report leadership or PMs actually use.
3. Report to detection: when a discrepancy or error is noticed, and who notices it.
4. Detection to resolution: when it is corrected and the corrected figure is visible in reporting.

**Published reference points (context only, vendor-sourced)**
- Month-end close averages 8 days for construction firms; 6 to 12 days across industries (Sage Intacct "Close the Books" survey, 2020). This is close time only, one slice of stages 1 and 2, so treat it as a floor for comparison.
- Construction professionals report spending over 14 hours a week (about 35% of their time) on non-productive work such as searching for information, resolving conflicts and rework (Autodesk and FMI "Construction Disconnected", about 600 respondents, 2018).

**Data request for the client**
- A sample of 30 to 50 recent costs (invoices, pay applications, commitments), plus any recent known discrepancies or corrections, with the date for each stage above.
- Report the median and 90th percentile time per stage, and break out categories likely to run long: subcontractor pay applications, retainage, accruals, change events.

**Questions**
- What is the actual close calendar (business days to close, and when is the WIP schedule produced)?
- Think of the last cost discrepancy that mattered: how was it found, how long after the expense, and how long did it take to fix?
- How often do leadership decisions rely on numbers older than one close cycle?
- Roughly how many hours a month do Finance and Operations spend reconciling cost to date or forecast between them?

## Closing gaps over time (ownership and retention)
When the brain answers "not established" or hits an unresolved dispute, the gap is recorded and reported to a named owner (see `specs/gap-loop.md`). These decisions make that loop work.
- Who owns the weekly gap review and sends the report (project sponsor, a data steward)?
- Where should the gap register live, and how should owners be notified in the client's environment (email, Teams, tickets)?
- How long may raw question text be retained? The register holds topic-level information only, with no question text or user ids.
- Who is the escalation point for gaps with no assigned owner?

## Proactive reviews: agent assisting owners
The agent can do read-only review work ahead of questions on behalf of a named owner. The owner must check, decide and commit each finding, and the agent can never approve. See `specs/proactive-work.md`.
- Who will be the named owner for each disputed term and each system (Procore, NetSuite, Excel workbooks)? Without an owner, no proactive work can run.
- Procore: will the security team accept per-owner consent with token rotation, or a read-only service account scoped by tool and project allow-list? (Procore admins can revoke either.)
- NetSuite: will the client map a machine-to-machine certificate to a dedicated view-only role, ideally bound to each owner's entity? Per-user OAuth would need owners to re-authorize at least every seven days.
- Who in the client's IT will provision, rotate and revoke these credentials, including after a sandbox refresh?
- Does the git platform support separate author and approver, required owner review (CODEOWNERS) and signed commits?
- Where should the owner's private review inbox live, so restricted findings reach no one before the owner reviews them?
- How many findings per week is a reasonable review load for an owner, and how long before an unreviewed finding should expire?

## Where each answer is recorded
| Answer about | Recorded in |
|---|---|
| Definitions of disputed terms, and who owns each | `definitions/` (named owner, `verified_on`, `valid_until`) |
| How a process works (close calendar, who enters forecasts, escalation point, retention rule) | `facts/` |
| Which system is authoritative for what | `sources.yaml` |
| Timings and reconciliation hours | `facts/`, as dated measurements with an expiry |
| Off-limits data; which access labels may reach an external model | Access labels on pages and the policy in `AGENT.md` |
| Platform, hosting, model deployment and credential decisions | `decisions/` (with the why); security detail stays in the client's own restricted records |
