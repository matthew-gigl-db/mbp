# Build-1 Observations

Consolidated skill gaps, template fixes and platform limits that the build-1 sessions (18-44) reported in their session summaries ([docs/sessions/](sessions/INDEX.md)). Use this list, merged with the proposed [build-2 requests](plans/build-2/REQUESTS.md) (B1-B11, F1-F3), as input when planning build 2. The build-0 list is [build-0-observations.md](build-0-observations.md). Run, job, page and space ids are in the session summaries, not here.

Types (same as build 0):

* **skill gap**: a `skills/ontology-*` skill is missing a rule, pattern or check.
* **template fix**: a change to SDK code (`src/genie_ontology_modeled_knowledge_sdk/`), a bundle template, the run kit, the guided notebook or the TPC-H example.
* **platform limit**: a Databricks platform or tooling behavior the SDK has to work around.

Status: **fixed** (closed during build 1, keep the test), **documented** (worked around in docs, code change still open), **open** (proposed for build 2).

How this list was compiled: the Problems, Requests, Notes, Blocking, Platform-check and Root-cause sections of every build-1 summary (sessions 18-44, including 23b), the Decisions and Changes sections where those named a limit or fix, the whole session 41, 42 and 44 summaries, plus a keyword search of the other sections for limits and workarounds. Build-0 observations that build-1 closed are listed only where a build-1 summary reported a new finding about them.

## Observations (sessions 18-44)

