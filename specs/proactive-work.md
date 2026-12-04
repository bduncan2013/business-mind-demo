# proactive-work (DRAFT)

How the brain does work ahead of questions and gets the results back in. The agent acts as an assistant to a named SME or owner: it researches read-only on that person's behalf and hands back findings as action items. The owner must open, check, decide and commit each one. The agent never approves.

## Non-negotiables
- **The agent is non-approving.** It cannot approve, merge, certify or edit `definitions/` or `facts/`. This is enforced by repository permissions, not only by `AGENT.md`.
- **Read-only and on behalf of a named owner.** It sees only what that owner can see, and every run traces to that person.
- **A finding is a claim.** It enters the brain as tier 4 and stays unverified until an owner certifies it by a separate step.
- **Silence is not approval.** Unreviewed items expire. They are never auto-promoted.
- **Live figures are not stored.** Findings record what was observed, when, and how to re-run it.

## 1. Assignment (opt-in, reviewed)
Each owner's agent runs under an assignment file, reviewed by pull request like any other change.

| Field | Meaning |
|---|---|
| `owner`, `role` | The named person. No owner, no sweeps. |
| `delegated_scope` | Systems and objects the agent may read, as that owner's delegated read-only access |
| `watch` | Terms, pages or gap ids to look at |
| `cadence`, `max_findings_per_run` | Schedule and volume cap |
| `status` | `active` or `paused`. The owner can pause or revoke at any time. |
| `approved_by`, `consent_date` | Client security sign-off and the owner's consent |

## 2. Kinds of work
1. **Gap-driven drafting:** top items from the gap register, pre-drafted as a candidate answer plus an SME question list.
2. **Discovery sweeps:** structure, not figures. Field lists, cost code lists, project-number matches across systems, the Excel workbook inventory.
3. **Reconciliation sweeps:** scheduled comparisons between systems. The finding records the kind of discrepancy, the count, `as_of`, and the `query_id` to re-run it. Amounts are not copied in.
4. **Upkeep:** pages nearing `valid_until`, and eval re-runs when the model or the brain changes.

## 3. Finding format
A `proposed/` page with `source_run` instead of `interview_id`. Exactly one of the two is required.

```
id: proposed.recon.project_match_2026_12
tier: 4
claim_type: observation
stated_by: agent on behalf of Jackie
stated_on: 2026-12-03
status: proposed
source_run: run-0001
on_behalf_of: Jackie
as_of: 2026-12-03
query_id: q-123
expires_on: 2027-01-03
reviewed_by: Jackie            # the human owner; never an agent
reviewed_on: 2026-12-03
evidence_checked: re-ran q-123 in Procore and compared to the NetSuite project list
decision: approve              # approve | reject
```
The example shows the merged state. The agent opens a finding with `status: pending_review` and only the creation fields (`source_run`, `on_behalf_of`, `as_of`, `query_id`, `expires_on`). The owner's own commit adds `reviewed_by`, `reviewed_on`, `evidence_checked` and `decision`, and changes the status to `proposed` or `rejected`. `schema/validate.py` allows `pending_review` on a pull request branch, fails it when run with `--main`, and fails a merged finding without the review fields.

## 4. The action item: research, review, approve, commit
Each finding reaches the owner as an action item, a pull request assigned to them. The agent identity opens it and cannot approve or merge it.

| Step | Who | Digital evidence |
|---|---|---|
| Researched | Agent | `source_run`, `query_id`, `as_of`, run logged with "agent on behalf of <owner>" |
| Delivered | Agent | Pull request opened and assigned to the owner |
| Checked | Owner | Attestation comment (below) saying what they verified |
| Decided | Owner | Review approval or rejection by the owner, a different account from the author |
| Committed | Owner | Merge by the owner (signed commit where the platform supports it); `reviewed_by` and `reviewed_on` in the page |

Attestation the owner completes on the pull request:
```
Decision: approve | reject | defer
Evidence checked: <what you opened or re-ran; "looks fine" is not accepted>
Changes made: none | <summary>
Reason (required for reject or defer):
```
A CI check blocks the merge unless the assigned owner has posted an attestation with the fields filled, and the approver is not the author. The sign-in goes through the client's single sign-on, so the approval is the owner's own authenticated action.

