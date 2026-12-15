# AI/BI Dashboards and Metric Views

Matthew Giglia | Field Engineering
Version: 0.1 | Date: 2026-12-14 | Status: Draft (research, not yet verified on platform)

## Summary

AI/BI dashboards consume Unity Catalog metric views in three ways (direct dataset, SQL dataset with `MEASURE()`, or a dashboard-scoped **local metric view**). They add a dashboard-scoped modeling layer, **dashboard relationships** (GA), that can use metric views as nodes. Dashboards deploy natively with DABs (`dashboards` resource, `.lvdash.json`), and Genie Code can import Tableau and Power BI files into new metric views plus a dashboard. This makes a generated "companion dashboard" a realistic SDK feature.

| Feature | Status | Date |
|---|---|---|
| Local metric views | Public Preview (introduced) | 2026-04-09 |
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
- **Local metric views:** fields, measures, joins, filters, and parameters defined in the dashboard UI, at a fixed grain. Build one from tables, or **extend a UC metric view** (read-only access to it is enough). **Export to Metric View** promotes it to Unity Catalog.
- **Databricks guidance:** use local metric views rather than custom calculations for reusable logic. Keep custom calculations for one-off metrics on a single SQL dataset.

### Dashboard relationships

- **What they are:** a traversable join graph across datasets with reusable **cross-dataset measures**, at dynamic grain (multi-fact, multi-grain). The engine resolves the joins each visualization needs at query time, and filters on dimensions propagate to related facts.
- **Metric views as nodes:** the metric view handles single-grain logic, and relationships handle the multi-fact layer on top.
- **Exporting to UC:** Genie Code can export a dashboard relationship as a **UC relationship between metric views (Beta)** when both datasets are UC metric views. Since 2026-11-05 it can also import UC metric view relationships into dashboard relationships.
- **Requirements:** CAN EDIT on the dashboard, CAN USE on a SQL warehouse, and at least two datasets.

### Other relevant capabilities

- **DevOps:** DAB `resources.dashboards.<key>` with `display_name`, `file_path: *.lvdash.json`, and `warehouse_id` (CLI 0.232.0+). The Lakeview REST API, Terraform, Git folders, and `.lvdash.json` import/export are also supported.
- **Genie:** published dashboards include a companion Genie Agent for conversational exploration.
- **BI migration:** "Import from Tableau / Import from Power BI" (Genie Code) builds an AI/BI dashboard connected to **metric views that mirror the source business logic**, and creates dashboard relationships when it detects them. Bulk import is supported. Separately, `/importBI` in Genie Code turns `.twb`, `.twbx`, `.tds`, `.tdsx`, `.pbit`, or `.tmdl` files (uploaded, or in a UC volume) into a metric view only.
- **Performance:** datasets under 100 MB and 100,000 rows are cached client-side. Scheduled refresh and dataset materialization (Beta) are available.

## Limitations and caveats

- **Dashboard relationships:**
  - They only exist inside their dashboard and can't be reused on other surfaces.
  - Each relationship is a single equality join.
  - Only Many-to-One and One-to-Many are supported. Many-to-many needs a bridge table, and cycles or ambiguous paths aren't supported.
  - **A dashboard can have at most one semantic model.**
- **Direct UC metric view datasets:** columns can't be excluded and filters can't be applied in the dataset. Use a SQL dataset for that.
- **Local metric views and relationships don't create UC objects**, so Genie Agents and other tools can't see them until they are exported.
- **Release timing:** releases are staged, so a feature can reach a given workspace a week or more after the release-note date.

## Implications for the SDK

1. **Candidate new wave: "Wave 7.5 - Companion dashboard".** Generate a `.lvdash.json` per domain whose datasets are **SQL datasets over the generated metric views** (`MEASURE()` with dashboard parameters bound to metric view parameters). Deploy it through the agent bundle (DAB 2) or a third bundle with `resources.dashboards`, using the same `var.target_catalog` and `warehouse_id` parameterization as the Genie Agent. Since both surfaces read the same metric view, the dashboard and the agent return the same KPI values.
2. **Prefer SQL datasets over direct metric view datasets** in generated dashboards, so per-widget filters and column subsets are possible.
3. **Keep relationships in UC, not in the dashboard.** Declare relationships between metric views in UC (see `metric-view-joins-and-relationships.md`), then let Genie Code import them into the dashboard. Don't author dashboard-only relationships that Genie Agents can't see.
4. **`dashboard_inputs` (Power BI / Tableau):** compare the native "Import from Power BI / Tableau" (metric views plus dashboard) and `/importBI` (metric view only) against Wave 2/4 extraction. Possible approaches:
   - (a) use native import as a Wave 2 seed, then normalize the generated metric views into SDK YAML conventions;
   - (b) keep the SDK's own extraction and use native import only for the dashboard.
   Avoid two competing metric views for the same KPI.
5. **Tuning loop:** a dashboard's companion Genie Agent is a second consumer of the same metric views. A candidate Wave 8 check is that dashboard tiles and Genie benchmark answers agree.

## Open questions to test

- Does a `.lvdash.json` with SQL datasets over metric views deploy cleanly through DAB with `${var.target_catalog}` substitution in dataset SQL? Or does the serialized dashboard need pre-rendering per target?
- Do dashboard relationships survive `.lvdash.json` export and import and DAB deploy (are they in the serialized file)?
- Can relationship import from UC metric view relationships be automated, or is it only available through Genie Code in the UI?
- Is local metric view "Export to Metric View" output YAML-compatible with SDK conventions (`version: 1.1`, `fields` vs. `dimensions`, metadata)?
- Native Power BI/Tableau import: what quality do the generated metric views have, and where do they land (catalog and schema selection)?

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
- AI/BI and Genie One release notes 2026: https://docs.databricks.com/aws/en/ai-bi/release-notes/2026
