# brain-mcp (design confirmed 2026-12-04, D-011; not built)

How the answering agent retrieves brain pages (tiers 2 to 4) over MCP. Tier 1 live-system tools are specified separately in `procore-readonly.md` and `netsuite-readonly.md`. Today the eval runner pastes every page into the prompt; the demo app needs something that enforces access, scales, and keeps disputed terms together.

## 1. Approaches compared
| | A. Load everything | B. Search tools | C. Precomputed map (derived index) |
|---|---|---|---|
| How | All pages in the prompt | Model calls list, search and get-page tools | CI builds an index of terms, aliases and links; a deterministic lookup pre-fetches matches before the model runs |
| Model calls per question | 1 | 1 plus one more per tool hop | 1 (plus an optional follow-up hop) |
| Latency | Lowest at demo size; grows with page count | Highest: each hop is another model turn | Low: lookup happens outside the model |
| Compute and cost | Every page on every question | Only what is fetched, plus extra turns | Only what is matched |
| Access filtering | Needs a different prompt per clearance level | Natural: filter inside each tool | Natural: filter before anything enters context |
| Main failure | Cost and context limits as pages grow | Model fetches the wrong page or misses a competing definition | Wording the map has never seen routes nowhere |
| Right when | Fewer than roughly 100 short pages; as the test baseline | Open-ended questions and follow-ups | Common terms and known synonyms |

**Recommendation: combine them.** A small always-in-context catalog, a deterministic alias router that pre-fetches matches and their conflict sets, and search and get-page tools for everything else. Keep load-everything as the eval baseline and measure how much retrieval loses against it.

**Build in stages.** Access control does not need retrieval. At the current size (about 43 short pages) loading everything is cheap, so **stage 1** is a server that filters pages by the caller's access and then loads every page they may see. That enforces access with no router and no search, so retrieval cannot hide failures in the first eval results. **Stage 2** adds the catalog, alias router and tools when page count or measured cost justifies it (the D-001 revisit logic). The design below is the stage 2 target.

## 2. Design
**Catalog (always in context).** One line per page the caller may see: id, title, tier, status, aliases, one-line summary. Target: under about 5,000 tokens. Beyond that, the catalog lists tier 2 and 3 terms only and the rest is reached by search.

**Alias router (before the model call).** Normalize the question, match terms and aliases (exact first, then fuzzy), then expand each matched page with its **conflict set**: every page it links to or that links to it, such as the competing `proposed/` claims behind a disputed definition. Apply the access filter. Attach the result as retrieved pages. No match means nothing is pre-fetched, and the model works from the catalog and the tools. The router also reads `sources.yaml` (`authoritative_for`) to name which tier 1 tool applies to a live figure.

**Tools (read-only, run as the caller)**
| Tool | Returns |
|---|---|
| `brain_catalog()` | The catalog for this caller |
| `brain_get_page(id)` | The page, its related ids, and the full conflict set. A disputed term can never be fetched one side at a time |
| `brain_search(query, tiers?, limit)` | Ids, scores and short snippets (keyword search first; vectors later if needed). Snippets are never citable; only `brain_get_page` content is |

Every response carries provenance: `page_id`, `tier`, `status`, `verified_on`, `valid_until`, `access`, `content_sha`, `brain_commit`, `tool_spec_version`. Errors are explicit objects. A search with no hits returns `no_match`, which the agent treats as "not established". Page bodies and result counts are capped. All returned content is wrapped as data (see `SAFEGUARDS.md`). The chat agent has no write tool; sweeps use the pull-request path in `proactive-work.md`.

