# Genie Agent Subagents

Matthew Giglia | Field Engineering
Version: 0.1 | Date: 2026-12-14 | Status: Draft (research, not yet verified on platform)

## Summary

A Genie Agent can now attach **other Genie Agents as subagents** (Beta, released 2026-12-02). The agent they are attached to is the **parent agent**.
- **How a question is answered:** in Agent mode, the parent agent picks the relevant subagents, asks each one a question, and combines their answers, tables, charts, and SQL into its response.
- **Isolation:** each subagent keeps its own data, instructions, and example queries.
- **Access:** each subagent queries data **as the end user**.

For the SDK, this is the native way to give a split domain (more metric views than one agent can hold) a single entry point, instead of relying only on `related_agents` pointer instructions.

**Gap that shapes the design:** the public docs describe attaching subagents **only in the UI**. Neither the `serialized_space` format (`genie_spaces` DAB resource) nor the newer structured definition (`/api/2.0/genie/agents`, `genie_agents` DAB resource) documents a subagent field. Until that is verified, a parent "domain router" agent is a **suggest** feature (generated config plus a manual attach step), not a fully automated **apply** feature.

**Side finding:** the current Genie Agent limit is **50 tables, views, or metric views per agent**, while the SDK splits at `MAX_DATA_SOURCES = 30`. Re-check this against the API limit (see Open questions).

## Status

| Capability | Status | Date / version |
|---|---|---|
| Subagents in Genie Agents | **Beta**. A workspace admin turns on *Subagents in Genie Agents* on the Previews page | Released 2026-12-02 |
| MCP tools in Genie Agents | GA | 2026-11-20 |
| Genie Agent Mode, Genie Agents Flash mode | GA. Listed on the HIPAA compliance page | current |
| `genie_spaces` DAB resource (`serialized_space` / `file_path`) | GA, direct engine | Databricks CLI 1.3.0+ |
| `genie_agents` DAB resource (structured `definition`) and `/api/2.0/genie/agents` | Available, direct engine | Databricks CLI 1.29.0+ |
| Supervisor Agent, Knowledge Assistant | **Legacy**: not recommended for new systems. Public docs point to Genie Agents, the Agent Bricks CLI, and Knowledge Assistant to Genie Agent migration | Legacy since Oct 2026. Field guidance: end of life no earlier than Feb 2027 |
| Genie multi-agent systems on Model Serving (custom agents) | Public Preview. For new agents, Databricks recommends the Agent Bricks CLI | current |

## Key capabilities

### How subagents work

1. **The parent agent chooses subagents** using each subagent's **title and description**, the **guidance** the author wrote for that subagent in the parent agent, and the parent agent's own instructions.
2. **The parent agent asks each chosen subagent a question.** Subagents answer in Agent mode.
3. **Each subagent answers from its own data** and returns its answer, along with any tables, charts, and SQL it produced.
4. **The parent agent combines the results** into one response. Its research steps show each question sent to a subagent and what came back.
5. **Nesting:** subagents can have their own subagents.
6. **Subagents-only parents:** a parent agent can have only subagents and no tables.

### Setup

- **UI:** *Configure > Data > Add > Genie Agent*, or the *Genie agents* tab in the create dialog.
- **Per-subagent guidance:** click the subagent's name in *Configure > Data* and fill in the **Guidance** field. Example: "Ask this agent about support cases ... Don't ask it about revenue." When subagents overlap, the guidance should say which one to prefer.
- **Requirements:**
  - The preview is turned on.
  - **CAN EDIT** on the parent agent.
  - **CAN VIEW** on each agent you attach.
  - All agents are in the **same workspace**.
  - **Genie Agents created automatically alongside dashboards can't be subagents.**

### Permissions and identity

- **Compute vs. data:** compute runs with the warehouse credentials the author embedded. Data access is evaluated as the **end user**, and that still holds when a parent asks a subagent. Unity Catalog row filters and column masks apply as if the user had asked the subagent directly.
- **Partial access:** a user gets answers only from subagents they have **CAN VIEW** on. The parent agent skips the others and answers with the rest. The same rule applies to volumes and MCP connections.
- **RBAC:** if the user has assumed a role, data access is evaluated as the role.

### Benchmarks

- **Size:** up to 500 benchmark questions per agent.
- **Modes:** Chat mode or **Agent mode** (the default), with an LLM judge rating each response Good or Bad. A benchmark run on the parent agent in Agent mode is the natural way to evaluate routing.
- **Review:** Genie Code can analyze a benchmark run and suggest context improvements.
- **Not documented:** whether benchmark scoring separates parent and subagent results, or how it checks "which subagent answered".

### MCP tools (GA 2026-11-20)

