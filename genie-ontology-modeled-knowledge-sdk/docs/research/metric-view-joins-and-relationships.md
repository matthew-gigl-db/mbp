# Metric View Joins, Query-Time Joins, and Relationships Between Metric Views

Matthew Giglia | Field Engineering
Version: 0.1 | Date: 2026-12-14 | Status: Draft (research, not yet verified on platform)

## Summary

There are three separate join mechanisms for metric views, and the SDK should use each one on purpose:

1. **YAML joins** (GA): declared in the metric view definition (star, snowflake, one-to-many). They run every time the metric view is queried.
2. **Query-time joins** (Beta, DBR 19+): join a metric view to another metric view, table, or view in SQL. Each measure keeps its source grain, so `MEASURE()` doesn't fan out.
3. **Relationships between metric views** (Beta, DBR 19+, released 2026-10-30): metadata-only, named, directional declarations (`ALTER VIEW ... ADD CONSTRAINT ... RELATIONSHIP TO ...`). AI assistants and BI tools read them so they join metric views consistently.

| Capability | Status | Minimum compute |
|---|---|---|
| Metric views | GA | DBR 16.4 |
| Snowflake (nested) joins, agent metadata, materialization | GA | DBR 17.3 |
| One-to-many joins (`cardinality: one_to_many`), `rely.at_most_one_match` | GA | DBR 18.1 (YAML 1.1) |
| Parameters, wildcard fields/measures | GA | DBR 18.2 |
| Query-time joins | **Beta** | DBR 19 |
| Relationships between metric views | **Beta** (2026-10-30) | DBR 19 |
| Change owner of materialized metric view with SQL | GA | DBR 19.13 |

SQL warehouses get new Databricks SQL versions automatically. The `ALTER VIEW` reference lists Databricks SQL 2026.47+ for related clauses.

## 1. YAML joins: key capabilities

- **Star schema:** the source is the fact table, joined to dimension tables with `LEFT OUTER JOIN` through `on` (a Boolean expression; `source.` prefixes the source table, and an unprefixed column defaults to the joined table) or `using` (a list of shared column names). Joins are **many-to-one by default**. If a join actually matches many rows, the **first matching row** is selected.
- **Snowflake schema:** nest `joins` inside a parent join, and reference columns by the full path (`customer.nation.n_name`). The SDK's own platform check C7 confirmed that referencing only the leaf join name fails.
- **One-to-many (`cardinality: one_to_many`):** aggregate facts from related tables. Sibling one-to-many joins are aggregated separately and then blended, so they never cross-multiply.
- **Multi-fact:** use a **bridge** source (for example `SELECT * FROM part CROSS JOIN supplier`) with one-to-many joins to each fact.
- **`rely.at_most_one_match: true`:** declares that a join is many-to-one, which lets the engine optimize filters on joined fields. It is **not validated at runtime**; if the join fans out, measures return incorrect results.

### Limitations

- Joined tables can't contain ARRAY or MAP columns. Flatten them in the source first.
- A field can't reference a one-to-many join.
- A single aggregate can't span two sources. Arithmetic between two aggregates is allowed.
- A join subtree can't mix cardinalities. Only top-level siblings can.

## 2. Query-time joins (Beta)

- **Syntax:** `FROM sales_mv s JOIN tickets_mv t ON s.region = t.region ... MEASURE(s.total_sales), MEASURE(t.ticket_count)`. Join on **fields**, and evaluate measures with `MEASURE()`. Joins to plain tables and views work too.
- **Correct results without a declared key:** `MEASURE()` removes only the duplication the join introduces, so measure results are correct across fan-out. A plain `SUM()` over the joined rows is still inflated (the docs example shows 900 vs. the correct 300).
- **Requirements:** DBR 19+ (or a SQL warehouse) with support for query-time joins, plus `SELECT` on each object and `USE CATALOG` / `USE SCHEMA` on the parents.

### Limitations

- **A metric view with one-to-many YAML joins can't be an input**, including through a composed metric-view source chain and inside subqueries. Pre-aggregate it first.
- Not supported for OpenSharing metric views or views composed from them.
- No ASOF join can be in the same join tree.
- Measure expressions can't reference derived fields by name, including in `FILTER (WHERE ...)`. Inline the expression instead.
- Join conditions must be deterministic and use **fields only**. No measures, including through `USING` or `NATURAL JOIN`.
- **BI compatibility mode doesn't rewrite measure aggregates across joins.** External BI tools must pass `MEASURE()` through, or use YAML joins or pre-aggregated results instead.

## 3. Relationships between metric views (Beta)