| # | Source session | Observation | Type | Status | Proposed build-2 change |
|---|---|---|---|---|---|
| 1 | 18 | `notebooks/`, `templates/`, `examples/`, `skills/` are in ruff `extend-exclude`, so lint does not cover them | template fix | open | Add `builtins` for `spark` / `dbutils` / `display`, then drop the folders from `extend-exclude` |
| 2 | 19 | `plan_agents` split at `max_per_agent` (50) while a Genie space allows 30 data sources, so 31-50 views gave one invalid agent | platform limit | fixed | Keep `effective_max_per_agent = min(max_metric_views_per_agent, 30)` and its test |
| 3 | 19 | The guided notebook does not show `config_warnings` next to the `validate_config` error count | template fix | open | Print `config_warnings(raw)`; part of [B4](plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads) |
| 4 | 19, 43 | `max_metric_views_per_agent` default 50 (notebook widget, TPC-H `sdk_config.json`) now triggers a config warning | template fix | open | Default 30 ([B4](plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads) item 2) |
| 5 | 20 | `upsert_pages` without `domain_id` listed every page in the account and could update another team's page with the same title | template fix | fixed | Keep domain-scoped upserts and `only_ids` |
| 6 | 20 | The 160-character page description could cut a markdown link in half | template fix | fixed | Keep the link-safe truncation test |
| 7 | 21 | In `bundle summary`, a resource `id` can come from an earlier deploy's state and disagree with `catalog_name` / `name` | platform limit | fixed | `resolve_target` reads `catalog_name` / `name`, never `id`; keep the test |
| 8 | 21 | A freshly scaffolded agents bundle does not validate until curation replaces the template's `ontology_agent` entry in `resources/genie_agents.yml` | template fix | documented | Scaffold an empty or valid placeholder so a new project validates before wave 4 ([usage](usage.md)) |
| 9 | 21 | The template's gitignored scratch overrides had no `consumer_group`, so plain `bundle validate` needed `--var` | template fix | fixed | Superseded by the complex grant variables in 0.1.1 ([CHANGELOG](../CHANGELOG.md)) |
| 10 | 23 | The CLI checks during `bundle validate` that a `/Volumes/...` `artifact_path` exists, so validating with placeholder catalog values fails | platform limit | documented | Gate and CI validate the SDK bundle on `dev` with real overrides; document it in `docs/distribution/README.md` |
| 11 | 23 | `python -m venv` on serverless compute has no `ensurepip`, so the installed-wheel test used `pip install --target` | platform limit | documented | Keep the `--target` path in CI and gate docs |
| 12 | 23 | `test_cli_module_entry_point` replaced `PYTHONPATH`, so the suite failed when run against the installed wheel | template fix | fixed | Keep the prepend form |
| 13 | 23b | Redeploying the same SDK version overwrites the wheel in place, and an SDK bundle deploy removes older wheels from the volume | platform limit | open | Bump the version on every change and keep older wheels ([B1](plans/build-2/REQUESTS.md#b1-release-wave), [B2](plans/build-2/REQUESTS.md#b2-keep-older-wheel-versions)) |
| 14 | 24 | `DESCRIBE HISTORY` cannot be a subquery | platform limit | documented | `ontology-deep-eda` pattern H filters it in PySpark; keep |
| 15 | 24 | A term's EDA values live in a section, not a `pages.Term` field | template fix | open | Optional `values_from_eda` field on `Term` (owner choice) |
| 16 | 25 | `EXPLAIN` of metric view DDL is not a dry run: it returned a plan for five definitions that registration rejected | platform limit | documented | `ontology-mv-synthesis` references list the errors only registration catches ([platform-pattern-checks](research/platform-pattern-checks.md) C7, C8); add a scratch-schema registration dry run |
| 17 | 25 | Naive `MEASURE(a) / MEASURE(total)` registers but returns 1.0 at every grain | platform limit | documented | Skill uses a window measure (C1) and lists C3 as an anti-pattern |
| 18 | 25 | A fixed-LOD share ignores query filters | platform limit | documented | Skill caveat (C2); prefer the window measure |
| 19 | 25 | A leaf-only nested join path fails at registration with `UNRESOLVED_COLUMN` | platform limit | documented | Skill requires the full three-level path (C6, C7) |
| 20 | 25 | Materialization thresholds matched almost every star-schema view, and there was no rule for a KPI with two candidate formulas | skill gap | fixed | Keep the ranking / cap and the two-formula rule in `ontology-mv-synthesis` |
| 21 | 25 | `examples/tpch/ontology-genie-agents/agents/ontology_agent.geniespace.json` (template placeholder) is still in the TPC-H example | template fix | open | Delete it in older projects; see row 8 |
| 22 | 27 | A Unity Catalog skill published during a job task is not visible to that task: the skill list is fixed at task start | platform limit | documented | Publish before the build starts; sessions use the workspace-folder fallback ([skills README](skills/README.md)) |
| 23 | 28 | Projects scaffolded before the `branch` change have no `branch` in their manifest | template fix | documented | Re-scaffold with `force=True` or add it by hand |
| 24 | 29 | The SDK bundle `sync.exclude` lists `init_ontology_project.ipynb` but not `setup_sdk.ipynb` | template fix | open | Add it to `sync.exclude` in `databricks.yml` |
| 25 | 30 | Unity Catalog grants need an account-level group; a workspace-local group failed the deploy with `PRINCIPAL_DOES_NOT_EXIST` | platform limit | fixed | Complex grant variables and the account-level group check in setup (0.1.1) |
| 26 | 30 | The Databricks CLI cannot run from serverless notebook shells ("only supported for interactive use from the web terminal"), so `gos-resolve-target` cannot call `bundle summary` there | platform limit | documented | Accept a `bundle summary` JSON as input (`targets.target_from_summary`), as session 30 did; see [B9](plans/build-2/REQUESTS.md#b9-genie-build-waves-deploy_instancepy-docstring) for the same limit in genie-build-waves |
| 27 | 31 | The Pages API stores `synonyms` sorted, so an in-order compare reported changes on every rerun | platform limit | fixed | Order-insensitive compare (0.1.1); keep the idempotency test |
| 28 | 35, 36 | Genie evaluation-run result details had no result rows, so `unit_mismatch` was 0 everywhere and triage compared SQL text only | platform limit | open | Fetch result rows (or run expected and generated SQL) so unit mismatches are scored |
| 29 | 38 | The evaluation poll needed more than 40 minutes for the full benchmark | template fix | open | Raise the default `timeout_s` of `run_eval`, or size it from the question count |
| 30 | 42 | Report theme 1: the fulfillment metric view has no order date or year | skill gap | open | Report-driven dimension coverage check in `ontology-mv-synthesis` / `ontology-tuning` |
| 31 | 42 | Report theme 2: the profit metric view has no supplier region | skill gap | open | Same check as row 30 |
| 32 | 42 | Report theme 3: the revenue metric view has no customer-level dimension | skill gap | open | Same check as row 30 |
| 33 | 42 | Report theme 4: a nation filter was carried into a region-scoped follow-up in one conversation | platform limit | open | Multi-turn benchmark questions in the tuning protocol; agent instruction only if MV fixes do not help |
| 34 | 42 | Report theme 5: the return-rate basis drifted from quantity to line count in a follow-up | skill gap | open | Name the basis in measure names and comments (`ontology-mv-synthesis`) |
| 35 | 42 | Report theme 6: a quarter was shown as a timestamp | skill gap | open | Synthesis emits quarter labels (for example `yyyy-Qn`) for quarter dimensions |
| 36 | 43 | The guided notebook does not pass its `branch`, `pages_domain_id` or `skills` widgets to the scaffold; usage named a `consumer_group` widget that is `readers` / `curators` | template fix | open | [B4](plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads) (the widget name was fixed in docs by session 44) |
| 37 | 44 | O-1: 28 of 29 child sessions used the workspace-folder skill fallback; none loaded a UC skill by id | platform limit | open | [B11](plans/build-2/REQUESTS.md#b11-uc-skills-load-by-id-in-unattended-child-sessions) |
| 38 | 44 | Customer path: no release wave rebuilds and republishes the wheel and skills | template fix | open | [B1](plans/build-2/REQUESTS.md#b1-release-wave) |
| 39 | 44 | Customer path: `check_prereqs` reports `git_folder: action` when the workspace returns `DIRECTORY` for a Git folder | platform limit | documented | [B3](plans/build-2/REQUESTS.md#b3-git-folder-prerequisite-for-directory-objects) |
| 40 | 44 | Customer path: `write_vars_file` omits the monitor and skills-schema options | template fix | open | [B5](plans/build-2/REQUESTS.md#b5-write_vars_file-takes-the-monitor-and-skills-schema-options) |
| 41 | 44 | Customer path: Discover page titles are unique per domain; two child terms collided with TPC-H pages in the shared domain | platform limit | documented | [B6](plans/build-2/REQUESTS.md#b6-pages-preflight-reports-title-collisions) |
| 42 | 44 | Customer path (row 14): no pre-deploy guard against another project's bundle state | template fix | documented | [B7](plans/build-2/REQUESTS.md#b7-pre-deploy-guard-against-another-projects-bundle-state) |
| 43 | 44 | Customer path: `deploy_instance.py` runs only from the web terminal (genie-build-waves) | platform limit | documented | [B9](plans/build-2/REQUESTS.md#b9-genie-build-waves-deploy_instancepy-docstring) |
| 44 | 44 | Customer path: a session could not delete files inside its own `owned_paths` (genie-build-waves) | template fix | documented | [B10](plans/build-2/REQUESTS.md#b10-genie-build-waves-deletes-inside-owned_paths) |

## Results that frame build 2

* **Tuning (TPC-H, sessions 35-41):** tuning split 83.8% -> 94.8%, holdout 83.3% -> 97.6%, asymptote reached after 5 fix iterations, no agent instruction or example SQL added (MV-first). Source: [tuning summary](../examples/tpch/docs/tuning/tuning_summary.md).
* **Report simulation (session 42):** 83.75% over 40 turns (4 personas), above the 80% target, so no report-simulation backlog item is required. 0 of 4 assembled reports could be sent as-is; rows 30-35 carry the six failure themes. Source: [results](../examples/tpch/docs/evaluation/report_simulation_results.md).
* **Customer path (session 44, `samples.bakehouse`):** child build verdict passed; tuning 80.1% -> 92.5%, holdout 80.5% -> 87.8%, report simulation 90.0%. Source: [run report](customer-path/run_report.md).

## Owner and process items (not counted above)

* TPC-H benchmark defects (f029, f030, f031, x032, x042, x045, x062, x070, x078, x101) capped the tuning split while the benchmark was frozen (sessions 35-41). After tuning, the owner corrected 11 questions (the ten plus one holdout question) and rescored the final eval offline: tuning 189/191 = 99.0%, holdout 41/42 = 97.6%; x032 and x062 were reworded and need a new evaluation ([benchmark review](../examples/tpch/docs/tuning/benchmark_review.md)).
* Drop the `scratch_*` metric views that session 25 created for the platform pattern checks.
* CI: move `ci/github/workflows/*` to `.github/workflows/` and `ci/skills.yaml` to the repository root, pin the action SHA, set the repository variables, and apply consumer grants (`READ VOLUME` per skill) for non-owner users (sessions 18, 27).
* Decide whether `dev` also grants `sdk_consumer_group` (session 18) and the orphan event-log schema ([B8](plans/build-2/REQUESTS.md#b8-orphan-event-log-schema-owner)).
* `docs/plans/INDEX.md` still shows the build-0 `upsert_pages` signature (session 20; plan files are read-only to sessions).
* `docs/customer-path/run_plan.md` (owner-written intervention log) contains workspace-specific values (session 44 O-3); the owner redacts them (session 44 asked for this before wave 1-17).
* Session runner gotcha: the plans that asked sessions to commit owner edits conflict with the runner's read-only Git rule; the integrator commits (session 30).
