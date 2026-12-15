# Build-2 Requests

Status: **proposed by session 44 (build-1 wave 1-16), not yet accepted or planned.** Source: the P1-6 customer-path child build on `samples.bakehouse` ([run report](../../customer-path/run_report.md), [intervention log](../../customer-path/run_plan.md#intervention-log)). Each request names the intervention-log rows (`row N`) or run-report observations (`O-N`) it closes. Same format as [build-1 requests](../build-1/REQUESTS.md): problem, evidence, change, files, acceptance criteria. Run, job and space ids for the evidence are in the child project's session notes, not here.

Requests B9 and B10 change genie-build-waves, not this SDK; they are recorded here so the customer path has one list.

B12-B16 were added by the owner on 2026-11-30 from the independent read-only review of build 1 (`7d3fc3a`..`a8296b8`, findings M1-M3 and L4-L8). M2 (unbounded `%pip install --upgrade databricks-sdk` in notebooks) is the owner's notebook convention and is not a request. The owner agreed with L5: the 99.0% / 97.6% TPC-H figures are an offline rescore of the final eval against the corrected benchmark (the deployed space still has the frozen benchmark, 181/191), and every place that quotes them says so.

| # | Request | Closes | Size |
|---|---|---|---|
| B1 | [Release wave: rebuild, republish and smoke-test the wheel and skills](#b1-release-wave) | rows 1, 15 (skill republish) | M |
| B2 | [Keep older wheel versions in the SDK volume](#b2-keep-older-wheel-versions) (**done in 0.1.2**, see F4; follow-up left) | row 2 | S |
| B3 | [Git-folder prerequisite for `DIRECTORY` objects](#b3-git-folder-prerequisite-for-directory-objects) | row 4 | S |
| B4 | [Guided notebook writes every input the run kit reads](#b4-guided-notebook-writes-every-input-the-run-kit-reads) | rows 3, 6, 9; known gaps 1-3 | M |
| B5 | [`write_vars_file` takes the monitor and skills-schema options](#b5-write_vars_file-takes-the-monitor-and-skills-schema-options) | row 8 | S |
| B6 | [Pages preflight reports title collisions](#b6-pages-preflight-reports-title-collisions) | row 12 | S |
| B7 | [Pre-deploy guard against another project's bundle state](#b7-pre-deploy-guard-against-another-projects-bundle-state) | row 14 | M |
| B8 | [Decide on the orphan event-log schema (owner)](#b8-orphan-event-log-schema-owner) | row 14 | S |
| B9 | [genie-build-waves: `deploy_instance.py` docstring](#b9-genie-build-waves-deploy_instancepy-docstring) | row 7 | S |
| B10 | [genie-build-waves: sessions may delete files in their own `owned_paths`](#b10-genie-build-waves-deletes-inside-owned_paths) | row 13 | S-M |
| B11 | [UC skills load by id in unattended child sessions](#b11-uc-skills-load-by-id-in-unattended-child-sessions) | O-1 | M |
| B12 | [Pin the publish-skills action to a reviewed commit](#b12-pin-the-publish-skills-action) | review M1 | S |
| B13 | [Project-specific bundle names for the TPC-H example](#b13-project-specific-bundle-names-for-the-tpc-h-example) | review M3, row 14 | M |
| B14 | [Skills and templates carry a published version](#b14-skills-and-templates-carry-a-published-version) | review L6 | S-M |
| B15 | [Say what "never overwritten" covers](#b15-say-what-never-overwritten-covers) | review L8 | S |
| B16 | [A release needs one run that checks every wave](#b16-a-release-needs-one-run-that-checks-every-wave) | review L7 | M |
| B30 | [Remove `taskValues.set` from `register_single_mv` (supersedes PR #19)](#b30-remove-taskvaluesset-from-register_single_mv-supersedes-pr-19) | PR #19; loop failures on a customer workspace (2026-11-30) | S |
| F1-F3 | [Fixed during build 1: keep the regression tests](#fixed-during-build-1) | rows 11, 14, 15 | - |

---

## B1. Release wave

**Problem.** No wave rebuilds and republishes the SDK wheel after source changes. The published `0.1.0` wheel lacked `setup_project` and `skills_publish` and still had fixed bugs, so the guided notebook could not run from it. A stale `build/lib` also shipped old modules. Skill changes (for example the wave 13 `ontology-tuning` change) reach Unity Catalog only when someone reruns `notebooks/publish_skills`.

**Evidence.** Intervention log rows 1 and 15. The SDK was bumped to `0.1.1` by hand (SDK commit `4e7c635`), the wheel build now cleans `build/` and `dist/`.

**Change.**
1. A release wave (last wave of every SDK build, or a separate release job) that bumps the version when `src/` changed, builds the wheel from a clean tree, deploys the SDK bundle, runs `sdk_smoke` and runs `publish_skills`.
2. A check that compares the module list and file hashes inside the published wheel with `src/genie_ontology_modeled_knowledge_sdk/` at the release commit.
3. A check that every skill in Unity Catalog matches `skills/<folder>/` (file hashes).

**Files.** `pyproject.toml`, `databricks.yml`, `resources/*.yml`, `notebooks/sdk_smoke.ipynb`, `notebooks/publish_skills.ipynb`, `ci/` (new check), `docs/distribution/wheel_publish.md`, `tests/` (new test for the wheel-content check).

**Acceptance criteria.**
- [ ] After a source change, the release wave publishes a new version and `sdk_smoke` prints it.
- [ ] The wheel-content check fails on a wheel built from an older commit and passes on the release build.
- [ ] The skills check fails when a `SKILL.md` differs from the published skill.

## B2. Keep older wheel versions

**Problem.** Deploying the SDK bundle replaced the volume's artifacts and removed the `0.1.0` wheel, so a deployed project job pinned to it broke until it was re-pinned and redeployed.

**Evidence.** Intervention log row 2 (the TPC-H metric-views bundle had to be redeployed on `0.1.1`).

**Change.** Upload each wheel to a versioned path that the bundle does not prune (or copy it there after deploy), so pinned projects keep working; keep the stable path for the newest version. Until then, the docs say projects must re-pin and redeploy on every SDK release ([usage, Getting the SDK](../../usage.md#getting-the-sdk)).

**Files.** `databricks.yml`, `resources/*.yml`, `docs/distribution/wheel_publish.md`, `docs/usage.md`.

**Status (2026-11-30, owner).** Done outside a build in 0.1.2 (F4): the `sdk_release` job publishes `releases/<version>/` and the templates pin it. Left for build 2: `setup_project.check_prereqs` (`DEFAULT_WHEEL_SUBPATH = ".internal"`) should look for `releases/<version>/` (a `src/` change, so a new version), and `docs/usage.md` still says projects must re-pin on every release.

**Acceptance criteria.**
- [x] After deploying version N+1, a job pinned to version N still installs its wheel (bakehouse `register_metric_views` on `releases/0.1.1` after 0.1.2 was deployed).
- [ ] `check_prereqs` passes for both versions.

## B3. Git-folder prerequisite for `DIRECTORY` objects

**Problem.** `check_prereqs` reported `git_folder: action` for a project inside a Git folder on a feature branch.

**Evidence.** Intervention log row 4: `setup_project._git_folder` expects workspace `object_type` `REPO`; this workspace returns `DIRECTORY` for Git folders. The Repos API confirmed the folder and branch.

**Change.** In `_git_folder`, when a parent path is a `DIRECTORY`, also try `repos.get(object_id)` (or `GET /api/2.0/repos?path_prefix=`) before reporting `action`.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/setup_project.py`, `tests/test_setup_project.py`.

**Acceptance criteria.**
- [ ] A mocked workspace that returns `DIRECTORY` for a Git folder gives `git_folder: pass` with the branch; a plain directory still gives `action`.

## B4. Guided notebook writes every input the run kit reads

**Problem.** The guided notebook takes `pages_domain_id`, `skills_catalog` / `skills_schema` and `branch` widgets but does not pass them to the scaffold: `sdk_config.json` lacks `pages_domain_id` and `skills`, the scaffolded `PROJECT_MEMORY.md` lacks its "SDK skills" section, and the run kit `branch` defaults to `genie-build-<project_name>` whatever the widget says. Widget values also persist per user (TPC-H values reappeared with `example` = `none`), the `max_metric_views_per_agent` default `50` triggers a config warning, and running the notebook inside the SDK Git folder edits `pyproject.toml`, creates `uv.lock` and saves outputs into the notebook.

**Evidence.** Intervention log rows 3, 6 and 9 and the session 43 known gaps 1-3 in the run plan. The child project's `sdk_config.json` got `pages_domain_id` and `skills` by hand; its `PROJECT_MEMORY.md` differs from a fresh scaffold only by the missing "SDK skills" section ([run report, no-hand-edits diff](../../customer-path/run_report.md#no-hand-edits-diff)).

**Change.**
1. Write `pages_domain_id` and `skills` (`catalog`, `schema`) into `sdk_config.json` before `scaffold_project`, and pass `branch` to `scaffold_project`.
2. Default `max_metric_views_per_agent` to `30`.
3. Add a `reset_widgets` option (or clear all inputs when `example` changes) and print every widget value before scaffolding.
4. Ship the notebook with outputs stripped and warn when it runs inside the SDK folder (or copy itself to the user's home first).

**Files.** `notebooks/init_ontology_project.ipynb`, `src/genie_ontology_modeled_knowledge_sdk/setup_project.py`, `tests/test_setup_project.py`, `docs/usage.md`.

**Acceptance criteria.**
- [ ] With all widgets set, the scaffolded `sdk_config.json` has `pages_domain_id` and `skills`, `PROJECT_MEMORY.md` has the "SDK skills" section, and `waves.json` `branch` equals the `branch` widget.
- [ ] Default widgets give no `config_warnings`.
- [ ] Running the notebook from the SDK folder leaves `git status` of the SDK clean (or stops with a warning).

## B5. `write_vars_file` takes the monitor and skills-schema options

**Problem.** The genie-build-waves vars file written by the notebook has only the seven required keys. The owner had to add `monitor_principal`, `monitor_job_level` and `create_skills_schema` (`false` when the SDK schema already exists) by hand and redeploy.

**Evidence.** Intervention log row 8 (setup_helper: "No monitor_principal").

**Change.** Optional `monitor_principal`, `monitor_job_level` (default `CAN_MANAGE_RUN` when a principal is set) and `create_skills_schema` inputs on `ProjectInputs`, guided-notebook widgets for them, and `write_vars_file` writes them when set.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/setup_project.py`, `notebooks/init_ontology_project.ipynb`, `tests/test_setup_project.py`, `docs/usage.md`.

**Acceptance criteria.**
- [ ] With the three inputs set, the vars file has the three keys; without them, it is unchanged from today.

## B6. Pages preflight reports title collisions

**Problem.** Discover page titles are unique per domain. Two child glossary terms (`Customer`, `Supplier`) collided with TPC-H pages in the shared dev domain and were skipped as `exists_not_owned` in the live run, which blocked wave 4.

**Evidence.** Intervention log row 12. The owner renamed the terms through `domain_context`.

**Change.** The Pages dry run (and `check_prereqs` when `pages_domain_id` is set) lists the glossary titles that already exist in the domain and are not owned by the project, so the collision shows before the build.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/pages.py`, `src/genie_ontology_modeled_knowledge_sdk/setup_project.py`, `tests/test_pages.py`, `templates/run/plans/07_uc_pages.md`.

**Acceptance criteria.**
- [ ] A mocked domain with a same-title page makes the dry run report it as a collision; a domain without it reports none.

## B7. Pre-deploy guard against another project's bundle state

**Problem.** Two projects whose bundles had the same name shared one `~/.bundle/<name>/<target>` state. A child deploy repointed the TPC-H registration job and renamed its schema, and a later deploy would have deleted the TPC-H Genie space (refused by the session).

**Evidence.** Intervention log row 14. SDK `cc19637` makes bundle names project-specific (F2), but a project scaffolded before that commit, or two projects with the same `project_name`, can still collide.

**Change.** Before any `bundle deploy`, sessions (run kit plans 06, 09, 11-17) and the guided notebook run `bundle plan` and refuse to deploy when it would delete or rename a resource the project did not create, or when the bundle's `workspace.root_path` state lists resources of another project. `check_prereqs` warns when the bundle root path already has state.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/setup_project.py`, `templates/run/plans/*.md` (deploying plans), `templates/run/README.md`, `tests/test_setup_project.py`, `tests/test_run_kit.py`.

**Acceptance criteria.**
- [ ] A `bundle plan` fixture with a delete of a foreign resource makes the guard refuse; a create-only plan passes.
- [ ] Every deploying run kit plan names the guard before its deploy step (run kit test).

## B8. Orphan event-log schema (owner)

**Problem.** The incident in row 14 left an extra schema holding only hidden `event_log_*` tables; `DROP SCHEMA ... RESTRICT` was refused, so it was renamed with an `_orphan_` suffix.

**Evidence.** Intervention log row 14.

**Change.** Owner decision: drop it with `CASCADE` after confirming the event logs are not needed, or keep it and record why. Not a code change.

**Files.** none (owner action).

**Acceptance criteria.**
- [ ] The schema is dropped, or the decision to keep it is recorded in `PROJECT_MEMORY.md`.

## B9. genie-build-waves: `deploy_instance.py` docstring

**Problem.** The `deploy_instance.py` docstring says to run it from Genie Code through Python `subprocess`. From Genie Code the runtime auth fails, and with a token the CLI refuses outside the web terminal; `setup_helper` already says web terminal only.

**Evidence.** Intervention log row 7 (the owner deployed from the web terminal).

**Change.** genie-build-waves: drop the Genie Code advice from the docstring and say "web terminal only", matching `setup_helper`. This SDK's usage guide already says so ([usage step 4](../../usage.md#4-deploy-genie-build-waves-for-the-run)).

**Files.** genie-build-waves `scripts/deploy_instance.py`, genie-build-waves README.

**Acceptance criteria.**
- [ ] The docstring and README name the web terminal as the only supported place to run it.

## B10. genie-build-waves: deletes inside `owned_paths`

**Problem.** A session renamed two glossary files inside its own `owned_paths`; Auto Mode refused one of the two moves to Trash, so the session ended `blocked` and the wave failed. The owner deleted the file and repaired the wave.

**Evidence.** Intervention log row 13.

**Change.** genie-build-waves: let sessions delete files that match their own `owned_paths` (or render a default `workspace.delete` authorization scoped to `owned_paths` into each edit session's prompt).

**Files.** genie-build-waves setup (authorization rendering), session-runner skill, tests.

**Acceptance criteria.**
- [ ] An edit session can delete a file in its `owned_paths` without owner action; a delete outside them is still refused.

## B11. UC skills load by id in unattended child sessions

**Problem.** 28 of the 29 child-build session summaries report that the UC skill ids (the session runner and the SDK skills in the SDK schema) did not resolve through `readSkillFile`, and that they followed the workspace-folder fallback; none reports a load by id. The fallback worked, so the build passed, but the R1 goal (sessions load governed skills by id) was not met on the customer path. In the same workspace, build-1 sessions do load the session runner by id from the build-waves skills schema.

**Evidence.** Run report observation O-1; the child session summaries name the fallback path. Run plan step 11 accepts the fallback as evidence.

**Change.** Find why ids in the SDK schema do not resolve for the child build's run-as identity (grants on the skills schema or skill volumes, the id format the run kit renders, or the skills list the job passes), fix it, and add a `check_prereqs` probe that loads one skill by id as the build identity.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/setup_project.py`, `templates/run/waves.json` / `templates/run/plans/*.md` (skill id text), `docs/skills/README.md`, `tests/`.

**Acceptance criteria.**
- [ ] A child-build session summary names the UC skill id it loaded, not the fallback.
- [ ] `check_prereqs` reports `action` when the build identity cannot load a skill by id.

## B12. Pin the publish-skills action

**Problem.** `ci/github/workflows/publish-genie-ontology-skills.yml` pins `databricks/unity-gateway/actions/publish-skills@0000000000000000000000000000000000000000` with a TODO. It is dormant while it lives in `ci/github/workflows/`, but once it moves to `.github/workflows/` every push to main fails at the publish step.

**Evidence.** Build-1 review M1 (line 68 of the workflow).

**Change.** Pin a reviewed commit SHA of the action (with the release tag in a comment) in the same change that moves the workflow to `.github/workflows/`; add a CI lint step that fails on an all-zero or missing SHA in any `uses:` line.

**Files.** `ci/github/workflows/publish-genie-ontology-skills.yml`, `ci/README.md`, `tests/` (workflow lint).

**Acceptance criteria.**
- [ ] Every `uses:` line in `ci/github/workflows/*.yml` has a 40-hex SHA that is not all zeros.
- [ ] The lint test fails on the current placeholder.

## B13. Project-specific bundle names for the TPC-H example

**Problem.** `examples/tpch/ontology-metric-views/databricks.yml` and `examples/tpch/ontology-genie-agents/databricks.yml` still use the generic names `ontology-metric-views` / `ontology-genie-agents`. F2 (`cc19637`) fixed only newly scaffolded projects, so a project scaffolded from a pre-`cc19637` template still shares TPC-H's bundle state, which is how the row 14 incident happened.

**Evidence.** Build-1 review M3; intervention log row 14.

**Change.** Rename both TPC-H bundles to `tpch-ontology-metric-views` / `tpch-ontology-genie-agents` with a state migration, not a plain rename: the bundle name sets `workspace.root_path`, so a renamed bundle starts with empty state and would create duplicate resources. Use `bundle deployment bind` for the existing job, schema, volume and Genie space (the same unbind/bind pattern as the row 14 recovery), then deploy and check that no resource was created or deleted. Add a test that every bundle in `examples/` has a project-specific name.

**Files.** `examples/tpch/ontology-*/databricks.yml`, `examples/tpch/README.md`, `docs/usage.md`, `tests/`.

**Acceptance criteria.**
- [ ] After the migration, `bundle summary` for both TPC-H bundles shows the same resource ids as before, and the registration job and the Genie space still answer.
- [ ] The test fails on a generic bundle name.

## B14. Skills and templates carry a published version

**Problem.** `skills/ontology-tuning/SKILL.md` and `templates/run/*` changed after the 0.1.1 publish (`4e7c635`) without a version bump. Scaffold reads templates from the SDK checkout and the skills are published separately, so a project cannot tell which revision of the skills and run kit it got, and the Unity Catalog skills can be a revision behind the repo.

**Evidence.** Build-1 review L6.

**Change.** Treat `skills/**` and `templates/**` as released content: a change to them bumps the SDK version like `src/` does, `publish_skills` stamps the SDK version into each published skill, and scaffold writes the SDK version into the project's `sdk_config.json`. Builds on B1 (release wave).

**Files.** `src/genie_ontology_modeled_knowledge_sdk/skills_publish.py`, `src/genie_ontology_modeled_knowledge_sdk/scaffold.py`, `notebooks/publish_skills.ipynb`, `ci/` (version-bump check), `tests/`.

**Acceptance criteria.**
- [ ] CI fails when `skills/**` or `templates/**` changed since the last release tag without a version bump.
- [ ] A published skill and a scaffolded project both record the SDK version they came from.

## B15. Say what "never overwritten" covers

**Problem.** Two rules use the same words for different things. `skills_publish.py` (line 315) uploads skill files with `overwrite=True`, while the "never overwritten" rule in `setup_project.py` covers local project files only. Neither docstring says which.

**Evidence.** Build-1 review L8.

**Change.** State the scope in both docstrings and in `docs/skills/README.md`: published skill files are always replaced by the current repo version; local project files written by setup are never replaced. Add a test for each behavior.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/skills_publish.py`, `src/genie_ontology_modeled_knowledge_sdk/setup_project.py`, `docs/skills/README.md`, `tests/`.

**Acceptance criteria.**
- [ ] Both docstrings name what is and is not overwritten.
- [ ] Tests cover a republish replacing a remote skill file and a second setup run leaving a local file unchanged.

## B16. A release needs one run that checks every wave

**Problem.** The build-1 `BUILD_PASSED` verdict came from a run that checked 2 waves and listed 17 as `disabled` because they passed in earlier runs. The job allows this, but nothing shows that all waves pass together on the final commit.

**Evidence.** Build-1 review L7 (the owner agrees).

**Change.** Before a release, require one verification run on the release commit in which every wave's gate is evaluated: either a full run, or a gate-only re-check of every earlier wave (no sessions) that recomputes each gate against the final tree. The release (B1) is blocked until that run's verdict passes with no `disabled` waves.

**Files.** genie-build-waves (gate-only mode or verdict rule), `docs/distribution/wheel_publish.md`, `docs/plans/` (release checklist).

**Acceptance criteria.**
- [ ] A release verdict lists every wave with `pass`, none `disabled`, all on the release commit.
- [ ] A release is refused when the newest verdict has a `disabled` wave.

## B30. Remove `taskValues.set` from `register_single_mv` (supersedes PR #19)

**Problem.** `register_single_mv` is the inner task of the `register_each_mv` `for_each_task` in the metric-views bundle (DAB 1). Its exit cell calls `dbutils.jobs.taskValues.set(key="summary", value=summary)` just before `dbutils.notebook.exit(json.dumps(summary))`. In workspaces where setting task values inside a `for_each` iteration is not available (Beta), every iteration fails after the metric view has already been created, so the registration job fails although the views exist.

**Evidence.**
* Open PR #19 (2026-11-29, external contributor `nulledBrad`) reports it from a customer workspace run (2026-11-30 failures) and removes the call. It has merge conflicts because build 1 (PR #21) rewrote both notebooks (multi-line `summary` with `catalog` / `schema`, Databricks cell metadata), and it has no comments or reviews.
* On `main` at `7b9fc3a` the call is still in `templates/ontology-metric-views/notebooks/register_single_mv.ipynb` and `examples/tpch/ontology-metric-views/notebooks/register_single_mv.ipynb`; `templates/ontology-metric-views/resources/register_metric_views.job.yml` still runs that notebook as the `for_each_task` inner task.
* No test covers it. The build-1 TPC-H and bakehouse registration runs passed only because their workspace accepts the call.

**Change.**
1. Remove the `dbutils.jobs.taskValues.set(key="summary", value=summary)` line from both `register_single_mv` notebooks and keep `dbutils.notebook.exit(json.dumps(summary))` as the iteration's output.
2. Add `test_register_single_mv_sets_no_task_values` to `tests/test_template_mv_bundle.py`, parametrized over the template bundle and the TPC-H bundle: the notebook's code cells contain no `taskValues.set(` and do contain `notebook.exit(`.
3. Leave the other `taskValues.set` calls alone (`generate_manifest`, whose `metric_view_list` feeds the loop, plus `smoke_test` and `cardinality_test`): they run as normal tasks outside the loop.
4. Credit PR #19 and its author in the commit message; close PR #19 with a note that points to the build-2 PR.
5. Version bump and CHANGELOG entry (template content change; see B14).

**Files.** `templates/ontology-metric-views/notebooks/register_single_mv.ipynb`, `examples/tpch/ontology-metric-views/notebooks/register_single_mv.ipynb`, `tests/test_template_mv_bundle.py`, `CHANGELOG.md`, `pyproject.toml` (version).

**Acceptance criteria.**
- [ ] Neither `register_single_mv` notebook contains `taskValues.set(`.
- [ ] `test_register_single_mv_sets_no_task_values` passes for the template and the TPC-H bundle (and fails on the current notebooks).
- [ ] `register_each_mv` finishes `SUCCESS` for every iteration on a workspace that rejects task values in a loop (fallback if no such workspace is available: dev `bundle validate --strict` plus the unit test).
- [ ] The TPC-H `register_metric_views` run in the existing development workspace still succeeds.
- [ ] PR #19 is closed with a reference to the build-2 PR.

**Sequencing.** No dependencies. Build it before any build-2 run that loops over metric views on a customer workspace, alongside B1, B14 and B16 (the release-hygiene group), so the next release carries the fix.

## Sequencing

Build 2 is not planned yet; this records the ordering constraints known so far.

| Request | Constraint |
|---|---|
| B30 | No dependencies. Before any build-2 run that loops over metric views on a customer workspace; grouped with B1, B14, B16 so the next release includes it |

## Fixed during build 1

These interventions were fixed in the SDK during the P1-6 run, with a regression test that fails on the old template. Build 2 keeps the tests; nothing else to do.

| # | Row | Fix | SDK commit |
|---|---|---|---|
| F1 | 11 | Run kit waves 2-3 validate only the metric-views bundle (agent files are written in wave 4) | `39020cf` |
| F2 | 14 | Templates name bundles `{{project_name}}-ontology-*`, so projects never share bundle state | `cc19637` |
| F3 | 15 | Wave 13 `asymptote` check passes with an owner-committed `docs/tuning/owner_acceptance.md` when tuning is exhausted | `6313597` |
| F4 | 2 (B2) | `sdk_release` job keeps every version under `releases/<version>/`; templates default `sdk_wheel_subpath` to it; 0.1.1 rebuilt from `4e7c635` | 0.1.2 release commit |