## 5. Keeping the review honest
- **Show your work.** `evidence_checked` is required, and findings carry a re-runnable `query_id`, so the owner checks evidence rather than the agent's summary.
- **Expiry, not default approval.** Items unreviewed after 14 days (tunable) are closed as expired. Nothing is auto-promoted.
- **Volume cap.** `max_findings_per_run` and a weekly limit per owner, prioritized by the gap register and disputed terms, so the review stays meaningful.
- **Process metrics.** Time to decision, reject rate, share of findings edited before approval, and how often the evidence field is specific. Reported in aggregate to the project sponsor to find process problems. They are not used to rank or rate individuals. Zero rejections over many reviews is a warning sign.
- **Sampled re-verification.** Periodically a data steward independently re-checks a random sample of approved findings. Seeding known errors to test reviewers is possible but should be disclosed to owners as part of the program.
- **Certification is separate.** Approving a finding into `proposed/` is not certification. Certifying to `definitions/` or `facts/` is a new commit by the owner, with `verified_on`, `valid_until` and any `drift_test`.

## 6. Identity and access
Principle: the agent acts for a named owner, read-only, with access no broader than the owner's. Each assignment has its own credential, recorded in the assignment file. Pausing or revoking the assignment revokes the credential, and a role change triggers an access review. Logs show "agent on behalf of <owner>". The credential is never the control that limits the agent; the owner's approval of each finding is.

**Procore** (vendor docs checked 2026-12-03; items marked *stated* come from the project's Procore administrator experience, not the vendor pages)
- *Preferred: authorization code grant, one per owner.* Acts as the owner, so it inherits their entitlements. One-time consent; refresh tokens are single-use and rotate ("until used"); access tokens last about 1.5 hours and are being shortened. Needs a secured token store per owner and a single in-flight refresh at a time, because a lost rotated token means re-consent.
- *Fallback: Developer Managed Service Account (client credentials).* Userless. Permissions are set per tool in the app manifest and projects are chosen by a company admin. Read-only by tool is possible (*stated*). An admin can revoke access (*stated*). One credential covers the whole app install, so it drifts toward a shared account. If used, review the tool permissions and project allow-list against each owner's assignment and record attribution in our own log, since Procore's audit trail will show the service account.

**NetSuite** (vendor docs checked 2026-12-03)
- *Authorization code grant is not suited to unattended runs.* Access tokens last 60 minutes; the refresh token is valid for seven days (two days and one-time use for public clients, configurable from one hour to 30 days). After expiry the owner must re-authorize. Whether refreshing extends the window is not documented. Usable only if sweeps are timed to follow the owner's re-consent.
- *Preferred: OAuth 2.0 client credentials (machine to machine).* An admin maps a certificate to an integration record, an entity and a role. Provision a dedicated view-only role, bound to the owner's entity if the client allows it. Certificates can be revoked, but the mapping must be recreated after a revocation or expiry, up to five active certificates are allowed per integration, entity and role, and the setup is cleared whenever a sandbox is refreshed.

**Git platform**
- Offboarding and role changes revoke the credentials and pause the assignment.
- The agent account can open pull requests and push to `sweep/*` branches only. It has no approve or merge rights and no write path to `definitions/` or `facts/` (branch protection and CODEOWNERS).
- Agent-opened pull requests need an approval from an account other than the author.
- Disputed terms with two owners can produce conflicting findings. They are recorded as `conflicted`, like testimony.

## 7. Restricted data
Findings carry the access label of the most restricted source touched and record identifiers and counts, not row-level amounts. Delivery to the owner needs a private inbox (a private repo or ticket queue) so nothing restricted reaches shared readers before the owner has reviewed it. Only submitted findings enter the shared repo.

## Open questions
- NetSuite: does a refresh extend the seven-day window, and can a machine-to-machine mapping be tied to an individual owner's entity with a view-only role? How does that show in NetSuite's audit trail?
- Procore: which route will the client allow, per-owner consent or a service account with a project allow-list?
- Where does the owner's private inbox live?
- Which platform features are available for author-versus-approver separation, CODEOWNERS and signed commits?
- Who are the owners? Every page is currently TBD, and no owner means no sweeps.
- Review expiry period and weekly cap per owner.