- **Sources:** a Genie Agent can attach Databricks-provided connectors (Google Drive, Gmail, Calendar, Microsoft 365, Atlassian, Asana, Slack, GitHub, Glean (Beta)) and external MCP servers registered in Unity Gateway. They are used in Agent mode.
- **In `serialized_space`:** `data_sources.mcp_connections[]` takes `connection_name`, an optional `guidance`, and `disabled_tools`. This is the closest documented analogue to per-subagent guidance, and it suggests what a future subagent field could look like (unconfirmed).

## Limitations and caveats

- **Beta.** Gated per workspace on the Previews page. Beta features are not on the HIPAA or compliance-profile pages unless listed; *Subagents in Genie Agents* isn't listed, while Genie Agent Mode is. **Treat subagents as not yet eligible for regulated (PHI/PII) production** until they are listed.
- **Agent mode only** (including Flash). **Chat mode ignores subagents**, so a parent agent asked in Chat mode can't route. This matters for the Chat-mode conversation API, Chat-mode benchmarks, and embedded clients.
- **Limits:**
  - Up to **50 subagents** per parent.
  - **Up to 5 levels deep**, counting the parent as level 1.
  - **Up to 20 subagent runs per question** across all levels.
  - No agent can be asked twice in the same chain.
- **No direct access to subagent data:** the parent agent **can't query its subagents' tables directly**. Cross-domain *joins* still have to happen inside one agent (or in the semantic layer). The parent only combines answers.
- **Same workspace only.** Account-level Genie One cross-workspace chat (2026-11-20) is a different mechanism.
- **No documented API, `serialized_space`, or DAB field for subagents** (UI only, per the public docs as of this date).
- **Routing depends on metadata:** wrong or missing subagent choices are usually down to vague titles, descriptions, or guidance. The troubleshooting docs list Chat mode, missing CAN VIEW, overlap, and the 20-run limit as the usual causes.

## Subagents vs. semantic-layer approaches

| Need | Use | Why |
|---|---|---|
| Combine measures from two facts at different grains in **one answer** (for example, tickets per sale) | Query-time joins (Beta) or YAML joins, inside one agent | `MEASURE()` keeps each source's grain, and a parent agent can't join subagent tables |
| Declare how metric views relate, so any tool joins them the same way | Relationships between metric views (Beta) | Metadata in UC, read by AI and BI tools |
| One entry point over several domain agents, each separately curated, owned, and permissioned | **Subagents (Beta)** | Routing plus combining answers. Governance and curation stay per domain |
| More than one agent's limit of metric views in a single domain | Split agents plus a parent router (subagents), with metric view relationships inside each agent | Keeps each agent under the data-source limit while giving users one place to ask |

The two approaches are complementary: semantic-layer joins make each agent correct, and subagents make many agents usable as one. See `metric-view-joins-and-relationships.md`.

## Implications for the SDK

### What the SDK does today

- **Splitting:** `geniespace.plan_agents` splits a domain at `effective_max_per_agent = min(max_metric_views_per_agent, MAX_DATA_SOURCES)`, with `MAX_DATA_SOURCES = 30`. The default `max_metric_views_per_agent` is 50 (build-2 request B4 moves it to 30). Up to the limit there is one `<domain>_agent`. Above it there is one agent per subdomain (metric views without a subdomain go to `general`), numbered when a subdomain is still too large.
- **Cross-references:** split agents list each other in `related_agents`, and Wave 6 curation turns that into pointer instructions.
- **No routing:** there is **no parent or router agent** and no routing. A user has to know which subdomain agent to ask.

### Candidate features (build 2, behind preview flags per B18)

1. **Wave 6: parent domain-router agent.** Setting: `subagents_mode: off | suggest | apply` (default `off`).
   - **off:** today's behavior.
   - **suggest:** when `plan_agents` returns more than one agent, also generate a parent agent, `<domain>_router_agent`, with:
     - no tables (or only shared conformed-dimension metric views);
     - the domain description;
     - one guidance entry per subdomain agent, generated from that agent's metric view list, measures, and synonyms, with "don't ask it about ..." lines built from the sibling agents;
     - a router benchmark set (see 3).

     Write a `docs/subagents/attach_plan.md` checklist for the manual UI attach step.
   - **apply:** attach subagents automatically **only after** a platform check confirms a supported API, `serialized_space`, or `genie_agents` field. Until then `apply` falls back to `suggest`, with a warning.
