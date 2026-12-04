# gap-loop (DRAFT)

How the brain improves: every "not established" and unresolved answer becomes a visible, countable gap that is routed to a named owner, closed by a human decision, and locked in as a regression test. The model does not learn from questions. The knowledge base gets better because gaps stop being invisible.

## Principles
- The agent records and reports gaps. It never contacts people, never fills a gap, and never certifies anything. Owners decide, by interview or pull request, as today.
- Asking many times does not make an answer true. Frequency only sets priority.
- Tooling gaps are not knowledge gaps. They are reported separately.

## 1. Gap record (written by the app, one per qualifying answer)
Stored with the retrieval log in the client's tenant. Raw question text and user ids stay there, not in git.

| Field | Meaning |
|---|---|
| `gap_id` | Hash of `topic` + `outcome`, so repeats group together |
| `asked_at` | Timestamp |
| `user_id` | Asking user (for distinct-asker counts; never shown in the register) |
| `question` | Raw text. Restricted by default; never lower than the highest label among the pages retrieved |
| `topic` | Short normalized label, e.g. `ebitda margin, data center ops` |
| `outcome` | `not_established`, `disputed`, `stale_or_draft`, `tool_unavailable`, or `security_flag` |
| `access_withheld` | `true` when the retrieval layer withheld a matching page from this caller. The weekly report lists these as possible access gaps, not knowledge gaps |
| `terms` | Defined terms involved, e.g. `project cost to date` |
| `likely_owner_role` | From the page, or the role the agent named, or `unassigned` |
| `pages` | Page ids retrieved and cited, if any |
| `query_id`, `model_reported` | Links to the retrieval log and the model that answered |

`tool_unavailable` is logged only to size the case for building the tier 1 tools. It never goes to a knowledge owner. `security_flag` (instruction-like text found in a page or tool result, see `SAFEGUARDS.md`) goes only to the client's security contact.

## 2. Gap register (derived, safe to keep in git)
`gaps/register.md`, rebuilt by script from the log. Topic level only: no question text, no user ids.

| Field | Meaning |
|---|---|
| `gap_id`, `topic`, `outcome`, `terms` | As above |
| `asks`, `distinct_askers` | Counts over the review window |
| `first_seen`, `last_seen` | Dates |
| `owner` | Named person or role; `unassigned` is itself a finding |
| `status` | `open` → `assigned` → `answered` (proposed page exists) → `closed` (certified or consciously declined) |
| `closed_by` | Page id or decision reference |

## 3. Weekly gap report
A scheduled job builds it; a person reviews and sends it. Sections:
1. **Needs a leadership decision:** `disputed` gaps, each linking the competing `proposed/` pages and the leadership brief row.
2. **Needs an SME answer:** `not_established` gaps by owner, ranked by `distinct_askers` then `asks`.
3. **Going stale:** certified pages inside 30 days of `valid_until`, plus `stale_or_draft` answers.
4. **Tooling:** `tool_unavailable` counts per system, as input to the Phase 2 tool build.
5. **Unassigned:** gaps with no owner. These go to the project sponsor.

Defaults, tunable: surface a `not_established` gap after 3 asks from 2 or more distinct users within 30 days; surface a `disputed` gap on its first occurrence; cap each owner's section at 10 items.

## 4. Closing a gap
1. Owner answers through an SME interview (`INTERVIEWER.md`) or a pull request that adds or promotes a page.
2. `schema/validate.py` passes.
3. The original question, or a close paraphrase, is added to `evals/golden.yaml` with the now-expected behavior.
4. `evals/run_evals.py` passes on the new question.
5. Register status moves to `closed` with `closed_by` set.

A closed gap reopens automatically if the page that closed it expires (`valid_until` lapses) or its status leaves `certified`.

## Guardrails
- Restricted content: gap records inherit the access label of the most restricted page touched. The register carries topic labels only, so it can be shared more widely than the log.
- Retention: the client sets how long raw questions are kept. The register does not depend on them.
- Sponsor visibility: the report shows owners what is waiting on them, not which user asked.
- Privacy: do not use gap records to evaluate or rank individual users.

## Related
Proactive review work that drafts answers to gaps ahead of questions is in `specs/proactive-work.md`. It uses the same closing steps in section 4.

## Open questions
- Who owns the weekly review and sends the report (project sponsor, a data steward)?
- Where the register lives and how owners are notified in the client's environment (email, Teams, tickets)?
- Retention period for raw question text.
