# AI/BI Dashboards and Metric Views

Matthew Giglia | Field Engineering
Version: 0.2 | Date: 2026-12-14 | Status: Draft (research, not yet verified on platform)

## Summary

AI/BI dashboards consume Unity Catalog metric views in three ways (direct dataset, SQL dataset with `MEASURE()`, or a dashboard-scoped **local metric view**). They add a dashboard-scoped modeling layer, **dashboard relationships** (GA), that can use metric views as nodes. Dashboards deploy natively with DABs (`dashboards` resource, `.lvdash.json`), and Genie Code can import Tableau and Power BI files into new metric views plus a dashboard. This makes a generated "companion dashboard" a realistic SDK feature. Genie One can draw on dashboards as context, but at lower authority than governed assets. Genie Agents can't use dashboards or local metric views at all, so governed KPIs belong in UC metric views (v0.2).

| Feature | Status | Date |
|---|---|---|
| Local metric views | Public Preview / **GA** | 2026-04-09 / **2026-08-20** |
| UC metric views in dashboards use the same low-code editor and can be extended locally (**not** UC metric views with parameters) | Released with local metric views GA | 2026-08-20 |
| Export a dashboard dataset as a metric view (UI or Genie Code) | Public Preview | current |
| Local metric views: parameters, wildcard expressions | Added | 2026-06-18 |
| Dashboard relationships | Private Preview / Public Preview / **GA** | 2026-06-18 / 2026-07-01 / **2026-10-29** |
| Cross-dataset filtering, relationship-scoped filters | Public Preview | 2026 |
| Dataset materialization expanded to SQL datasets | Beta | 2026-10-01 |
| Genie Code imports UC metric view relationships into dashboard relationships | Released | 2026-11-05 |
| Custom calculations can reference other calculations | Released | 2026-11-12 |

## Key capabilities

### Datasets over metric views

- **UC metric view as the data source:** the dataset includes all fields and measures. You **can't** edit the query to drop columns or add filters, but you can add custom calculations.
- **SQL dataset that references a metric view:** use this to filter or reshape. Every measure must be wrapped in `MEASURE()`.
- **Metric view parameters:** call the metric view as a table-valued function with named arguments, for example `FROM cat.sch.mv(discount => :discount)`. Bind the argument to a dashboard parameter and filter widget so viewers choose the value at runtime.
- **Local metric views (GA 2026-08-20):** fields, measures, joins, filters, and parameters defined in the dashboard UI, at a fixed grain. Build one from tables, or **extend a UC metric view** (read-only access to it is enough). **Export to Metric View** promotes it to Unity Catalog.
  - **Requirement:** CAN USE on a SQL warehouse.
  - **Limits:** no IDENTIFIER parameters, no SQL with GRANT statements, and value lists can't be edited in YAML mode.
  - **Intended uses:** prototyping, dashboard-specific analysis, users without UC write access, and testing before promotion. For metrics shared with Genie Agents or other tools, use UC metric views.
- **UC metric views in the dashboard editor:** since local metric views went GA, UC metric views added to a dashboard use the same low-code editor and can be **extended locally** with dashboard-only fields and measures. **UC metric views that define parameters can't be extended.**
- **Export a dataset as a metric view (Public Preview):** turn a SQL dataset into a UC metric view from the dataset menu, or with Genie Code ("Export to Metric View"). Measures and dimensions already defined on the dataset carry over.
- **Databricks guidance:** use local metric views rather than custom calculations for reusable logic. Keep custom calculations for one-off metrics on a single SQL dataset.

### Dashboard relationships

- **What they are:** a traversable join graph across datasets with reusable **cross-dataset measures**, at dynamic grain (multi-fact, multi-grain). The engine resolves the joins each visualization needs at query time, and filters on dimensions propagate to related facts.
- **Metric views as nodes:** the metric view handles single-grain logic, and relationships handle the multi-fact layer on top.
- **Exporting to UC:** Genie Code can export a dashboard relationship as a **UC relationship between metric views (Beta)** when both datasets are UC metric views. Since 2026-11-05 it can also import UC metric view relationships into dashboard relationships.
- **Requirements:** CAN EDIT on the dashboard, CAN USE on a SQL warehouse, and at least two datasets.

### Other relevant capabilities

