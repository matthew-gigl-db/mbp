# L200-M — Genie Sub-agent Router

Matthew Giglia | Field Engineering
Version: 0.1-draft | Date: 2026-12-14 | Status: Design (decisions D11-D15 decided; implementation is build-2 request B32)

**Parent:** [L100 — Genie Ontology Modeled Knowledge SDK](L100-genie-ontology-modeled-knowledge-sdk.md)
**Wave:** Wave 6 (domain router; project-level cross-domain router), Wave 7 (subagent grants), Wave 8 (routing benchmarks)
**Request:** [B32](../plans/build-2/REQUESTS.md#b32-genie-sub-agent-routers-and-the-50-source-agent-limit)
**Research:** [genie-sub-agents.md](../research/genie-sub-agents.md)

## Scope

This component gives users one entry point over the Genie Agents the SDK creates, using Genie Agent subagents (Beta), and raises the per-agent data-source limit the SDK splits at.

### Decisions (build 2, decided 2026-12-14)

| # | Decision |
|---|---|
| D11 | Both a per-domain router over split subdomain agents and a project-level router across several domains (parent over domain-level agents). Same workspace only; at most 5 levels (parent = level 1) and 50 subagents per parent |
| D12 | `related_agents` pointer instructions stay as the fallback when sub-agents are off or not attached |
| D13 | Complementary to relationships, relationships first: the parent cannot join across subagents, so cross-subdomain and cross-domain data questions are answered by metric view relationships (L200-J) and the dashboard semantic model (L200-I); sub-agents add routing |
| D14 | Per-agent data-source limit 30 -> 50 per the current Genie Agent docs, as one named constant, verified by the platform-checks spike for API- and bundle-created agents |
| D15 | Documented as request B32 and this L200 |

### Agent limit (D14)

- `geniespace.MAX_DATA_SOURCES = 50`, the only literal; `config.AGENT_DATA_SOURCE_LIMIT` reads it.
- Split rule unchanged: `effective_max_per_agent = min(max_metric_views_per_agent, MAX_DATA_SOURCES)`; default `max_metric_views_per_agent` 50; `config_warnings` warns above 50; `validate_space` accepts 1-50 data sources.
- Safety: the constant carries a comment naming the source and the spike check. If the spike finds 30 for API- or bundle-created agents, only the constant changes back.

### Setting

`features.previews.subagents_mode: off | suggest | apply`, default `suggest` (D4).

| Mode | Behavior |
|---|---|
| `off` | Today's behavior: split agents with `related_agents` pointers |
| `suggest` | Generate router definitions and per-subagent guidance; write `docs/previews/subagents.md` (router summary, guidance per subagent, manual attach checklist, required permissions) and an owner request. Nothing is attached |
| `apply` | Attach subagents automatically only through a verified API, `serialized_space` / `genie_agents` field or bundle path. Blocked until the spike finds one; until then falls back to `suggest` with a warning and an owner request; the build never fails |

- `regulated_domain: true` forces `off`: subagents are Beta and not listed on the HIPAA / compliance pages.
- A sensitive-data guard keeps PII and regulated values (sample values, personal identifiers) out of generated descriptions and guidance.

### Wave 6: domain router

- Trigger: `plan_agents` returns more than one agent for the domain.
- Output: `ontology-genie-agents/agents/<domain>_router_agent.geniespace.json` (name proposed), with no tables, the domain description, and parent instructions limited to routing rules.
- Guidance per subdomain agent, generated from subdomain metadata (domain manifest), metric view names, measures and synonyms, and UC Pages terms in that subdomain; "don't ask it about ..." lines built from sibling agents; an explicit preference rule where subdomains overlap.
- Join-style questions are routed to the agent whose metric views carry the relationship (D13); the router never promises cross-agent joins.
- Run kit session 08c (wave 4, parallel with 07, 07b, 08, 08b; owns the router agent files and `docs/previews/subagents.md`), gate check `router_plan`.

### Project-level cross-domain router

- Input: `subagents.cross_domain_agents` (proposed key), a list of domain-level agents (or domain routers) in the same workspace.
- Output: one parent over those agents, with guidance from each domain's description and Pages terms.
- Checks: nesting depth at most 5 (counting the parent), at most 50 subagents per parent, no agent twice in a chain, no agents auto-created with dashboards, same workspace. A plan that breaks a rule is refused with a clear error.
- Run kit wave 16, session 20 (project level, after the per-domain waves), gate check `router_plan`. This is the natural entry point for the later estate-level phase.

### Wave 7: permissions

- The parent needs CAN EDIT for the deploying identity (developer in dev, per D5); each subagent needs CAN VIEW for the deploying identity and for every principal that can use the parent. Users without CAN VIEW on a subagent silently get partial answers, so the agent bundle grants CAN VIEW on every subagent to the parent's principals through the existing `agent_permissions` variables. Gate check `subagent_grants`.
- Preflight (`setup_project.check_previews`): the admin preview "Subagents in Genie Agents" is on; the CAN EDIT / CAN VIEW rules hold.

### Wave 8: routing benchmarks

- A routing category run on the parent in **Agent mode** (Chat mode ignores subagents): single-subagent questions, two-subagent questions, and negative questions.
- Routing failures (wrong, missing or extra subagent) are tracked separately from SQL failures.
- Tuning order: metric views first, then subagent titles, descriptions and guidance, then parent instructions.

## Dependencies

- L100 system-level patterns (governance, observability, security, error handling).
- L200-G (agent planning and `.geniespace.json` generation), L200-H (benchmarks and tuning), L200-J (relationships, D13), L200-I (dashboard semantic model, D13), L200-L (preview gating, D4).
- Build-2 requests B17 (spike), B18 (flags, preflight), B23 (relationships); implementation in B32.

## Open Questions

Answered by the B17 platform-checks spike:

1. Does `GET /api/2.0/genie/spaces/{id}?include_serialized_space=true` or `/api/2.0/genie/agents/{id}` return UI-attached subagents, under which key, and can the SDK write the same structure back (PATCH, POST or bundle)? This decides whether `apply` can be unblocked.
2. Does a bundle redeploy of a parent agent (`genie_spaces` `file_path`) remove subagents attached in the UI?
3. Is the per-agent data-source limit 50 for API- and bundle-created agents (D14)?
4. Routing behavior: shared synonyms across subdomains, whether guidance alone is enough, the 20-subagent-run cap per question, latency and cost with 2-5 subagent runs.
5. How benchmarks score a parent agent (final answer only? can expected SQL reference subagent tables?), and whether the Agent-mode conversation API exposes subagent research steps for observability.

## Testing Strategy

- Unit: `MAX_DATA_SOURCES` single source; 50-view domain plans one agent, 51 splits; `validate_space` accepts 50, rejects 51; warning only above 50.
- Unit: router plan for a split domain (no tables, one guidance entry per subdomain agent, sibling "don't ask" lines); `related_agents` kept on subdomain agents.
- Unit: cross-domain plan refused above 5 levels or 50 subagents, for a repeated agent, or for a dashboard-created agent.
- Unit: mode resolution (`regulated_domain: true` -> `off`; `apply` -> `suggest` while no attach path is verified); sensitive-data guard on guidance text.
- Template: CAN VIEW grants on every subagent for the parent's principals.
- Live (TPC-H with a reduced split threshold to force a split, then a second domain): router benchmark in Agent mode; routing failures reported separately.

## Deployment

Deployed as part of the Genie Build Waves pipeline through the agent bundle (DAB 2, `ontology-genie-agents`) in run kit wave 5 (single deployer). In dev the bundle runs in development mode on the feature branch (D5). Router agents are deployed like other agents; subagents are attached manually from `docs/previews/subagents.md` until `apply` is unblocked. See L100 for the overall orchestration model.
