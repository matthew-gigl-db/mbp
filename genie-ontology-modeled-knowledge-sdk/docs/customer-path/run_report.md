# Customer Path Run Report: Second Domain (R9)

Written by session 44 (build-1 wave `1-16`) on 2026-11-29 from a read-only reading of the child project (the P1-6 child build on `samples.bakehouse`, scaffolded with the guided notebook and the published `0.1.1` wheel, `vendor=false`). Workspace-specific values (paths, schemas, space, domain and run ids) stay in the child project and in the SDK's gitignored `.local/build-1.json`; this report refers to the child build's job runs as attempts A-D.

## Verdict

**Passed.** The final child build run (attempt D) wrote `build_verdict.json` with `passed: true`: "BUILD_PASSED: 12 wave gate(s) passed (3 disabled wave(s) skipped: 0, 1, 2)", `failed: []`. The three disabled waves had passed in earlier runs on the same scaffold lineage (wave `0` in attempt B, waves `1`-`2` in attempt C) and were disabled so that attempt D started at wave `3`. Every wave of the run kit therefore passed a gate. The build stopped and was resumed only on owner actions that are now documented prerequisites or build-2 requests (see [Intervention log, closed](#intervention-log-closed)); two status files carry an `owner_note` (wave `1` session 02, row 13; wave `13` session 17, row 15).

## Waves and outcomes

| Attempt | Waves passed | Stopped at | Cause | Log rows |
|---|---|---|---|---|
| A | `0`, `1` | `2` gate fail | run kit validated the agents bundle before its agent files exist | 11 |
| B | `0`-`3` | `4` gate fail | page titles `Customer` / `Supplier` already owned by TPC-H pages in the shared domain | 12 |
| C | `1`-`4` (`0` disabled) | `5` gate fail | session refused a deploy that would delete the TPC-H Genie space (shared bundle state) | 13, 14 |
| D | `3`-`14` (`0`-`2` disabled) | - | `BUILD_PASSED`; wave `13` passed after owner acceptance of the exhausted tuning curve | 15 |

Wave gates in attempt D, all `pass` with no problems: `3` registration, `4` Pages + curation, `5` agent deployment, `6` benchmark authoring, `7` baseline, `8`-`10` mandatory tuning, `11`-`12` conditional tuning, `13` iteration 6 + asymptote, `14` report simulation.

## Tuning curve and asymptote

One agent (`bakehouse_retail_sales_agent`) over 3 metric views; 187 benchmark questions (146 tuning, 41 holdout), frozen after the baseline. Source: the child's `docs/tuning/tuning_summary.md` and `accuracy_history.json`.

| Iteration | Tuning | Delta (pp) | Holdout |
|---|---|---|---|
| 0 baseline | 80.1% (117/146) | - | 80.5% (33/41) |
| 1 | 89.7% (131/146) | +9.59 | 85.4% (35/41) |
| 2 | 91.8% (134/146) | +2.05 | 85.4% (35/41) |
| 3 | 91.1% (133/146) | -0.68 | 90.2% (37/41) |
| 4 | 92.5% (135/146) | +1.37 | 82.9% (34/41) |
| 5 | 91.1% (133/146) | -1.37 | 87.8% (36/41) |
| 6 | 92.5% (135/146) | +1.37 | 87.8% (36/41) |

* `benchmark.asymptote`: `reached=False`, `exhausted=True` after 6 plans (last deltas -1.37 / +1.37 pp, each must be < 1.0; holdout gap 2.44 pp = one question). The curve is flat at 91-92.5% from iteration 2; the swing is one or two questions.
* The owner accepted the curve with `docs/tuning/owner_acceptance.md` (row 15); the wave `13` gate passed on the fixed run kit (SDK `6313597`).
* Changes were MV-first: 28 metric-view actions (23 comments, 3 synonym sets, 1 new dimension, 1 join); net agent layer 1 text instruction and 0 example SQL, with an exhaustion record.
* 11 tuning failures remain; 10 are benchmark-defect candidates (expectation adds a column, rounding, or a zero row) for owner review.

## Report simulation

Wave `14` (session 18, independent of tuning): 4 report personas x 10 turns, one Genie conversation per report, pre-registered ground-truth SQL on the `samples.bakehouse` source tables (40/40 statements `SUCCEEDED`, written before each report ran). Scores: r1 regional operations 10/10, r2 product and category 10/10, r3 finance and payments 8/10, r4 customer and supply 8/10; **overall 36/40 = 90.0%** (target 80% met).

## No-hand-edits diff

Method: `scaffold_project(child sdk_config.json, /tmp/..., sdk_root=<SDK checkout>, project_name="bakehouse", bundle_target="dev", branch="genie-build-bakehouse", vendor=False)` with the SDK at commit `09f506d` (the run kit last re-rendered into the child at `6313597`; `09f506d` adds only intervention-log text), then a byte comparison of every file under the child's `docs/plans/` with the fresh scaffold.

| Compared | Files | Result |
|---|---|---|
| `docs/plans/waves.json` | 1 | identical |
| `docs/plans/INDEX.md`, `docs/plans/README.md` | 2 | identical |
| `docs/plans/plans/01`-`13_*.md` | 13 | identical |
| Files only in the child or only in the fresh scaffold | 0 | - |

**16 of 16 files are byte-identical** (rendered tokens included, because both renders use the same token values). No generated plan or manifest was hand-edited.

Other scaffolded files that differ, for the record (not plans or manifest):
* `sdk_config.json`: `pages_domain_id` and `skills` were added by hand (row 9), and `domain_context` qualifies two entity names (row 12); the fresh scaffold was rendered from this same file, so the remaining difference is key order only.
* `PROJECT_MEMORY.md`: the child lacks the "SDK skills" section, because `skills` was not in `sdk_config.json` when the child was scaffolded (row 9, build-2 request [B4](../plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads)).
* `ontology-genie-agents/resources/genie_agents.yml`: written by the agent curation wave (session 08), as the run kit expects.

After this session's doc edit to `templates/run/README.md`, a fresh scaffold's `docs/plans/README.md` differs from the child's by those new lines only (3 lines replaced by 5); `waves.json` and the plan files stay identical.

## Intervention log, closed

One closing link per row of the [intervention log](run_plan.md#intervention-log) and per session 43 known gap. "Doc" links a documented prerequisite in [docs/usage.md](../usage.md) or the [run kit README](../../templates/run/README.md); "Request" links [build-2 requests](../plans/build-2/REQUESTS.md).

| Row | Step | Summary | Closed by |
|---|---|---|---|
| 1 | 1, 4 | published `0.1.0` wheel was stale (missing modules, old bugs) | Doc: [usage step 0, after every SDK source change](../usage.md#0-set-up-the-sdk-once-per-workspace); Request: [B1](../plans/build-2/REQUESTS.md#b1-release-wave) |
| 2 | 1 | SDK bundle deploy removed the older wheel a project was pinned to | Doc: [usage, Getting the SDK](../usage.md#getting-the-sdk); Request: [B2](../plans/build-2/REQUESTS.md#b2-keep-older-wheel-versions) |
| 3 | 5 | guided-notebook widgets kept TPC-H values | Doc: [usage step 2.2](../usage.md#2-set-up-a-project-with-the-guided-notebook); Request: [B4](../plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads) |
| 4 | 6 | `check_prereqs` Git-folder false `action` (`DIRECTORY` object type) | Doc: [usage step 2.3](../usage.md#2-set-up-a-project-with-the-guided-notebook); Request: [B3](../plans/build-2/REQUESTS.md#b3-git-folder-prerequisite-for-directory-objects) |
| 5 | 8 | agents bundle cannot render or validate on a fresh scaffold | Doc: [usage step 3](../usage.md#3-the-overrides-files) |
| 6 | 4-7 | notebook edited the SDK `pyproject.toml`, created `uv.lock`, saved outputs | Doc: [usage step 2.2](../usage.md#2-set-up-a-project-with-the-guided-notebook); Request: [B4](../plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads) item 4 |
| 7 | 10 | `deploy_instance.py` cannot run from Genie Code | Doc: [usage step 4.1](../usage.md#4-deploy-genie-build-waves-for-the-run), [run kit README step 3](../../templates/run/README.md#running-a-build); Request: [B9](../plans/build-2/REQUESTS.md#b9-genie-build-waves-deploy_instancepy-docstring) |
| 8 | 7, 10 | vars file lacked monitor keys and `create_skills_schema` | Doc: [usage step 4.1](../usage.md#4-deploy-genie-build-waves-for-the-run) and appendix; Request: [B5](../plans/build-2/REQUESTS.md#b5-write_vars_file-takes-the-monitor-and-skills-schema-options) |
| 9 | 12 | notebook does not write `pages_domain_id` / `skills` to `sdk_config.json` | Doc: [usage step 2.6](../usage.md#2-set-up-a-project-with-the-guided-notebook), [run kit README step 2](../../templates/run/README.md#running-a-build); Request: [B4](../plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads) |
| 10 | 12 | genie-build-waves skills published into the SDK schema | Doc: [usage step 4.2](../usage.md#4-deploy-genie-build-waves-for-the-run), [run kit README step 3](../../templates/run/README.md#running-a-build) |
| 11 | 14 | run kit validated the agents bundle in waves 2-3 | Request: [F1](../plans/build-2/REQUESTS.md#fixed-during-build-1) (fixed in SDK `39020cf`, regression test) |
| 12 | 14 | page titles collide with another project's pages in a shared domain | Doc: [usage step 4.4](../usage.md#4-deploy-genie-build-waves-for-the-run), [run kit README step 2](../../templates/run/README.md#running-a-build); Request: [B6](../plans/build-2/REQUESTS.md#b6-pages-preflight-reports-title-collisions) |
| 13 | 14 | session's delete inside its own `owned_paths` refused | Doc: [usage step 4.6](../usage.md#4-deploy-genie-build-waves-for-the-run), [run kit README step 5](../../templates/run/README.md#running-a-build); Request: [B10](../plans/build-2/REQUESTS.md#b10-genie-build-waves-deletes-inside-owned_paths) |
| 14 | 14 | incident: two projects shared bundle state (template bundle names) | Request: [F2](../plans/build-2/REQUESTS.md#fixed-during-build-1) (SDK `cc19637`), [B7](../plans/build-2/REQUESTS.md#b7-pre-deploy-guard-against-another-projects-bundle-state), [B8](../plans/build-2/REQUESTS.md#b8-orphan-event-log-schema-owner); Doc: [usage step 4.1](../usage.md#4-deploy-genie-build-waves-for-the-run), [run kit README step 3](../../templates/run/README.md#running-a-build) |
| 15 | 14 | wave 13 had no owner accept path for exhausted tuning | Request: [F3](../plans/build-2/REQUESTS.md#fixed-during-build-1) (SDK `6313597`), [B1](../plans/build-2/REQUESTS.md#b1-release-wave) (republish the changed skill); Doc: [usage step 4.6](../usage.md#4-deploy-genie-build-waves-for-the-run), [run kit README step 5](../../templates/run/README.md#running-a-build) |
| gap 1 | 5 | notebook does not pass `branch` to the scaffold | Doc: [usage step 2.2](../usage.md#2-set-up-a-project-with-the-guided-notebook); Request: [B4](../plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads) |
| gap 2 | 5 | `skills` / `pages_domain_id` not written (same as row 9) | as row 9 |
| gap 3 | 5 | `max_metric_views_per_agent` default `50` warns | Doc: [usage step 2.2](../usage.md#2-set-up-a-project-with-the-guided-notebook); Request: [B4](../plans/build-2/REQUESTS.md#b4-guided-notebook-writes-every-input-the-run-kit-reads) |
| gap 4 | 5 | usage named `consumer_group` / `curator_group`; widgets are `readers` / `curators` | Doc: fixed in [usage step 2.2](../usage.md#2-set-up-a-project-with-the-guided-notebook) |

## Observations not in the log

* **O-1. UC skills by id did not load in the child sessions.** 28 of the 29 child session summaries report that the UC skill ids (session runner and SDK skills in the SDK schema) did not resolve and name the workspace-folder fallback they followed; the remaining one (wave `0`) does not say how it loaded skills, and none reports a load by id. Run plan step 11 accepts the fallback, and the build passed, but the R1 goal is not met on the customer path. Request: [B11](../plans/build-2/REQUESTS.md#b11-uc-skills-load-by-id-in-unattended-child-sessions); Doc: [usage step 4.2](../usage.md#4-deploy-genie-build-waves-for-the-run).
* **O-2. `.local/build-1.json` note.** Its `customer_path_note` says waves `0`-`2` passed in attempt C; the verdicts show wave `0` passed in attempts A and B (disabled in C) and waves `1`-`2` in C. The conclusion (every wave passed once on the current scaffold lineage) holds.
* **O-3. The run plan's intervention log holds workspace-specific values** (schema names, a service principal name, truncated object ids). The wave `1-17` gate greps committed files for resolved dev schema names; the owner may want to redact `run_plan.md` before that wave.
