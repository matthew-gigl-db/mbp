# 2026-11-30 - Build 1 wrap-up: release 0.1.2, versioned wheels, PR description

Owner session with Genie Code after the build-1 verdict passed (build run `676339419812400`, 2026-11-29). No build run was active.

## Problems

* `pyproject.toml` required `databricks-sdk>=0.45.0,<1`; the owner wants the floor at the latest release.
* Deploying the SDK bundle replaced `<sdk_volume_path>/.internal/`, so only the newest wheel existed and projects pinned to an older version broke (0.1.1 was gone after the 0.1.2 deploy; the bakehouse child was pinned to it).
* The SDK deploy re-applied the bundle's schema grants and removed `mkgs-devin`'s `USE_SCHEMA` on the SDK schema (granted by hand on 2026-11-27).
* Devin's read-only review of build 1 (`7d3fc3a`..`a8296b8`): 0 critical/high, 3 medium, 5 low findings.

## Root causes

* The CLI manages `.internal/` under `workspace.artifact_path` and keeps only the wheels the current deploy references.
* Bundle schema grants are authoritative: a principal not in `sdk_schema_grants` is removed on deploy.

## Changes

| Commit | Change |
|---|---|
| `1e1dd13` | `databricks-sdk>=0.171.0,<1` (latest release); CI floor matrix, `ci/README.md`, CHANGELOG |
| `a674f5b` | Release 0.1.2: `pyproject.toml`, version tests, template and TPC-H `sdk_version`, `publish_skills` widget, CHANGELOG |
| `52851b0` | Build-2 requests B12 (M1), B13 (M3), B14 (L6), B15 (L8), B16 (L7); owner notes on M2 and L5 |
| `245f677` | Versioned wheel releases: `sdk_release` job and notebook copy the deployed wheel to `releases/<version>/`; templates and TPC-H default `sdk_wheel_subpath` to `releases/${var.sdk_version}`; docs, CHANGELOG, B2 -> F4, tests |

Not committed (gitignored overrides): the SDK dev overrides set `sdk_schema_grants` to the owner and `mkgs-devin` (`USE_SCHEMA`); the bakehouse metric-views overrides pin `sdk_version` `0.1.2` and `sdk_wheel_subpath` `releases/0.1.2`.

Deployed (dev): SDK bundle (0.1.2 wheel, `sdk_release` job, grants), TPC-H metric-views bundle (installs `releases/0.1.2`), bakehouse metric-views bundle.

Verified:

