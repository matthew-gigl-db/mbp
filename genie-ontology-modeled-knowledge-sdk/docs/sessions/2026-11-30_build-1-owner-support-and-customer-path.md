# 2026-11-25 to 2026-11-29 - Build 1 owner support, P1-6 customer path, build completion

One Genie Code thread with the owner, from the build-1 hand-off to Devin ([hand-off summary](2026-11-25_build-1-prereqs-and-handoff.md), review base `7d3fc3a`) to `BUILD_PASSED`. The build sessions have their own summaries (W1-x rows in [INDEX.md](INDEX.md)); this file records the owner work between them. The 2026-11-30 follow-up (release 0.1.2, versioned wheels, PR description) is in [2026-11-30_build-1-release-0.1.2-and-pr.md](2026-11-30_build-1-release-0.1.2-and-pr.md).

Build job `419885870201924` (build 1), monitored by Devin session `devin-e8de1e642e024f64af5acaf99204c5ba` (level 4, `max_repairs` 12, raised to 18 by the owner on 2026-11-26).

## 1. Build-1 runs and owner fixes (waves 1-1 to 1-15)

| Wave | Problem | Root cause | Owner fix | Run after the fix |
|---|---|---|---|---|
| 1-1 | session 21 blocked by a failing parallel pytest in session 19's tests | transient, not reproducible | none (fresh run by Devin) | `109257611554257` |
| 1-2 | session 23 incomplete; gate failed on `test_version` 0.0.1, `templates/run/plans/01_inputs_check.md` sys.path text, `sdk_bundle_validate` with placeholder vars | session too big; checks owned by other sessions; the CLI needs the artifact volume to exist | `2b9152f` (test_version 0.1.0, wording, validate with real overrides, `.gitignore` dist/build) | `915597908860318` |
| 1-2 | `test_cli_module_entry_point` replaced `PYTHONPATH`; `no_vendored_paths` flagged `templates/run/**` (owned by wave 1-4) | test bug; plan flaw | `22d5f01` (prepend PYTHONPATH; check scoped, new wave 1-4 check) | `288268071022101` |
| 1-5 | deploy 404 `PRINCIPAL_DOES_NOT_EXIST` for `admins` | `admins` is a workspace group; UC grants need account-level principals | `7a3a336`: complex grant variables (developer in dev, `account users` elsewhere, overridable per target); `setup_project` readers/curators | `1020175336236697` |
| 1-6 | session 31 idempotency re-upsert showed 12 spurious synonym updates | the Pages API stores synonyms sorted | `ea5d5eb` (order-insensitive compare + regression test) | `629243800379582` |
| 1-7 | baseline scored 0/233 | `manual_assessment` is a "was manually assessed" flag, not the verdict | `754bba0` (verdict from `assessment`) | `829522414538457` |
| 1-7 | gate: x014 in two categories, x058 category mismatch | plan / baseline inconsistency | `fef41c1` | repair from `w1-7_integrate` |

Waves 1-8 to 1-15 then passed in run `829522414538457`: tuning converged at iteration 5 (tuning 83.8% -> 94.8%, holdout 83.3% -> 97.6%), report simulation 83.75%, customer-path prep. Devin stopped the run after wave 1-15 as planned for P1-6.

Other decisions in this phase:

* Devin pushes failed with 403 through its git proxy; the owner authorized pushes with the owner's token for the build branch only (no merge, PR, force or settings; fetch first; never during an integrate step).
* Post-tuning benchmark review (`b01ce86`): the 10 defects session 37 reported were confirmed, plus one holdout question (x002); 11 questions corrected after tuning (the benchmark stays frozen during tuning). Offline rescore of the final tuning eval: tuning 189/191 = 99.0%, holdout 41/42 = 97.6%; x032 and x062 were reworded and need a new evaluation.

## 2. SDK 0.1.1 (`4e7c635`)

* Problem: the published 0.1.0 wheel lacked `setup_project` and `skills_publish` and still had the scoring and synonym bugs, so the guided notebook could not run from it.
* Root cause: no wave republishes the wheel; and `pip wheel` on the workspace file system reused a stale `build/lib`.
* Fix: version 0.1.1, artifact build `rm -rf build dist && python -m pip wheel ...`; SDK bundle redeployed, `sdk_smoke` printed 0.1.1; the TPC-H metric-views bundle was redeployed on 0.1.1 and its registration test passed (7/7 smoke and cardinality).

## 3. P1-6 customer-path child build (`samples.bakehouse`)

