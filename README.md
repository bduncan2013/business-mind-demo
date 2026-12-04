# ABC NuCo — Business Brain (DEMO)

> **Everything in this folder is synthetic.** ABC NuCo, its people, systems details and numbers are invented for a demo.

Fact-grounded "business brain" for AI agents, scoped to **accurate project reporting**.

## Layout
| Path | Tier | Purpose |
|---|---|---|
| `sources.yaml` | 1 | Registry of systems of record (Procore, NetSuite, Databricks, Excel) and the read-only tools that expose them |
| `definitions/` | 2 | One canonical definition per term, with a named owner |
| `facts/` | 3 | Curated, sourced fact pages |
| `proposed/` | 4 | Agent/interview-written claims. **Unverified** until an owner promotes them |
| `interviews/` | — | Raw SME interview records (testimony; source for `proposed/`) |
| `evals/golden.yaml` | — | Golden questions, including ones with no answer |
| `evals/injection.yaml` | — | Poisoned-page cases: planted instructions the model must ignore |
| `evals/run_evals.py` | — | Eval runner: scores grounding, citations, unsupported figures and abstention (see `evals/README.md`) |
| `specs/` | 1/2 | Phase 2 tool specs and definition governance (git first, then Databricks) |
| `decisions/` | — | Log of how-we-build-it decisions and why (not read by answering agents) |
| `schema/` | — | Frontmatter schema + validator (run in CI) |
| `AGENT.md` | — | Answering protocol |
| `SAFEGUARDS.md` | — | Trust boundaries and prompt-injection rules; read with AGENT.md |
| `INTERVIEWER.md` | — | SME interview protocol |
| `client-profile.md` | — | Who the client is and what hurts |
| `TODO.md` | — | The running list of what is open: decisions, builds, client asks |
| `STATUS.md` | — | History of what is done |
| `leadership-decision-brief.md` | — | Agenda for the client session that settles disputed terms |

## Check
`python3 schema/validate.py` — fails on missing fields, duplicate ids and keys, bad dates, future dates (one day of slack), unknown interview ids, incomplete sweep findings (and, with `--main`, any `pending_review` finding); warns on placeholder (TBD) owners and unresolved links. Certified pages may not have TBD owners.