* `sdk_smoke` printed 0.1.2; `sdk_release` published `releases/0.1.2` and its install check passed.
* 0.1.1 rebuilt from `4e7c635` (11 modules identical to that commit's `src/`), uploaded to `releases/0.1.1`, verified by `sdk_release version=0.1.1`.
* Bakehouse `register_metric_views` SUCCESS on `releases/0.1.1`, then on `releases/0.1.2` (3 metric views, smoke 3/3, cardinality 0 failed).
* Both release folders present after a further SDK deploy; Unity Catalog lists both principals on the SDK schema.
* `pytest` 506 passed; the new template test fails on the pre-change template.
* Skills republished to Unity Catalog with `notebooks/publish_skills` (one-time runs, SDK 0.1.2 from `releases/0.1.2`): dry run `128627590468773` planned 1 change (`ontology_tuning/SKILL.md`, the post-0.1.1 owner-acceptance text); publish run `1055078473901390` applied it; dry-run recheck `325882700811833` reported 0 changes. The other five SDK skills were already current. `publish_skills` now installs the wheel from `releases/<version>/` instead of `.internal/`.

## Decisions

* Keep the `<1` upper bound on `databricks-sdk` (the SDK test requires both bounds).
* M2 (unbounded `%pip install --upgrade databricks-sdk` in notebooks) is the owner's convention, not a request. L5 agreed: the 99.0% / 97.6% TPC-H figures are always labelled an offline rescore. L7 agreed (B16).
* Principal ids stay in gitignored overrides, not committed YAML (no workspace values in committed files).
* `setup_project.check_prereqs` still looks in `.internal/`; changing it is a `src/` change, so it waits for the next version (B2 follow-up).

## Files modified

`pyproject.toml`, `CHANGELOG.md`, `ci/README.md`, `ci/github/workflows/genie-ontology-modeled-knowledge-sdk-ci.yml`, `tests/test_config.py`, `tests/test_version.py`, `tests/test_sdk_bundle.py`, `tests/test_template_mv_bundle.py`, `templates/ontology-metric-views/databricks.yml`, `templates/ontology-metric-views/README.md`, `examples/tpch/ontology-metric-views/databricks.yml`, `notebooks/publish_skills.ipynb`, `notebooks/sdk_release.ipynb` (new), `resources/sdk_release.job.yml` (new), `docs/distribution/wheel_publish.md`, `docs/plans/build-2/REQUESTS.md`, this summary and `INDEX.md`.

---

## PR description (manual merge to `main`)

Branch `mg-genie-ontology-build-1-plan` -> `main`. At drafting: 58 commits since `92c38ff`, 225 files (+24,020 / -2,446), all under `genie-ontology-modeled-knowledge-sdk/`; no build output tracked.

**Title:** `genie-ontology-modeled-knowledge-sdk: build 1 (0.1.2): setup, run kit, UC skills, versioned wheels, TPC-H tuning, customer path`

### Summary

Build 1 of the Genie Ontology Modeled Knowledge SDK: waves `1-0`..`1-17`, sessions 18-45 plus 23b. These ran as genie-build-waves job runs, monitored by Devin, with owner fixes in between. The final build verdict passed: the last run checked waves 1-16 and 1-17, and the earlier waves passed in previous build-1 runs. A second-domain customer-path build on `samples.bakehouse` also passed end to end. The release is **0.1.2**.

### What's in it

* **Library** (`src/`)
  * New modules: `setup_project` (guided setup, prerequisite checks, overrides and vars files), `skills_publish` (publishes the skills to Unity Catalog), `targets` (resolves the deployed catalog and schema per target).
  * Fixes: `benchmark` (the verdict comes from `assessment`), `pages` (synonyms compared regardless of order), `geniespace` (agents split at `min(max_metric_views_per_agent, 30)`).
  * Also changed: `config`, `manifest`, `mv_yaml` and `scaffold`.
* **Distribution**
  * The SDK bundle has a schema, the `sdk_wheels` volume and the `sdk_smoke` job.
  * New `sdk_release` job: copies each deployed wheel to `releases/<version>/`, which later deploys keep, and checks that the copy installs. A published version is never changed.
  * Templates pin `releases/${var.sdk_version}`. 0.1.1 was rebuilt from `4e7c635` so projects pinned to it keep working.
  * `databricks-sdk>=0.171.0,<1`.
* **Skills:** the six `ontology-*` skills are updated and published to Unity Catalog, with a workspace-folder fallback; they include a report-simulation reference.
* **Run kit and templates:** project-specific bundle names (`{{project_name}}-ontology-*`); the agents bundle is validated only from wave 4; the wave 13 tuning stop can be accepted by the owner through a committed `docs/tuning/owner_acceptance.md`; consumer access per target through grant variables.
* **CI** (staged in `ci/github/`, not yet active): test and wheel jobs on the minimum and the latest `databricks-sdk`, plus a skills-publish workflow.
* **TPC-H example:** MV-first tuning against a frozen benchmark (tuning 83.8% -> 94.8%, holdout 83.3% -> 97.6%, no agent instruction changes); an offline rescore against the 11 owner-corrected questions gives 99.0% / 97.6%; report simulation 83.75%.
* **Customer path:** the bakehouse project was scaffolded from the published path and its build passed. Tuning 80.1% -> 92.5%, holdout 80.5% -> 87.8% (curve accepted by the owner), report simulation 90.0%. All 15 owner interventions are in `docs/customer-path/run_plan.md`.
* **Docs:** `docs/build-1-observations.md`, `docs/customer-path/run_report.md`, `docs/plans/build-2/REQUESTS.md` (B1-B16, F1-F4), `docs/distribution/wheel_publish.md`, plus `README.md`, `CHANGELOG.md` and `PROJECT_MEMORY.md`.

### Testing

* `pytest`: 506 passed on `databricks-sdk` 0.171.0; the new regression tests fail on the old templates.
* SDK bundle `validate --strict` and deploy (dev); `sdk_smoke` and `sdk_release` SUCCESS for 0.1.2; `sdk_release` also verified the rebuilt 0.1.1 release.
* Bakehouse `register_metric_views` passed on `releases/0.1.1`, then again after re-pinning to `releases/0.1.2` (3 metric views, smoke 3/3, cardinality 0 failed).
* An independent read-only review of `7d3fc3a`..`a8296b8` found no critical or high findings; its medium and low findings are build-2 requests B12-B16.

### Incident during the build (resolved)

The bakehouse project was first scaffolded with the template's generic bundle names, so its deploy shared TPC-H's bundle state and renamed the TPC-H schema. Everything was restored: the 7 metric views re-registered and the TPC-H Genie space answers again. The template now uses project-specific names, with a regression test (F2). An empty orphan event-log schema is left for the owner (B8).

### Owner follow-ups (not blocking the merge)

* Move the CI files to `.github/workflows/` and pin the publish-skills action to a reviewed commit (B12).
* Decide on the orphan schema (B8) and drop the `scratch_*` metric views.
* Point the `check_prereqs` wheel check at `releases/<version>/` in the next version (B2 follow-up).
* The 99.0% TPC-H figure is an offline rescore; reworded questions x032 and x062 need a new evaluation.
