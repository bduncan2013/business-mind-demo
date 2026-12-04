# demo-app-scope (DRAFT)

A thin, client-hosted chat front end for the demo. Purpose: prove the grounding idea (cited, tiered answers and a clear "not established" state) with every control in one place, so nobody points a personal tool at the brain and sidesteps them.

## In scope
1. **Sign-in:** through the client's single sign-on, so every question carries a real user identity.
2. **Chat screen:** sends questions to whatever model deployment Foundry exposes. The deployment name is read from configuration; the app never chooses a model.
3. **MCP connection:** definition and fact lookups from the brain, plus the read-only tier 1 tools from `specs/`. For the demo the live tools can be stubs that return "unavailable".
4. **Answer display:** citation and tier shown next to every claim, plus an explicit "not established" state when nothing covers the question.
5. **Retrieval log (persistent):** user, timestamp, question, pages and tools used, what was cited, and which model answered. Lives in the client's tenant.

6. **Gap record:** when an answer ends in "not established", an unresolved dispute, or stale or draft content, the app writes a gap record alongside the retrieval log (format in `specs/gap-loop.md`). For the demo, a script can summarize the log into a weekly gap report. The agent itself never contacts anyone.

## Deliberately out of scope for the demo
- Conversation history. The conversation lives in the session only and clears when closed. If history is added later it holds question text and cited content, so it must also live in the client's tenant.
- Admin screens.
- Automatic notification of owners. For the demo the gap report is generated and reviewed by a person.
- Permissions beyond sign-in.

## Design rules
- **Render model output as plain text with safe markdown only.** No external images, no auto-loading links, no HTML. Add a content-security policy that blocks requests to other origins. This stops a poisoned page from carrying brain content out through an image or link in an answer (`SAFEGUARDS.md`).
- Model choice lives in the client's configuration. Azure Policy can restrict which models may be deployed; the agent config names the exact deployment; the eval harness records which model answered each question, so a silent swap shows up.
- The brain stays plain files plus MCP, so the front end is swappable.
- Demo content is synthetic, so the full flow, including abstention, can be shown without real client data.
- Stack: Node and SvelteKit, matching the rest of the build. An open-source MCP-capable chat front end self-hosted behind single sign-on is the fallback if a custom client proves heavier than expected.

## Open questions
- Which Foundry deployment type (Azure-hosted vs Anthropic-hosted) the client will use. See the platform and security section of `leadership-decision-brief.md`.
- Who owns and maintains the app and MCP tools after handover.