2. **Preflight:** `setup_project` probes whether the *Subagents in Genie Agents* preview is on, and checks that the deploying identity has CAN EDIT on the parent and CAN VIEW on each child. Never attach dashboard-generated agents.
3. **Wave 8: routing benchmarks.** Run the parent agent's benchmarks in **Agent mode**. Add questions that should go to exactly one subagent, questions that need two subagents, and negative questions. Track routing failures separately from SQL failures. Tuning order stays "metric views first": fix subagent titles, descriptions, and guidance before adding parent instructions.
4. **Wave 7 permissions:** grant CAN VIEW on each subagent to the same principals as the parent. Otherwise users silently get partial answers.
5. **Compliance flag:** in regulated domains, keep `subagents_mode` at `off` or `suggest` until subagents appear on the compliance pages.
6. **Revisit the split threshold:** if the 50-table UI limit also applies to the API and DAB, consider raising `MAX_DATA_SOURCES` to 50 (B17 platform check). Fewer, larger agents plus metric view relationships may beat many small agents behind a router; benchmark both.
7. **Genie Factory (next phase):** a parent agent over certified domain agents becomes the natural estate-level entry point, with domain agents kept separately owned.

## Open questions to test

- Does `GET /api/2.0/genie/spaces/{id}?include_serialized_space=true` (or `/api/2.0/genie/agents/{id}`) on a parent agent with UI-attached subagents return them? If so, under which key? Can the SDK write the same structure back through PATCH, POST, or DAB?
- Does a DAB redeploy of a parent agent (`genie_spaces` `file_path`) **remove** subagents that were attached in the UI, given that the definition is replaced as a whole on update?
- Is the per-agent data-source limit 30 or 50 for API and DAB-created agents ("subject to workspace-specific limits")? This decides whether `MAX_DATA_SOURCES` should change.
- How are benchmark results scored for a parent agent: on the final answer only? Can expected SQL reference a subagent's tables?
- How does routing hold up on synonyms shared across subdomains? Is subagent guidance enough, or are parent text instructions also needed (at most 1 text instruction block per agent in `serialized_space`)?
- What are the latency and cost per question with 2 to 5 subagent runs, compared with a single 50-table agent?
- Does the Genie Agents conversation API (Agent mode) expose subagent research steps for observability and tracing?
- Are subagents exposed when a parent agent is used through the Genie Agent MCP server or from Genie One?

## Sources

- Create and manage a Genie Agent (Add Genie Agents as subagents, limits, technical requirements): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/set-up/
- Genie Agents concepts (How subagents work, How data access works): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/concepts/
- Use a Genie Agent to explore business data (Ask an agent that uses subagents): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/talk-to-genie/
- Troubleshoot Genie Agents (A subagent isn't used): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/troubleshooting/
- Genie Agents overview: https://learn.microsoft.com/en-us/azure/databricks/genie-agents/index/
- Test and monitor a Genie Agent (benchmarks, Agent mode): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/monitor/
- Tune Genie Agent quality (instruction and snippet limits): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/tune-quality/
- Use the Genie Agents API (`serialized_space`, `mcp_connections`, validation rules): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/conversation-api/
- Manage Genie Agents using the API (`/api/2.0/genie/agents`, `genie_agents` bundle resource): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/manage-using-api/
- Declarative Automation Bundles resources (`genie_spaces`, `genie_agents`): https://learn.microsoft.com/en-us/azure/databricks/dev-tools/bundles/resources/
- Connect a Genie Agent to MCP tools and sources: https://learn.microsoft.com/en-us/azure/databricks/genie-agents/external-tools/
- Genie Agent MCP server: https://learn.microsoft.com/en-us/azure/databricks/agents/mcp-tools/genie-agent/
- Legacy agent offerings: https://learn.microsoft.com/en-us/azure/databricks/agents/legacy/index/
- Use Supervisor Agent (legacy): https://learn.microsoft.com/en-us/azure/databricks/agents/agent-bricks/multi-agent-supervisor/
- Migrate a Knowledge Assistant to a Genie Agent: https://learn.microsoft.com/en-us/azure/databricks/agents/agent-bricks/knowledge-assistant-migrate-to-genie-agents/
- Use Genie in multi-agent systems (Model Serving): https://learn.microsoft.com/en-us/azure/databricks/agents/custom-agents/model-serving/multi-agent-genie/
- HIPAA compliance features: https://learn.microsoft.com/en-us/azure/databricks/security/privacy/hipaa/
- AI/BI and Genie One release notes 2026 (subagents Beta 2026-12-02; MCP tools GA 2026-11-20): https://docs.databricks.com/aws/en/ai-bi/release-notes/2026
- Related SDK docs: `genie-agent-api-deployment.md`, `metric-view-joins-and-relationships.md`, `../design/L200-G-genie-agent-curator.md`, `../plans/build-2/REQUESTS.md` (B17, B18)