- **DevOps:** DAB `resources.dashboards.<key>` with `display_name`, `file_path: *.lvdash.json`, and `warehouse_id` (CLI 0.232.0+). The Lakeview REST API, Terraform, Git folders, and `.lvdash.json` import/export are also supported.
- **Companion Genie Agent:** see [Companion Genie Agent](#companion-genie-agent) below.
- **BI migration:** "Import from Tableau / Import from Power BI" (Genie Code) builds an AI/BI dashboard connected to **metric views that mirror the source business logic**, and creates dashboard relationships when it detects them. Bulk import is supported. Separately, `/importBI` in Genie Code turns `.twb`, `.twbx`, `.tds`, `.tdsx`, `.pbit`, or `.tmdl` files (uploaded, or in a UC volume) into a metric view only.
- **Performance:** datasets under 100 MB and 100,000 rows are cached client-side. Scheduled refresh and dataset materialization (Beta) are available.

### How Genie One and Genie Agents use dashboards

- **Genie One answers from dashboards:** its chat draws on Genie Agents, dashboards, queries, metric views, connected data sources, and more, and cites the sources it used. Account-level Genie One is also an account-wide discovery and search surface for dashboards, Genie Agents, and apps.
- **Learned knowledge (Genie Ontology):** Genie automatically extracts snippets from existing assets and usage, including **dashboards**, metric views, SQL queries, and Genie Agents. Snippets cover metric definitions, authoritative sources, and business rules. Building dashboards feeds learned knowledge; nothing has to be created just to produce snippets.
- **Permission-gated:** a user only gets snippets derived from assets they can access. To keep stale or experimental dashboards out of answers, restrict access to them.
- **Authority and conflicts:** each snippet gets an authority score based on its source, how often it is used, and how fresh it is. Conflicts are resolved by authority signals such as certification, popularity, and author. **Modeled knowledge (UC metric views, domains, Pages, certification), certified assets, and curated Genie Agents generally take precedence over learned knowledge.** If Genie can't resolve a conflict, it may ask the user to clarify.
- **Dashboard certification:** `system.certification_status` (`certified` / `deprecated`) applies to dashboards, as well as tables, views, metric views, Genie Agents, apps, notebooks, and Pages. It needs ASSIGN on the governed tag. Search by certification tag isn't supported for dashboards, Genie Agents, or apps.
- **Genie Agents can't use dashboards:** a Genie Agent's sources are UC tables, views, metric views, volumes, MCP connections, and subagents. It can't use dashboards, dashboard datasets, dashboard relationships, or local metric views. Those reach Genie Agents only once exported to UC.
- **Not documented:** whether learned-knowledge mining reads dashboard-scoped semantic models (local metric views, dashboard relationships) specifically. See Open questions.
- **Cross-surface consistency:** the only explicit statement is the starter-journey troubleshooting note. If a dashboard and a Genie Agent return different KPI values, check that both read the same metric view, "so they use the same measure definitions." Nothing is said about local metric views.

### Companion Genie Agent

- **Created automatically on publish:** when a dashboard is published, the **Enable Genie** toggle is on by default and Databricks generates a companion Genie Agent from the dashboard's datasets and visualizations. Viewers open it with **Ask Genie**.
- **Alternatives:** the author can instead **link an existing (curated) Genie Agent**, or **turn the toggle off**.
- **Limits:**
  - At most **30 dashboard datasets** are included.
  - Its **instructions can't be edited** in the Genie Agent UI; it updates when the dashboard is republished.
  - Dashboard filters don't carry over to a *linked* agent.
  - Some datasets are ignored (non-constant IDENTIFIER clauses, temporary views or functions, volume references).
  - **Dashboard-generated Genie Agents can't be attached as subagents.**
- **Credentials:** an autogenerated agent follows the dashboard's credential model (embedded or viewer). A linked agent keeps its own settings.
- **Dashboard Insights (Beta):** generates insight cards from line, bar, area, and combo charts on published dashboards with embedded credentials.
- **SDK decision D6:** the SDK ignores the companion agent. It neither relies on it nor configures it; the SDK's own curated Genie Agent is the one benchmarked and tuned.

## Limitations and caveats

- **Dashboard relationships:**
  - They only exist inside their dashboard and can't be reused on other surfaces.
  - Each relationship is a single equality join.
  - Only Many-to-One and One-to-Many are supported. Many-to-many needs a bridge table, and cycles or ambiguous paths aren't supported.
  - **A dashboard can have at most one semantic model.**
- **Direct UC metric view datasets:** columns can't be excluded and filters can't be applied in the dataset. Use a SQL dataset for that.
- **Local metric views and relationships don't create UC objects**, so Genie Agents and other tools can't see them until they are exported. Genie One may still learn from dashboards, but at lower authority than governed assets.
- **Parameterized UC metric views can't be extended locally.**
- **Companion Genie Agent:** 30-dataset cap, instructions can't be edited, and it can't be a subagent.
- **Release timing:** releases are staged, so a feature can reach a given workspace a week or more after the release-note date.

## Implications for the SDK

Decisions D1-D9 were taken by the owner on 2026-12-14 (see `../plans/build-2/REQUESTS.md`).

1. **Wave 7.5 - Companion dashboard (B20, B21).**
   - **D1:** the dashboard deploys inside the existing agent bundle (DAB 2 `ontology-genie-agents`) via `resources.dashboards`, so AI/BI dashboards and Genie Agents ship together in one wave. There is no third bundle. It uses the same `var.target_catalog` and `warehouse_id` parameterization as the Genie Agent.
   - **D2:** **one dashboard per domain** (never one per subdomain or per Genie Agent), covering the metric views of all the domain's subdomains. Cross-subdomain relationships are modeled into that dashboard's single semantic model, which meets the one-semantic-model-per-dashboard limit by design.
   - **Datasets:** prefer **SQL datasets over the generated metric views** (`MEASURE()` with dashboard parameters bound to metric view parameters) over direct metric view datasets, so per-widget filters and column subsets are possible.
2. **D3 - one shared relationship file per domain.** `relationships/<domain>.yml` is the single source of truth. It renders to dashboard relationships (GA, applied) and to UC `ALTER VIEW ... ADD CONSTRAINT` metric view relationships (Beta, suggested or applied), so the two can't drift apart. No dashboard-only relationships.
3. **D5 - draft first, publish per target.**
   - **Dev:** dashboards are built on a feature branch and deployed through bundle development mode into a dev catalog and schema, so the developer is the run-as user and dashboards deploy as **drafts**.
   - **Promotion:** publishing, data access mode, and run-as identity are per-target bundle variables applied through normal SDLC / CI-CD, for example a service principal on promoted targets. The publish setting defaults to `false`.
4. **D6 - ignore the companion Genie Agent.** The SDK doesn't rely on or configure it. KPI agreement (B28) compares dashboard tiles with the SDK's own Genie Agent benchmarks.
5. **D7 - `local_mv_mode: off | suggest | apply_extend`** (default `suggest`).
   - **Not gated:** local metric views are GA (2026-08-20), so the mode isn't gated by the preview probe, but it is opt-in.
   - **`apply_extend` guardrails:**
     - It may only create local metric views that **extend an SDK-generated UC metric view** with dashboard-only fields or measures.
     - **No new sources, joins, or filters.**
     - Local measure names carry a **`dash_` prefix** and must not collide with any UC measure name or synonym in the domain.
     - Every one is logged to the promotion backlog `docs/recommendations/local_mv_backlog.md` (B27).
     - It isn't available on parameterized UC metric views.
     - In domains marked `regulated_domain: true` (key name proposed), the mode resolves to **`off`** unless explicitly set.
   - **Rationale:** Genie Agents can't use local metric views. Genie One may learn from them at lower authority, which risks a second, competing KPI definition.
6. **D9 - native BI import as a Wave 4 seed (B31).** The native Power BI / Tableau import (Genie Code "Import BI files") is a **seed**, not a source of truth.
   - **Ingest:** the SDK reads its output (generated metric views, `.lvdash.json`, relationships) from a configured location (proposed `bi_import_dirs`) into `docs/context/bi_import/seed.yml`.
   - **Validate:** every candidate goes through SDK validation (single grain, metric view lint, `rely` guard, parameterized tokens). Relationships enter only via `relationships/<domain>.yml`.
   - **Dashboard:** the seed informs the companion dashboard's layout, but every dataset is regenerated over SDK metric views.
   - **Result:** avoids two competing metric views for the same KPI.
7. **Governance signals for Genie One.** Certify the SDK's UC metric views and the curated Genie Agent, and optionally the promoted dashboard. Certification and modeled knowledge outrank snippets learned from dashboards. Restrict access to draft or experimental dashboards, because learned snippets are permission-gated.
8. **Tuning loop (B28).** A Wave 8 check that dashboard tiles and the SDK Genie Agent's benchmark answers agree. Both read the same UC metric views, which is the documented consistency mechanism.

## Open questions to test

- Does a `.lvdash.json` with SQL datasets over metric views deploy cleanly through DAB with `${var.target_catalog}` substitution in dataset SQL? Or does the serialized dashboard need pre-rendering per target?
- Do dashboard relationships survive `.lvdash.json` export and import and DAB deploy (are they in the serialized file)?
- Can relationship import from UC metric view relationships be automated, or is it only available through Genie Code in the UI?
- Is local metric view "Export to Metric View" output YAML-compatible with SDK conventions (`version: 1.1`, `fields` vs. `dimensions`, metadata)?
- Native Power BI/Tableau import: what quality do the generated metric views have, and where do they land (catalog and schema selection)? Can the import be run or read without the UI (B31)?
- How do local metric views (including ones that extend a UC metric view) serialize in `.lvdash.json`? Do they round-trip through bundle deploy unchanged?
- Does Genie One learn snippets from local metric view measures (or dashboard relationships and cross-dataset measures)? If so, how are they attributed and scored?
- In a conflict, does a **certified dashboard** outrank a UC metric view (modeled knowledge), or does modeled knowledge always win?

## Sources

- Dashboards: https://learn.microsoft.com/en-us/azure/databricks/dashboards/index/
- Dashboard concepts: https://learn.microsoft.com/en-us/azure/databricks/dashboards/concepts/
- AI/BI concepts: https://learn.microsoft.com/en-us/azure/databricks/ai-bi/concepts/
- Data modeling in AI/BI dashboards (choose the right approach): https://learn.microsoft.com/en-us/azure/databricks/dashboards/manage/data-modeling/index/
- Create and manage dashboard datasets (use metric views, parameters): https://learn.microsoft.com/en-us/azure/databricks/dashboards/manage/data-modeling/datasets/
- Local metric views: https://learn.microsoft.com/en-us/azure/databricks/dashboards/manage/data-modeling/local-metric-views/
- Dashboard relationships: https://learn.microsoft.com/en-us/azure/databricks/dashboards/manage/data-modeling/dashboard-relationships/index/
- Create dashboard relationships (requirements, limitations): https://learn.microsoft.com/en-us/azure/databricks/dashboards/manage/data-modeling/dashboard-relationships/create-relationships/
- Import BI files using Genie Code: https://learn.microsoft.com/en-us/azure/databricks/dashboards/manage/import-bi/
- Use metric views with external BI tools (`/importBI`): https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/bi-tools/
- Dashboard developer workflows: https://learn.microsoft.com/en-us/azure/databricks/dashboards/automate/index/
- Declarative Automation Bundles resources (dashboards): https://learn.microsoft.com/en-us/azure/databricks/dev-tools/bundles/resources/
- Use dashboard APIs: https://learn.microsoft.com/en-us/azure/databricks/dashboards/tutorials/dashboard-crud-api/
- Dataset materialization in AI/BI dashboards: https://docs.databricks.com/gcp/en/dashboards/materialization
- AI/BI and Genie One release notes 2026 (local metric views GA 2026-08-20): https://docs.databricks.com/aws/en/ai-bi/release-notes/2026
- Genie Agents with dashboards (companion agent, limits, Dashboard Insights): https://learn.microsoft.com/en-us/azure/databricks/dashboards/genie-spaces/
- Genie Ontology (learned knowledge, authority, conflicts): https://learn.microsoft.com/en-us/azure/databricks/genie/genie-ontology/index/
- Chat in Genie One: https://learn.microsoft.com/en-us/azure/databricks/genie-one/chat/
- Genie One overview: https://learn.microsoft.com/en-us/azure/databricks/genie-one/index/
- Enable Genie One for users (account-level discovery): https://learn.microsoft.com/en-us/azure/databricks/genie-one/enable-genie-one/
- Flag data as certified or deprecated (supported objects incl. dashboards): https://learn.microsoft.com/en-us/azure/databricks/data-governance/unity-catalog/certify-deprecate-data/
- Create and manage a Genie Agent (sources, subagent restrictions): https://learn.microsoft.com/en-us/azure/databricks/genie-agents/set-up/
- Organize assets with domains, subdomains, and Pages (cross-surface KPI troubleshooting): https://learn.microsoft.com/en-us/azure/databricks/getting-started/starter-journey/genie-ontology/domains-subdomains-pages/
- Use Genie Code for dashboard authoring (relationship import/export): https://learn.microsoft.com/en-us/azure/databricks/dashboards/manage/dashboard-agent/
- Related SDK docs: `metric-view-joins-and-relationships.md`, `genie-sub-agents.md`, `../plans/build-2/REQUESTS.md` (D1-D9, B20-B28, B31)