```sql
ALTER VIEW source_mv ADD [CONSTRAINT name]
  { MANY | ONE } TO { MANY | ONE } RELATIONSHIP TO target_mv [[AS] alias]
  { ON condition | USING (col [, ...]) };
ALTER VIEW source_mv DROP CONSTRAINT IF EXISTS name;
```

- **Cardinality:** `MANY TO ONE`, `ONE TO MANY`, `ONE TO ONE`, or `MANY TO MANY` (keywords separated by spaces). **Cardinality isn't checked against the data.**
- **Names:** must be unique among all constraints in the schema. The default name is `<source>_to_<target>`, so name relationships explicitly whenever a source has more than one relationship to the same target (role-playing dimensions such as departure and arrival city). Self-relationships need an alias.
- **Target:** any catalog or schema in the same metastore.
- **`ON` condition:** deterministic, column references qualified, no measures, aggregates, windows, or generators, up to 1,024 characters. `USING` takes 1 to 20 columns.
- **Validation:** the condition is checked like a join `ON` clause when you add the relationship; unresolved columns fail.
- **Lifecycle:** the relationship is stored with the source metric view and shown in `DESCRIBE TABLE EXTENDED` and `INFORMATION_SCHEMA.TABLE_CONSTRAINTS`. Dropping the source deletes its relationships. Dropping the target hides relationships that point to it.
- **Performance:** none. A relationship is informational, like a foreign key without `RELY`. The optimizer doesn't use it, and it doesn't create or combine materializations. If two metric views are always analyzed together through the same join, put that join in one metric view's YAML instead; an unaggregated materialization then computes the join at refresh time.
- **Dashboards:** relationships interoperate with dashboard relationships through Genie Code, in both directions (see `aibi-dashboards.md`).

## Implications for the SDK

1. **Wave 4 modeling rule:** keep each metric view at a single grain with many-to-one star or snowflake YAML joins. Use `one_to_many` only when one view must blend independent facts, and **mark those views as not eligible for query-time joins**.
2. **Candidate new wave: "Wave 5.2 - Metric view relationships".** After forEach registration (Wave 5), apply named `ALTER VIEW ... ADD CONSTRAINT ... RELATIONSHIP` statements generated from Wave 3 EDA key analysis (which also informs the cardinality). Store them as `relationships/*.yml` or `.sql` next to the metric view YAMLs, so they live in Git and are deployed by DAB 1.
   - **Idempotency:** run `DROP CONSTRAINT IF EXISTS` then `ADD` for each relationship, because full regeneration uses `CREATE OR REPLACE VIEW`.
3. **Rely guard:** only emit `rely.at_most_one_match: true` when Wave 3 has proven the join key is unique. Add a smoke test (count before and after the join) to the registration job.
4. **Cross-domain analysis instead of mega-views:** with relationships plus query-time joins, the 50-metric-view agent-splitting threshold and per-subdomain Genie Agents become less costly. Cross-domain questions can join metric views instead of duplicating measures.
5. **Compute gating:** relationships and query-time joins need DBR 19+ or a SQL warehouse, and both are Beta. Put them behind an SDK config flag (for example `enable_mv_relationships`), and make `setup_project` check `SELECT current_version()`.
6. **Benchmarks:** add Wave 8 benchmark questions that require a join across metric views, to measure whether Genie Agents use the declared relationships.

## Open questions to test

- **Does `CREATE OR REPLACE VIEW` on the source metric view keep or drop its relationships?** This is critical for full regeneration. The docs only say that DROP deletes them.
- Do Genie Agents and Genie One read relationships from UC when they generate SQL? The docs mention "AI assistants and BI tools" only in general terms.
- Does a relationship to a target in another catalog survive environment promotion when the catalog is the environment discriminator (dev vs. prod)?
- Query-time join performance over materialized metric views: is the materialization used on each side of the join?
- Does `DESCRIBE TABLE EXTENDED ... AS JSON` expose relationships in a stable, parseable format the SDK can diff?

## Sources

- Joins in metric views: https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/joins/
- Model metric views (star schemas, rely): https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/basic-modeling/
- Metric view YAML syntax reference: https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/yaml-reference/
- Join metric views in SQL (query-time joins): https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/user-joins/
- Query metric views: https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/query/
- Relationships between metric views: https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/relationships/
- ALTER VIEW (relationship clauses): https://learn.microsoft.com/en-us/azure/databricks/sql/language-manual/sql-ref-syntax-ddl-alter-view/
- Metric view feature availability: https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/feature-availability/
- Advanced techniques for metric views: https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/advanced-techniques/
- Tutorial: build a metric view with joins: https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/tpch-example/
- Release notes, October 2026 (relationships Beta): https://docs.databricks.com/aws/en/release-notes/product/2026/october
- Related SDK doc: `platform-pattern-checks.md` (C6/C7 nested join checks)