## 3. Access filtering
- The server maps the caller's single sign-on claims to the labels they may see. Filtering happens at every exit: catalog, router, search, get-page, and link expansion, so a related id is hidden if its page is.
- Pages with no label are treated as restricted (fail closed).
- Search filters on the label before any snippet is generated, so restricted text never leaks through a snippet.
- **Withheld pages.** Every response carries `withheld: true|false` (a flag only: no ids, titles, counts or snippets). It is true when a page that matches the question was filtered out for this caller. The agent then answers "not established in the pages you can access" and never plain "not established", because from the company's view the answer may exist. The gap record sets `access_withheld: true` so the owner sees a possible access gap (`specs/gap-loop.md`). The restricted page itself stays hidden.
- Today labels are `internal` and `restricted`. If the client needs finer audiences, add an `audience` field mapped to groups. The enforcement point stays the same.
- Test with personas: an unprivileged user must never see a restricted id or content in the context or the retrieval trace.

## 4. The derived index
Built in CI on every merge to `main` as an artifact, not committed. It holds pages (id, path, tier, status, access, title, summary, aliases, hash), alias to ids, link edges with direction, conflict sets, and the term to system map from `sources.yaml`. Its hash is `brain_commit`. It is disposable and rebuilt from the files (decision D-001).

**Schema and validator additions needed** (not done yet)
- Optional `aliases` and one-line `summary` on tier 2 and 3 pages.
- Alias uniqueness across pages, and aliases that collide with another page's id or title fail validation.
- Unresolved links on certified pages become errors instead of warnings.
- Disputed terms must link both ways: every competing `proposed/` page that a definition lists must link back to it, and a definition marked disputed must list at least two competing pages. Otherwise the conflict set silently returns one side, so the validator fails it.
- Later, optional typed relations (`conflicts_with`, `implements`, `uses`, `derived_from`) once links alone are not enough.

## 5. Latency and compute (targets to confirm by measurement)
- Router hit: one model call, at most one follow-up tool hop. Router miss: at most three hops, then the agent answers "not established" or asks a clarifying question. Hard cap of four.
- Pages in context per answer: aim under about 30 KB.
- Prompt caching: the protocol files plus the catalog form a stable prefix, cacheable per clearance level.
- Cost grows with pages retrieved, not with pages in the brain.
- Log `hops`, `tokens_in`, `retrieval_ms` and `brain_commit` for every answer, so these targets become measurements.

## 6. Evaluation
- Baseline: load-everything mode in `evals/run_evals.py`.
- Add a retrieval mode that runs the same golden questions through the router and tools. Compare answer checks, whether the retrieved set contained every page the baseline cited plus the full conflict set, hops and tokens. A question that passes the baseline but fails retrieval is a retrieval bug.
- New golden cases: synonym wording, a multi-hop question (cost code to GL account to crosswalk), a disputed term returning both sides, a zero-result query, an unprivileged persona, and a poisoned page (`evals/injection.yaml`).

## 7. Scale path
| Pages | Approach |
|---|---|
| Up to a few hundred | Catalog, router, get-page |
| Around a thousand | Catalog lists terms only; add keyword search |
| Many thousands | Add embeddings and reranking, sub-indexes by domain. This is the D-001 revisit trigger |
The files do not change at any step.

## 8. Build order
**Stage 1 (demo):** schema and validator rules including disputed-term links; server that filters by access and loads all permitted pages; the `withheld` flag; persona tests; retrieval log fields; wire into the demo app.

**Stage 2 (when justified):**
1. Schema and validator: aliases, summary, alias uniqueness.
2. Index builder in CI.
3. Server with `brain_get_page`, `brain_catalog` and keyword `brain_search` (Node, matching the stack).
4. Alias router and conflict-set expansion.
5. Access filter and persona tests.
6. Retrieval mode in the eval runner.
7. Wire into the demo app (swap the stage 1 loader).

## Open questions
- Where the server runs (client tenant) and how it receives the caller's single sign-on claims.
- Whether to expose a count of withheld pages.
- Fuzzy matching and synonym handling beyond hand-listed aliases.
- Embedding model and hosting, if ever needed.
- How a question matching several definitions is presented (always offer each, as `AGENT.md` already requires for disputes).
