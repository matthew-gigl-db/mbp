# 2026-11-29 · Wave 1-16 · Session 44: Customer Path Run Report & Interventions

Build run `676339419812400`, branch `mg-genie-ontology-build-1-plan`, mode `edit`. Skill: UC skill `genie_build_session_runner` loaded by id from the build-waves skills schema.

## Context read

* Manifest (wave `1-16`, session 44), plan `build-1/44_customer_path_report.md`, `docs/customer-path/run_plan.md` (intervention log rows 1-15, session 43 known gaps 1-4), `.local/build-1.json` (P1-6 done-when: `customer_path_root` and the passing child run are set).
* Child project (read-only, nothing written): `.build-status/*/build_verdict.json` for all 4 child runs, wave 13/14 gate results, status files 17 and 18, `docs/tuning/tuning_summary.md`, `docs/evaluation/report_simulation_results.md`, `sdk_config.json`, all 29 session summaries (grep for skill loading).

## Findings

* **Verdict:** the last child run has `passed: true` (12 gates passed, waves 0-2 disabled after passing in earlier runs on the same scaffold lineage). Wave 1 (row 13) and wave 13 (row 15) passed after owner actions with `owner_note`s.
* **Tuning:** 80.1% -> 92.5% tuning, 80.5% -> 87.8% holdout; asymptote `exhausted`, owner-accepted. **Report simulation:** 36/40 = 90.0%.
* **No hand edits:** fresh `/tmp` scaffold of the child's `sdk_config.json` at SDK `09f506d`: all 16 files under `docs/plans/` (including `waves.json`) byte-identical. Differences outside plans: `sdk_config.json` key order (hand-added `pages_domain_id`/`skills`), `PROJECT_MEMORY.md` missing the "SDK skills" section (consequence of row 9), `genie_agents.yml` (written by the curation wave).
* **New observation O-1:** 28 of 29 child session summaries used the workspace-folder skill fallback; none loaded a UC skill by id. Recorded as build-2 request B11.
* **O-2:** `.local/build-1.json` note slightly misattributes wave 0 (it passed in the two earlier runs, not run C); the conclusion holds.
* **O-3:** `run_plan.md` (owner-written log) contains workspace-specific values (dev schema names, a principal name, truncated ids). Not edited here (owner evidence); flagged for the owner before wave `1-17`, whose gate greps for resolved dev schema names.

## Changes

* `docs/customer-path/run_report.md` (new): verdict, attempts table, tuning curve and asymptote, report-simulation score, the no-hand-edits diff, the intervention log with a closing link per row (15 rows + 4 known gaps), observations.
* `docs/plans/build-2/REQUESTS.md` (new): B1-B11 (B9, B10 target genie-build-waves; B8 is an owner decision) and F1-F3 (fixed during build 1, keep regression tests). Format matches build-1 requests.
* `docs/usage.md`: SDK release steps (row 1), re-pin on SDK release (row 2), widget checks / `max_metric_views_per_agent` 30 / branch name / run from a copy (rows 3, 6, gaps 1, 3), Git-folder `DIRECTORY` workaround (row 4), add `pages_domain_id` and `skills` by hand (row 9), agents bundle validates only after wave 4 (row 5), `deploy_instance.py` web terminal only (row 7), extra vars (row 8), unique project names and `bundle plan` before first deploy (row 14), skills schema shared and fallback (row 10, O-1), page-title collisions (row 12), owner actions for refused deletes and exhausted tuning (rows 13, 15); widget names fixed to `readers` / `curators` (gap 4).
* `templates/run/README.md`: steps 2, 3 and 5 document the same prerequisites for the run kit (rows 7, 9, 10, 12, 13, 14, 15). Effect on scaffolds: a fresh `docs/plans/README.md` now differs from the child's by these lines only.

## Checks

| Check | Result | Detail |
|---|---|---|
| branch | pass | Git folder on `mg-genie-ontology-build-1-plan` |
| customer_path_verdict | pass | child `build_verdict.json` `passed: true`, `failed: []`; stated in run_report.md |
| no_hand_edits | pass | 16/16 `docs/plans` files byte-identical to a fresh scaffold; re-run after the README edit: only `docs/plans/README.md` differs (3 lines -> 5) |
| interventions_closed | pass | parsed the run report table: 19/19 entries (rows 1-15, gaps 1-4) have a doc or request link |
| links | pass | every relative link and anchor in the 4 changed files resolves |
| no workspace values | pass | grep of the 4 changed files for user paths, dev schemas, catalog, domain/space/warehouse ids: 0 hits |
| pytest | pass | /tmp copy of build_root: 505 passed, 0 skipped (includes test_run_kit) |

## Requests for other sessions

* Owner: consider redacting workspace-specific values in `docs/customer-path/run_plan.md` before wave `1-17` (O-3).
* Session 45 (build-1 observations): include O-1 (UC skill fallback) and requests B1-B11 in `docs/build-1-observations.md`.