Run plan and intervention log: [docs/customer-path/run_plan.md](../customer-path/run_plan.md) (rows 1-15). Child Git folder `/Workspace/Users/matthew.giglia@databricks.com/mbp-bakehouse`, branch `genie-build-bakehouse`, project `customer-path/bakehouse`; build job `138308594859344`, setup `283010062282327`; monitored by Devin session `devin-1107fe8c750744d1bf82c9ede686ce3c`.

| Run | Outcome | Owner action |
|---|---|---|
| `531733719859424` | wave 2 gate failed: the run kit validated the agents bundle before agent files exist | `39020cf` run kit fix + regression test; child rescaffolded (row 11) |
| `38498872047824` | wave 4: two Pages titles already held by TPC-H pages in the shared domain | renamed to Bakehouse Customer / Supplier, rerun from wave 1 (row 12) |
| `244030216249267` | wave 1: Auto Mode refused session 02's delete of `customer.md` | owner deleted it, set `02.json` pass, repair (row 13); then the bundle-state incident below (row 14) |
| `409860738864401` | waves 3-12 pass; wave 13 failed: tuning curve exhausted after 6 plans | `6313597` owner-acceptance path, `docs/tuning/owner_acceptance.md` in the child (row 15); **BUILD_PASSED**, report simulation 90.0% |

Other interventions (rows 1-10): stale wheel (fixed by 0.1.1), guided-notebook gaps (vars-file monitor settings, `pages_domain_id` and `skills` in `sdk_config.json`), `deploy_instance.py` only from the web terminal, Git-folder prerequisite false negative (`DIRECTORY` object type).

**Incident (row 14, 2026-11-27/28).** The scaffold used the template bundle names (`ontology-metric-views`, `ontology-genie-agents`), so the child deploy reused TPC-H's bundle state: it overwrote TPC-H's registration job and renamed TPC-H's schema to the bakehouse name. Recovery: bakehouse views dropped from the mixed schema; the schema renamed back; the TPC-H bundle unbound, rebound and redeployed; registration run `619471049619531` restored all 7 TPC-H metric views; the TPC-H Genie space answered a test question. An empty-looking schema with hidden event logs was renamed `<dev_prefix>_ontology_orphan_20261127` and left for the owner (build-2 B8). Fix: `cc19637` project-specific bundle names (`{{project_name}}-ontology-*`) with a regression test; the child bundles were re-rendered and redeployed as new resources.

## 4. Build-1 completion

* `.local/build-1.json` (gitignored) got `customer_path_root` and `customer_path_run_id` `409860738864401`.
* Run `676339419812400` (waves 1-16, 1-17): wave 1-16 passed (`3d9a098`). Wave 1-17 failed: session 45 could not write `PROJECT_MEMORY.md` (runner guardrail), and the identifier grep found workspace values in `run_plan.md`, the rescore notebook and `iterations/02.md`. Owner fix `331c495` (PROJECT_MEMORY status corrected for the benchmark review; identifiers replaced by placeholders; the rescore notebook reads `resolved_target.json` and a `space_id` widget), `45.json` set pass, repair from `w1-17_integrate`: wave 1-17 passed (`e932f75`), **verdict passed** 2026-11-29 14:32Z. `a8296b8` set the PROJECT_MEMORY phase to build-1 complete.
* Devin's read-only review (`7d3fc3a`..`a8296b8`): 0 critical/high, 3 medium, 5 low; handled on 2026-11-30 (B12-B16).

## Decisions

* The benchmark stays frozen during tuning; defects are corrected after tuning and rescored offline, labelled as such.
* An exhausted tuning curve passes wave 13 only through an owner-committed `docs/tuning/owner_acceptance.md`; sessions never write it.
* Scaffolded bundles are always project-specific; one Discover domain per project, or title-qualified entity names.
* UC grants use account-level principals; consumer access comes from per-target grant variables.

## Files modified (owner commits)

`2b9152f`, `22d5f01`, `7a3a336`, `ea5d5eb`, `754bba0`, `fef41c1`, `b01ce86`, `4e7c635`, `39020cf`, `cc19637`, `6313597`, `331c495`, `a8296b8`, and the intervention-log commits `52804da`, `2442591`, `b96e4ad`, `fec98c2`, `a27e90f`, `330927f`, `09f506d`. Child repository (branch `genie-build-bakehouse`): scaffold, rename, re-render and `owner_acceptance.md` commits (`30de647`, `2b524e7`, `da8098c`, `799dc98` and others).
