# Build-2 Requests

Status: **build-2 requests decided and ready for planning** (all decisions D1-D15 decided by the owner 2026-12-14; `waves.json` and per-session plans to be synthesized by Genie Code in the owner's development workspace on branch `mg-genie-ontology-build-2-plan`). B1-B16 proposed by session 44 (build-1 wave 1-16); B30 and B31 added by the owner 2026-12-15; B32 (Genie sub-agent routers, 50-source limit) and decisions D11-D15 added 2026-12-15 from the sub-agents design ([genie-sub-agents](../../research/genie-sub-agents.md)); B17-B29 and decisions D1-D10 added 2026-12-15 from the modeled knowledge feature-set design, see [below](#modeled-knowledge-feature-set-b17-b29). Open items before planning: [below](#open-items-before-planning). Source of B1-B11: the P1-6 customer-path child build on `samples.bakehouse` ([run report](../../customer-path/run_report.md), [intervention log](../../customer-path/run_plan.md#intervention-log)). Each request names the intervention-log rows (`row N`) or run-report observations (`O-N`) it closes. Same format as [build-1 requests](../build-1/REQUESTS.md): problem, evidence, change, files, acceptance criteria. Run, job and space ids for the evidence are in the child project's session notes, not here.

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
| B17 | [Platform checks spike](#b17-platform-checks-spike) | open questions in the three 2026-12-14 research docs | M |
| B18 | [Feature flags and preview detection](#b18-feature-flags-and-preview-detection) | no way to enable or detect previews; overlaps B4, B5 | M |
| B19 | [Relationship model from EDA](#b19-relationship-model-from-eda) | cross-view joins live only in measure comments | M |
| B20 | [Companion AI/BI dashboard generation](#b20-companion-aibi-dashboard-generation) | no consumer surface beyond Genie | L |
| B21 | [Dashboard deploy](#b21-dashboard-deploy) | agents bundle has no dashboards | M |
| B22 | [Dashboard relationships (GA)](#b22-dashboard-relationships-ga) | multi-fact questions across metric views | M |
| B23 | [UC metric view relationships (Beta)](#b23-uc-metric-view-relationships-beta) | agents cannot see joins between metric views | M |
| B24 | [Query-time joins (Beta)](#b24-query-time-joins-beta) | no guidance for cross-view SQL; build-1 rows 30-33 | S-M |
| B25 | [UC wikis (Beta)](#b25-uc-wikis-beta) | table and metric view docs are comments only | M |
| B26 | [Pages publish flag (Beta)](#b26-pages-publish-flag-beta) | DRAFT pages are visible only in the owner's conversations | S |
| B27 | [Recommendations wave and local metric view suggestions](#b27-recommendations-wave-and-local-metric-view-suggestions) | preview suggestions scattered across sessions | S-M |
| B28 | [Dashboard and Genie agreement](#b28-dashboard-and-genie-agreement) | two surfaces could disagree on the same KPI | M |
| B29 | [Design docs for the modeled knowledge feature set](#b29-design-docs-for-the-modeled-knowledge-feature-set) | L100/L200 do not describe B17-B28 | S-M |
| B30 | [Remove `taskValues.set` from `register_single_mv` (supersedes PR #19)](#b30-remove-taskvaluesset-from-register_single_mv-supersedes-pr-19) | PR #19; loop failures on a customer workspace (2026-11-30) | S |
| B31 | [Native BI import as a Wave 4 seed](#b31-native-bi-import-as-a-wave-4-seed) | D9; `dashboard_inputs` handled by SDK-only extraction | M |
| B32 | [Genie sub-agent routers and the 50-source agent limit](#b32-genie-sub-agent-routers-and-the-50-source-agent-limit) | D11-D15; split agents without a single entry point; SDK limit 30 vs documented 50 | L |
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

## Modeled knowledge feature set (B17-B29)

Matthew Giglia | Field Engineering
Version: 0.2 | Date: 2026-12-15 | Status: Decided (D1-D10, owner, 2026-12-14); ready for planning

Sources: [aibi-dashboards.md](../../research/aibi-dashboards.md), [metric-view-joins-and-relationships.md](../../research/metric-view-joins-and-relationships.md), [uc-wikis-and-pages.md](../../research/uc-wikis-and-pages.md) (research drafts, not yet verified on the platform; B17 verifies them). This section is the shared design for B17-B29, written so the build-2 plans and `waves.json` can be derived from this file alone.

### Two tiers

* **GA standard (default on).** A companion AI/BI dashboard per domain over the metric views the SDK registers, with dashboard relationships (GA 2026-10-29) between those metric views. Generated, deployed by bundle and gated like the Genie Agent. Turned off only by `features.companion_dashboard.enabled: false`.
* **Preview (Beta / Public Preview), mode `off | suggest | apply`, default `suggest`.** In `suggest`, every run writes the exact objects it would create (SQL, payloads, wiki and Page bodies) into `docs/previews/` on the project's build branch and records an owner request; nothing is created. In `apply`, the SDK creates them, but only after a per-workspace capability probe passes; when the probe fails, the feature drops to `suggest` with a warning and an owner request, and the build does not fail (D4 decided 2026-12-14). Covers UC metric view relationships, query-time joins, wikis, Pages publishing and domain creation. Local metric views have their own setting, `local_mv_mode` (`off | suggest | apply_extend`, default `suggest`, D7).
* This generalizes the existing Pages pattern: dry run first, "publishing deferred" without `pages_domain_id`, domains only proposed (run kit plan 07, design decision 2).

### Request flow

* Each suggestion that needs a human (enable a preview, a `MANAGE` or `MANAGE PAGES` grant, curator certification) is a session status `requests` entry with `to: owner`, priority `normal` (never blocks the wave); the gate lists it.
* Preview prerequisites are rendered into a wave's `manual_prereqs` (with `done_when`) only when that feature's mode is `apply`.

### Features block in sdk_config.json

```json
"features": {
  "companion_dashboard": {"enabled": true, "relationships": true, "publish": false},
  "previews": {
    "default_mode": "suggest",
    "mv_relationships": "suggest", "query_time_joins": "suggest",
    "wikis": "suggest", "pages_publish": "suggest",
    "local_mv_mode": "suggest", "domain_creation": "suggest",
    "subagents_mode": "suggest"
  }
}
```

* `subagents_mode` (B32, D11-D15): `off | suggest | apply`, default `suggest` (D4); `suggest` writes router definitions, per-subagent guidance and a manual attach checklist to `docs/previews/subagents.md`; `apply` is blocked until B17 finds an API or bundle path to attach subagents and falls back to `suggest`; `regulated_domain: true` forces `off`; preflight checks the admin preview "Subagents in Genie Agents". The cross-domain router reads `subagents.cross_domain_agents` (proposed key).
* `companion_dashboard.publish` defaults to `false` and is only the project default; publishing, data access mode and run-as identity are per-target bundle variables set at promotion (D5). The SDK never configures the published dashboard's companion Genie (D6).
* `pages_publish: apply` stands in for `pages_status` (kept as a back-compat alias).
* `local_mv_mode` (D7 decided 2026-12-14) replaces `local_metric_views`: `off | suggest | apply_extend`, default `suggest`. `apply_extend` may only create local metric views that extend an SDK-generated UC metric view with dashboard-only fields or measures (no new sources, joins or filters); local measure names carry a prefix (for example `dash_`) and must not collide with any UC measure in the domain; every one is logged to the promotion backlog `docs/recommendations/local_mv_backlog.md` (B27); it is `off` in regulated domains unless explicitly enabled; and it is not available on parameterized UC metric views (they cannot be extended locally). Why: Genie Agents cannot use local metric views and Genie One may learn from them only at lower authority than governed assets. Local metric views are GA (2026-08-20), so `apply_extend` is not gated by the preview probe, but it is opt-in. A regulated domain is marked by a new optional `sdk_config.json` key `regulated_domain: true` (name proposed); there the default resolves to `off` and only an explicit `local_mv_mode` value enables it.
* Probe (`setup_project.check_previews(ws, cfg)`, at setup and in wave 0): warehouse version (`SELECT current_version()`, DBR 19+ / DBSQL 2026.47+); relationships (add and drop one on a `scratch_*` view in the SDK schema); wikis (GET on a scratch view, telling feature-disabled from not-found); Pages (list or publish rights on `pages_domain_id`); `MANAGE` on the target schema (wikis). Results go to `docs/previews/capabilities.json` and `docs/inputs_report.md`.

### Artifacts on the project build branch

Written to the run's build branch (`genie-build-<project>`) and to `examples/tpch/` when the SDK dogfoods.

* `ontology-metric-views/relationships/<domain>.yml`: the single relationship source of truth (name, source and target metric view, cardinality, `on` / `using`, evidence query, orphan rate from EDA) (D3 decided 2026-12-14: never edit the rendered outputs by hand; regenerate them from this file). Renders to the dashboard relationships (GA, applied) and to `relationships/rendered/*.sql` UC `ALTER VIEW ... RELATIONSHIP` statements (Beta, suggested or applied).
* `ontology-genie-agents/dashboards/<domain>.lvdash.json` (tokenized; rendered into gitignored `.rendered/` like the agent files), `docs/dashboards/dashboard_spec.md`, `docs/dashboards/dashboard_validation.md`.
* `docs/previews/`: `README.md` (feature, release status, detected, mode, action taken), `capabilities.json`, `mv_relationships.md`, `query_time_joins.md` (example SQL, candidate benchmark questions), `wikis/<object>.md` (draft bodies), `pages_publish.md` (pages to publish, grants needed), `local_metric_views.md` (suggest output for local metric views), `domains.md` (points to the existing domain proposal), `RECOMMENDATIONS.md`.
* A "Preview features" section in the project `PROJECT_MEMORY.md`, and one owner request per item that needs a human.

### Bundle resources

* DAB 1 (`ontology-metric-views`): new `register_relationships` task in `register_metric_views`, after the `register_each_mv` forEach, behind a `condition_task` on job parameter `enable_mv_relationships`; runs on every registration (`DROP CONSTRAINT IF EXISTS` then `ADD`).
* DAB 2 (`ontology-genie-agents`, D1 decided 2026-12-14: no third bundle): `resources.dashboards.<domain>` inside the agent bundle, deployed with the Genie Agents in one wave, with `file_path`, `warehouse_id` and, if B17 confirms it, `dataset_catalog` / `dataset_schema`; a `dashboard_permissions` complex grant variable like `agent_permissions`.
* Pages and wikis have no bundle resource: REST calls from sessions or job tasks.

### Wave mapping

L100 wave ids are design waves. Run kit wave ids stay stable (append-only): new sessions take letter suffixes like the existing 10a-10c, and one new run kit wave 15 is added.

| L100 wave | Change | Tier | Run kit wave / session | New gate check |
|---|---|---|---|---|
| 2 Context | Ingest the native Power BI / Tableau import output as a seed (`docs/context/bi_import/seed.yml`), or write `docs/previews/bi_import.md` when the import has not been run (B31, D9) | GA | 1 / 03 | - |
| 3 EDA | Relationship candidates (verified keys, cardinality, orphan rate) | GA | 1 / 04 | - |
| 4 Synthesis | Review the BI import seed (accept / modify / reject in `seed_review.md`); single-grain rule; `rely` only for EDA-proven unique keys; views with `one_to_many` joins flagged not eligible for query-time joins; `relationships/<domain>.yml` | GA | 2 / 05 | - |
| 5 Registration | unchanged | GA | 3 / 06 | - |
| **5.2 MV relationships (new)** | Rendered SQL always; `apply` runs `register_relationships` in the same job run | Beta | 3 / 06 | `relationships` |
| 5.5 Pages | `pages_publish` mode (default DRAFT), certification suggestions | Beta | 4 / 07 | - |
| **5.6 Wikis (new)** | Draft bodies for source tables and metric views; `apply` upserts through the wikis API | Beta | 4 / **07b** | - |
| 6 Agent curation | Query-time-join example SQL (`apply` only); agents split at `min(max_metric_views_per_agent, 50)` (B32, D14) | GA / Beta | 4 / 08 | - |
| **6 Domain router (new step)** | `<domain>_router_agent` over split subdomain agents, guidance from subdomain metadata and Pages terms; `suggest` writes `docs/previews/subagents.md` (B32) | Beta | 4 / **08c** | `router_plan` |
| **Project-level cross-domain router (new step)** | Parent over domain-level agents from `subagents.cross_domain_agents`; nesting (max 5) and count (max 50) checks (B32) | Beta | **16 / 20** | `router_plan` |
| **7.5 Companion dashboard (new)** | `.lvdash.json` with SQL datasets over the metric views (`MEASURE()`, parameters) plus dashboard relationships | GA | 4 / **08b** | `dashboard_file` |
| 7 Deploy | Agents and dashboard in one DAB 2 deploy; every dataset executes; CAN VIEW on every subagent for the parent's principals (B32) | GA | 5 / 09 | `dashboard_probe`, `subagent_grants` |
| 8 Tuning | Cross-metric-view benchmark category; dashboard/Genie KPI agreement; routing benchmark category on the parent in Agent mode (B32) | GA | 6 (10c), 14 (18) | `kpi_agreement`, `routing_benchmark` |
| **8.5 Recommendations (new)** | Consolidate `docs/previews/` into `RECOMMENDATIONS.md` and owner requests | - | **15 / 19** | `preview_report` |

* `relationships` (wave 3): in `apply`, the constraints are in `INFORMATION_SCHEMA.TABLE_CONSTRAINTS`; in `suggest`, the rendered SQL exists and validates.
* Wave 4 concurrency becomes 4 (07, 07b, 08, 08b) with disjoint `owned_paths`: 07b owns `docs/previews/wikis/**` and `docs/wikis/**`; 08b owns `ontology-genie-agents/dashboards/**` and `docs/dashboards/**`; session 19 owns `docs/previews/RECOMMENDATIONS.md` and `docs/previews/README.md`.
* One deployer per wave is kept: dashboards deploy with the agents in wave 5 (session 09).

### Risks and open questions (B17 answers these)

1. Does `CREATE OR REPLACE VIEW` keep relationships and wikis? (The design reapplies relationships after every registration either way.)
2. Do dashboard relationships survive `.lvdash.json` export/import and bundle deploy? If not, the GA relationship feature falls back to `suggest` plus a documented Genie Code import step.
3. Token substitution in dashboard dataset SQL: does `dataset_catalog` work, or must the file be pre-rendered?
4. At most one semantic model per dashboard: met by design (D2 decided 2026-12-14: one dashboard per domain, cross-subdomain relationships in its one semantic model).
5. A published dashboard edited in the UI is overwritten by the next deploy (genie-build-waves backlog item 4: sessions cannot edit dashboard objects, so sessions only write files).
6. Do Genie Agents (not only Genie One) use UC relationships, Pages and wikis? Measured by the cross-view benchmark category (B24, B28).
7. Relationships to targets in another catalog when the catalog is the environment discriminator.
8. Staged rollouts: detect per workspace, never by release date.
9. No customer-managed keys for Pages and wikis, and Pages may replicate across regions: the sensitive-data lint is required (B25).

## B17. Platform checks spike

**Problem.** The feature set depends on platform behavior that the research docs list as unverified (open questions 1-3 and 9 above, plus API responses when a preview is off).

**Evidence.** "Open questions to test" in all three research docs ([aibi-dashboards](../../research/aibi-dashboards.md), [metric-view-joins-and-relationships](../../research/metric-view-joins-and-relationships.md), [uc-wikis-and-pages](../../research/uc-wikis-and-pages.md)); every doc is marked "not yet verified on platform".

**Change.** Add C-series checks to `docs/research/platform-pattern-checks.md` (same format as the existing checks) and record a go / no-go per feature: relationships across `CREATE OR REPLACE VIEW`; wikis across `CREATE OR REPLACE VIEW`; dashboard relationships in `.lvdash.json` through bundle deploy; `dataset_catalog` / `dataset_schema` substitution; API responses when Pages or wikis are disabled; `DESCRIBE TABLE EXTENDED ... AS JSON` relationship output; how a dashboard deployed in bundle development mode is named (for example the `[dev <user>]` prefix), permissioned and published (draft vs published, data access mode, run-as), and what the deploying user needs (warehouse `CAN USE`, `SELECT` / `USE` on the dev catalog and schema) to run its dataset queries (D5); whether the native Power BI / Tableau import output (generated metric views, dashboard, relationships) is accessible programmatically (API, exported files, or only through the Genie Code UI) and where it lands, which decides how B31 ingests it (D9); Genie sub-agents (B32): whether `GET /api/2.0/genie/spaces/{id}?include_serialized_space=true` or `/api/2.0/genie/agents/{id}` shows UI-attached subagents (and under which key, and whether it can be written back), whether a bundle redeploy of a parent agent removes UI-attached subagents, whether the per-agent data-source limit is 50 for API- and bundle-created agents (D14), and routing behavior including the 20-subagent-run cap per question.

**Files.** `docs/research/platform-pattern-checks.md`, `docs/research/*.md` (status updates), `docs/sessions/` (spike summary).

**Acceptance criteria.**
- [ ] Each open question has a recorded answer with evidence (statement or API response), and each feature has a go / no-go.
- [ ] L200-I to L200-L (B29) have no blocking unknowns.
- [ ] The BI import check records whether the import can be run or read without the UI, and the artifact formats and locations B31 reads.
- [ ] The sub-agent checks record the attach path (or its absence), redeploy behavior, the verified per-agent limit (50 or 30) and routing / run-cap observations, which unblock or keep blocked B32 `apply` and confirm `MAX_DATA_SOURCES`.
- [ ] The development-mode dashboard check records the deployed name, owner / run-as, publish state and permissions, and the minimum grants for the deploying user.

## B18. Feature flags and preview detection

**Problem.** There is no way to enable, disable or detect preview features per workspace; `pages_status` is the only switch.

**Evidence.** `schemas/sdk_config.schema.json` has no `features` key; preview availability differs by account and region and rolls out in stages ([uc-wikis-and-pages](../../research/uc-wikis-and-pages.md) "Feature gating", [metric-view-joins-and-relationships](../../research/metric-view-joins-and-relationships.md) "Compute gating").

**Change.** Add the `features` block ([above](#features-block-in-sdk_configjson)) to the schema and `config.py`; `setup_project.check_previews(ws, cfg)` with the probes listed above, writing `docs/previews/capabilities.json` and the inputs report; `local_mv_mode` resolution per D7 (default `suggest`, `off` for `regulated_domain: true` unless set explicitly); mode resolution per D4 (decided 2026-12-14): `default_mode` is `suggest` (never `off` by default), per-feature overrides win, and a feature set to `apply` whose probe fails drops to `suggest`, writes a warning to `docs/previews/capabilities.json` and the inputs report, and raises a normal-priority owner request; a failed probe never fails `check_prereqs`, the inputs wave or the build; guided notebook `enable_previews` widget plus per-feature overrides. Merge with B4 and B5, which change the same notebook and module.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/schemas/sdk_config.schema.json`, `config.py`, `setup_project.py`, new `previews.py`, `notebooks/init_ontology_project.ipynb`, `templates/run/plans/01_inputs_check.md`, `tests/test_config.py`, `tests/test_setup_project.py`, new `tests/test_previews.py`, `docs/usage.md`.

**Acceptance criteria.**
- [ ] A mocked "feature disabled" probe turns `apply` into `suggest` with a warning and an owner request, and the inputs-check gate still passes (no build failure).
- [ ] A config with no `previews` block resolves every preview feature to `suggest`, not `off`.
- [ ] Default widgets and a config without `features` give no config warnings and the GA defaults.
- [ ] `pages_status` still works as an alias.
- [ ] `local_mv_mode` accepts only `off`, `suggest`, `apply_extend` (default `suggest`); with `regulated_domain: true` and no explicit value it resolves to `off`; the old `local_metric_views` key is rejected with a message naming `local_mv_mode`.

## B19. Relationship model from EDA

**Problem.** Joins between metric views exist only as prose in measure comments, so neither dashboards nor UC relationships can be generated from them.

**Evidence.** The TPC-H profit metric view comment tells readers to combine views by Order Year "with an inner join on Order Year" (`examples/tpch/ontology-metric-views/metric_views/tpch_supply_chain/mv_tpch_supply_chain_profit.yml`); EDA already records verified join cardinalities in `docs/data_profiles/data_model_summary.md`; [metric-view-joins-and-relationships](../../research/metric-view-joins-and-relationships.md) implications 1-3.

**Change.** One relationship file per domain (D2 decided 2026-12-14): `relationships/<domain>.yml` covers every relationship between the domain's metric views, within and across subdomains (each entry records the source and target subdomain). `relationships.py`: load and validate it (names unique per schema; no measures, aggregates or windows in `on`; at most 1,024 characters; `using` 1-20 columns; cardinality enum; query-time-join eligibility refused when the source has `one_to_many` YAML joins); render, from that one file only (D3 decided 2026-12-14), both idempotent `DROP CONSTRAINT IF EXISTS` + `ADD` SQL and the dashboard relationship model, so the two outputs cannot drift. Skills: `ontology-deep-eda` emits relationship candidates; `ontology-mv-synthesis` adds the single-grain rule and the `rely` guard (only EDA-proven unique keys) and writes the relationship file.

**Files.** new `src/genie_ontology_modeled_knowledge_sdk/relationships.py`, `skills/ontology-deep-eda/SKILL.md`, `skills/ontology-mv-synthesis/SKILL.md`, `templates/run/plans/04_deep_eda.md`, `templates/run/plans/05_metric_view_synthesis.md`, new `tests/test_relationships.py` with fixtures, `examples/tpch/ontology-metric-views/relationships/tpch_supply_chain.yml`.

**Acceptance criteria.**
- [ ] Every bad fixture (duplicate name, measure in `on`, condition too long, bad cardinality, `one_to_many` source) is rejected; good fixtures pass.
- [ ] Relationship candidates from the native BI import seed (B31, D9) are accepted into the file only after the same validation, and each keeps a `source: bi_import` marker.
- [ ] The TPC-H relationship file validates with 0 errors and renders both SQL and the dashboard model.
- [ ] Rendering twice from the same file gives byte-identical SQL and dashboard model, and every relationship name appears in both outputs (test).
- [ ] The TPC-H file includes at least one cross-subdomain relationship (for example sales to procurement), and the validator rejects a relationship whose metric views are not in the domain.

## B20. Companion AI/BI dashboard generation

**Problem.** The SDK's only consumer surface is the Genie Agent; there is no governed dashboard over the same metric views.

**Evidence.** [aibi-dashboards](../../research/aibi-dashboards.md) implications 1-2 (SQL datasets over metric views with `MEASURE()` and parameters; DAB `dashboards` resource).

**Change.** `dashboard.py`: build exactly one `.lvdash.json` per domain (D2 decided 2026-12-14; never one per subdomain or per Genie Agent), covering the metric views of all the domain's subdomains, from the manifest (when a native BI import seed exists, B31 / D9, its tile layout, datasets and relationships inform the layout, but every dataset is regenerated over SDK metric views and every relationship comes from the shared relationship file), with SQL datasets over SDK metric views only, every measure wrapped in `MEASURE()`, dashboard parameters bound to metric view parameters, tokens instead of literal catalogs (rule MV004 reused), and a validator. The generated file carries no publish, data access mode or run-as settings (those are per-target bundle variables, D5) and no companion Genie configuration (D6). Local metric views (D7): generated only when `local_mv_mode` is `apply_extend`; each extends one SDK-generated UC metric view with dashboard-only fields or measures, adds no sources, joins or filters, uses `dash_`-prefixed measure names that the validator checks against every UC measure in the domain, is refused for parameterized UC metric views, and is written to `docs/recommendations/local_mv_backlog.md` for B27; in `suggest` the candidates go to `docs/previews/local_metric_views.md` only; in `off` nothing. Console script `gos-render-dashboards` (renders into `.rendered/`); new skill `ontology-dashboard`; run kit session 08b (wave 4) with plan `08b_dashboard_curation.md`; template dashboard file.

**Files.** new `src/genie_ontology_modeled_knowledge_sdk/dashboard.py`, `pyproject.toml` (console script), new `skills/ontology-dashboard/SKILL.md`, `skills.yaml`, `templates/ontology-genie-agents/dashboards/`, new `templates/run/plans/08b_dashboard_curation.md`, `templates/run/waves.json`, new `tests/test_dashboard.py`, `tests/test_run_kit.py`.

**Acceptance criteria.**
- [ ] The TPC-H dashboard file validates: every dataset references only SDK metric views, every measure is in `MEASURE()`, no literal catalog.
- [ ] Session 08b's `owned_paths` are disjoint from 07, 07b and 08 (run kit test), and the wave 4 gate check `dashboard_file` passes.
- [ ] With a BI import seed fixture, the generated dashboard follows the seed's tile layout while no dataset reads the seed's own metric views.
- [ ] TPC-H produces exactly one dashboard file for `tpch_supply_chain`, with datasets from every subdomain (sales, fulfillment, procurement).
- [ ] The dashboard file contains no publish, run-as or companion Genie settings (validator test).
- [ ] In `suggest` and `off` the dashboard file has no local metric views; in `apply_extend` the validator rejects a local metric view with a new source, join or filter, an unprefixed or colliding measure name, or a parameterized base view.

## B21. Dashboard deploy

**Problem.** The agent bundle (DAB 2, `ontology-genie-agents`) cannot deploy dashboards, and the dashboards must deploy together with the Genie Agents (D1, decided 2026-12-14: no third bundle).

**Evidence.** `templates/ontology-genie-agents/resources/` has only `genie_agents.yml`; [aibi-dashboards](../../research/aibi-dashboards.md) "DevOps" (DAB `resources.dashboards`).

**Change.** Add `resources.dashboards.<domain>` (`display_name`, `file_path`, `warehouse_id`, `dataset_catalog` / `dataset_schema` per B17) inside the existing agent bundle (DAB 2, `ontology-genie-agents`; D1 decided), with a `dashboard_permissions` complex grant variable; one `bundle deploy` of DAB 2 in run kit wave 5 (session 09, the single deployer) deploys the Genie Agents and the dashboards together, and no separate dashboard bundle or wave is added; per D5 (decided 2026-12-14) the run kit deploys in bundle development mode on the feature branch into the dev catalog and dev schema, so the developer is the run-as user and the dashboard is a draft; publishing, data access mode and run-as identity are per-target bundle variables (`dashboard_publish` default `false`, `dashboard_run_as`, `dashboard_data_access`), overridden only on promoted targets through the normal SDLC / CI-CD (for example a service principal); the SDK sets nothing beyond draft and never configures the published dashboard's companion Genie (D6); wave 5 `dashboard_probe` check (dashboard deployed and every dataset query executes); record the dashboard id in `docs/deployment/`.

**Files.** `templates/ontology-genie-agents/databricks.yml`, new `templates/ontology-genie-agents/resources/dashboards.yml`, `templates/run/plans/09_agent_deployment.md`, `templates/run/waves.json`, `src/genie_ontology_modeled_knowledge_sdk/setup_project.py` (overrides), `tests/test_template_agent_bundle.py`, `tests/test_run_kit.py`, `examples/tpch/ontology-genie-agents/`.

**Acceptance criteria.**
- [ ] `bundle validate --strict` passes for the template and TPC-H with a dashboard.
- [ ] In dev, every tile's dataset executes and `dashboard_probe` passes.
- [ ] One DAB 2 deploy in wave 5 creates both the Genie Agents and the dashboards; the run kit has no other dashboard deploy step and no third bundle (run kit test).
- [ ] In the dev target the dashboard deploys as a draft run as the developer; `dashboard_publish` defaults to `false` in every target and a per-target override is the only way to publish (template test).

## B22. Dashboard relationships (GA)

**Problem.** Questions that span several fact metric views need a join graph; today each view is analyzed on its own.

**Evidence.** Dashboard relationships are GA (2026-10-29) with metric views as nodes ([aibi-dashboards](../../research/aibi-dashboards.md) "Dashboard relationships"); B19 provides the relationship file.

**Change.** Render the domain dashboard's single semantic model only from the shared `relationships/<domain>.yml` (D3 decided 2026-12-14; no dashboard-only relationships are authored) into the dashboard file, including the cross-subdomain relationships (D2 decided 2026-12-14: one dashboard and one semantic model per domain; Many-to-One and One-to-Many only, single equality joins; others skipped and reported). If B17 shows relationships do not survive the file and deploy, fall back to `suggest`: write the model to `docs/dashboards/` with the Genie Code import step.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/dashboard.py`, `relationships.py`, `skills/ontology-dashboard/SKILL.md`, `tests/test_dashboard.py`.

**Acceptance criteria.**
- [ ] The deployed TPC-H dashboard's relationships match the relationship file (or the documented fallback is written), and a test fails if the dashboard file contains a relationship that is not in the relationship file.
- [ ] A filter on a shared dimension propagates across related metric view datasets, including datasets from different subdomains.

## B23. UC metric view relationships (Beta)

**Problem.** Genie Agents and BI tools cannot see the joins between metric views.

**Evidence.** Relationships between metric views are Beta (2026-10-30, DBR 19+): metadata-only `ALTER VIEW ... ADD CONSTRAINT ... RELATIONSHIP TO` ([metric-view-joins-and-relationships](../../research/metric-view-joins-and-relationships.md) section 3).

**Change.** Generate the UC relationships only from the shared `relationships/<domain>.yml` that also feeds the dashboard (D3 decided 2026-12-14). Always render `relationships/rendered/*.sql` and `docs/previews/mv_relationships.md` (suggest). In `apply`, the DAB 1 `register_relationships` task (`condition_task` on `enable_mv_relationships`) runs `DROP CONSTRAINT IF EXISTS` then `ADD` after every registration; the wave 3 `relationships` check verifies `INFORMATION_SCHEMA.TABLE_CONSTRAINTS`.

**Files.** `templates/ontology-metric-views/resources/register_metric_views.job.yml`, new `templates/ontology-metric-views/notebooks/register_relationships.ipynb`, `src/genie_ontology_modeled_knowledge_sdk/relationships.py`, `templates/run/plans/06_metric_view_registration.md`, `templates/run/waves.json`, `tests/test_template_mv_bundle.py`, `tests/test_run_kit.py`.

**Acceptance criteria.**
- [ ] `suggest`: the rendered SQL exists and validates, and no constraint is created.
- [ ] `apply` (preview-enabled workspace): the constraints are present after re-registration, and a second run makes 0 changes.
- [ ] The set of relationship names in `INFORMATION_SCHEMA.TABLE_CONSTRAINTS` (apply) or in the rendered SQL (suggest) equals the set in the deployed dashboard's semantic model and in the relationship file.

## B24. Query-time joins (Beta)

**Problem.** There is no guidance or test for SQL that joins metric views at query time.

**Evidence.** Query-time joins are Beta (DBR 19+), correct with `MEASURE()` but not with plain aggregates, and not allowed for sources with `one_to_many` joins ([metric-view-joins-and-relationships](../../research/metric-view-joins-and-relationships.md) section 2); build-1 report-simulation themes ([build-1 observations](../../build-1-observations.md) rows 30-33).

**Change.** Always write `docs/previews/query_time_joins.md` (example SQL per relationship, candidate benchmark questions); add a cross-metric-view benchmark category, scored separately; in `apply`, add query-time-join example SQL to the `.geniespace.json` (session 08).

**Files.** `skills/ontology-agent-curation/SKILL.md`, `skills/ontology-tuning/SKILL.md`, `src/genie_ontology_modeled_knowledge_sdk/benchmark.py` (category), `templates/run/plans/08_agent_curation.md`, `templates/run/plans/10_benchmark_authoring.md`, `tests/test_benchmark.py`.

**Acceptance criteria.**
- [ ] Cross-view questions are scored separately in the tuning report.
- [ ] No example SQL uses a metric view with `one_to_many` joins as a query-time-join input.

## B25. UC wikis (Beta)

**Problem.** Source tables and metric views are documented only through comments.

**Evidence.** Wikis are Beta (2026-11-06) with REST Get and Update (update creates) and support metric views; no customer-managed keys and a rule against sensitive data in wiki text ([uc-wikis-and-pages](../../research/uc-wikis-and-pages.md)).

**Change.** `wikis.py`: draft one wiki per source table and metric view (one-line description; body with grain, keys and caveats from EDA; sources = related Pages) into `docs/previews/wikis/<object>.md`; in `apply`, upsert as draft (publish opt-in) through the wikis API after checking `MANAGE`; keep `COMMENT ON`; a sensitive-data lint that blocks sample values and personal identifiers. Run kit session 07b (wave 4), plan `07b_wikis.md`.

**Files.** new `src/genie_ontology_modeled_knowledge_sdk/wikis.py`, new `templates/run/plans/07b_wikis.md`, `templates/run/waves.json`, `skills/ontology-deep-eda/SKILL.md` (wiki body inputs), new `tests/test_wikis.py`, `tests/test_run_kit.py`.

**Acceptance criteria.**
- [ ] Draft bodies are written for every source table and metric view.
- [ ] The `apply` upsert is idempotent (second run makes 0 changes).
- [ ] The lint blocks a fixture that contains identifiers.

## B26. Pages publish flag (Beta)

**Problem.** Pages are created as DRAFT, and drafts are available only in conversations with the page owner, so benchmarks run by other identities miss them.

**Evidence.** [uc-wikis-and-pages](../../research/uc-wikis-and-pages.md) implication 1; run kit plan 07 uses `status=DRAFT` unless `pages_status` says otherwise.

**Change.** Per D8 (decided 2026-12-14), SDK-created UC Pages are always created as DRAFT, and publishing happens only through the explicit `pages_publish` flag (`off | suggest | apply`, default `suggest` per D4). `off`: drafts only, nothing written about publishing. `suggest` (default): drafts plus `docs/previews/pages_publish.md` (pages to publish, grants needed) and an owner request. `apply`: publishes after checking `MANAGE PAGES` (or curator rights) on the target domain; in line with D5 it is meant for promoted targets at promotion through the normal SDLC / CI-CD, while the dev build on the feature branch produces drafts. A failed `MANAGE PAGES` check drops `apply` to `suggest` with a warning and an owner request, never a build failure (D4). Certification is listed as a curator suggestion and never applied. `pages_status` stays a back-compat alias.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/pages.py`, `setup_project.py`, `templates/run/plans/07_uc_pages.md`, `tests/test_pages.py`.

**Acceptance criteria.**
- [ ] With no `pages_publish` set, every SDK-created page is DRAFT and `docs/previews/pages_publish.md` exists (default `suggest`).
- [ ] `apply` publishes the domain's pages when `MANAGE PAGES` is held; without it, the run drops to `suggest` with a warning and an owner request and the build still passes.
- [ ] `off` creates drafts only and writes no publishing suggestion.
- [ ] No page is certified by the SDK.

## B27. Recommendations wave and local metric view suggestions

**Problem.** Preview suggestions are written by several sessions, with no consolidated view for the owner.

**Evidence.** Suggest mode in B22-B26 above; local metric views create no UC object ([aibi-dashboards](../../research/aibi-dashboards.md) "Limitations and caveats").

**Change.** Run kit wave 15, session 19, plan `19_preview_recommendations.md`: consolidate `docs/previews/` into `RECOMMENDATIONS.md` and `README.md`, raise one owner request per human item (including every feature that D4 dropped from `apply` to `suggest` after a failed probe, with the probe result and what to enable), and write the project `PROJECT_MEMORY.md` "Preview features" section. Own `docs/recommendations/local_mv_backlog.md` (D7): one row per local metric view created in `apply_extend` (base UC metric view, local fields and measures, why it is dashboard-only, promotion target into the UC metric view YAML), plus the `suggest` candidates from `docs/previews/local_metric_views.md`; each row becomes an owner request to promote it to the governed UC metric view. Gate check `preview_report`.

**Files.** new `docs/recommendations/local_mv_backlog.md` (project output), new `templates/run/plans/19_preview_recommendations.md`, `templates/run/waves.json`, `templates/run/INDEX.md`, `templates/run/PROJECT_MEMORY.md`, `tests/test_run_kit.py`.

**Acceptance criteria.**
- [ ] `preview_report` passes, and every suggestion maps to an owner request.
- [ ] `RECOMMENDATIONS.md` lists each downgraded feature (requested mode `apply`, effective mode `suggest`, probe result), and `preview_report` passes when downgrades exist (a downgrade is never a gate failure).
- [ ] No local metric view is created by session 19 itself.
- [ ] Every local metric view in the deployed dashboard has a row in `docs/recommendations/local_mv_backlog.md` (and `preview_report` fails if one is missing).

## B28. Dashboard and Genie agreement

**Problem.** The dashboard and the SDK's Genie Agent read the same metric views but could still return different KPI values.

**Evidence.** [aibi-dashboards](../../research/aibi-dashboards.md) implication 5; the build-1 report simulation scored 83.75%, mostly from missing metric view dimensions ([build-1 observations](../../build-1-observations.md) rows 30-35).

**Change.** Wave 14 (session 18) `kpi_agreement` check: for each KPI tile, run the tile's dataset query and ask the matching benchmark question of the SDK's own Genie Agent (never the published dashboard's auto-created companion Genie, D6), compare the values, and record mismatches as tuning inputs. Tiles that use local (`dash_`) measures are checked like every other tile; a mismatch on one is also linked to its `local_mv_backlog.md` row, since the SDK agent can only answer from the governed UC metric view. Runs against the draft dev dashboard (D5); no publishing is needed.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/benchmark.py`, `dashboard.py`, `templates/run/plans/13_report_simulation.md`, `templates/run/waves.json`, `tests/test_benchmark.py`.

**Acceptance criteria.**
- [ ] At least 95% of KPI tiles match the SDK Genie Agent's benchmark answer on TPC-H.
- [ ] Mismatches are listed with both values.

## B29. Design docs for the modeled knowledge feature set

**Problem.** The L100 and L200s do not describe the two tiers, the new waves or the new bundle resources.

**Evidence.** The L100 (v0.1-draft) lists waves 0-8 + 5.5 and two bundles only; the L200 "Open Questions" sections are placeholders.

**Change.** L100 v0.2: a "Feature tiers: GA standard vs preview" section; `features` in the inputs; dashboards in the bundles section; waves 5.2, 5.6, 7.5 and 8.5; decisions #8-#13 (from D1-D10 once confirmed). L100 itself is updated in this request (not before): decomposition table gains L200-M, waves list gains the Wave 6 router steps. New L200-M Genie Sub-agent Router (Wave 6 routers, Wave 7 grants, Wave 8 routing benchmarks; written 2026-12-14 as `docs/design/L200-M-genie-subagent-router.md`, kept in sync here). New L200-I Companion AI/BI Dashboard (7.5), L200-J Metric View Relationships & Query-Time Joins (5.2), L200-K UC Wikis (5.6), L200-L Preview Feature Gating & Recommendations (cross-cutting + 8.5). Updates to L200-C (context stage ingests the native BI import seed instead of its own BI extraction, B31), L200-D (relationship candidates, including BI-seed relationship candidates checked against EDA), L200-E (Wave 4 synthesis treats the native BI import as a seed: candidate metric views, dimensions, measures and relationships reviewed under single grain, MV lint and the shared relationship file; single grain, `rely` guard, `one_to_many` flag), L200-F (relationships task, Pages publish), L200-G (dashboard beside the agents; agent limit 30 -> 50 and split rule `min(max_metric_views_per_agent, 50)`; router agents and `related_agents` fallback, B32) and L200-H (agreement check, cross-view benchmarks). Diagrams 01-03 updated; new 06 (feature tiers and flags) and 07 (relationship source of truth) as Mermaid. README and `docs/usage.md`.

**Files.** `docs/design/L100-genie-ontology-modeled-knowledge-sdk.md`, new `docs/design/L200-I-*.md` to `docs/design/L200-L-*.md`, `docs/design/L200-D-*.md` to `docs/design/L200-H-*.md`, `docs/diagrams/mermaid/01_*.md` to `03_*.md`, new `docs/diagrams/mermaid/06_*.md` and `07_*.md`, `README.md`, `docs/usage.md`.

**Acceptance criteria.**
- [ ] Every new wave is in the L100 wave list and the L200 decomposition table.
- [ ] L200-I to L200-L use the standard L200 template (Parent, Wave, Scope, Dependencies, Open Questions, Testing Strategy, Deployment).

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

## B31. Native BI import as a Wave 4 seed

**Problem.** `dashboard_inputs` (Power BI / Tableau files) are handled only by the SDK's own extraction in the context stage (`ontology-context-extraction`, `bi-migration` hints). Databricks now has a native import that turns BI files into metric views and an AI/BI dashboard with relationships, and two competing extractions would produce two metric views for the same KPI.

**Evidence.** [aibi-dashboards](../../research/aibi-dashboards.md) "BI migration" and implication 4 (Genie Code "Import from Power BI / Tableau" builds a dashboard over metric views that mirror the source logic and creates dashboard relationships; `/importBI` turns `.twb`, `.twbx`, `.tds`, `.tdsx`, `.pbit`, `.tmdl` into a metric view only); D9 (decided 2026-12-14).

**Change.** Per D9, the SDK uses the native import as a seed and does not build its own BI extraction.
1. The native import is Genie Code UI-driven, so the SDK's role is to ingest what it produced, not to run it: the owner (or a session, if B17 finds a programmatic path) runs the import; the context stage (L100 wave 2, run kit session 03) reads the exported / imported artifacts (generated metric view definitions, dashboard `.lvdash.json`, relationships) from a configured location (proposed `sdk_config.json` key `bi_import_dirs`, Volume or workspace paths) and writes `docs/context/bi_import/<source>.md` plus `docs/context/bi_import/seed.yml` (candidate metric views, dimensions, measures and relationships, each with its source BI object).
2. Wave 4 synthesis (session 05) treats the seed as recommendations: every candidate goes through the SDK's own rules (single grain, MV001-MV007 lint, `rely` guard, parameterized tokens, no literal catalogs) and is merged into SDK metric view YAML or rejected with a reason in `docs/context/bi_import/seed_review.md`. Candidate relationships are written only into the shared `relationships/<domain>.yml` (D3) after validation; seed metric views are never registered as-is.
3. The companion dashboard (B20, session 08b) uses the seed's tile layout, datasets and relationships to inform its layout, but every dataset is regenerated over SDK metric views.
4. When `dashboard_inputs` are configured but no import output is found, the run writes `docs/previews/bi_import.md` (which files to import, the Genie Code steps, where to save the output) and raises a normal-priority owner request; the build does not fail.
5. The SDK never trusts the import blindly: import output is labelled as seed in every artifact, and the review file records each accept / modify / reject.

**Files.** `skills/ontology-context-extraction/SKILL.md` (replace own BI extraction with seed ingestion), `skills/ontology-mv-synthesis/SKILL.md` (seed review rules), `skills/ontology-dashboard/SKILL.md` (layout hints), `src/genie_ontology_modeled_knowledge_sdk/schemas/sdk_config.schema.json` and `config.py` (`bi_import_dirs`), new `src/genie_ontology_modeled_knowledge_sdk/bi_seed.py` (parse import artifacts into `seed.yml`), `templates/run/plans/03_supplemental_context.md`, `templates/run/plans/05_metric_view_synthesis.md`, new `tests/test_bi_seed.py` with fixtures.

**Acceptance criteria.**
- [ ] A fixture import output (metric view definition + `.lvdash.json` with relationships) produces `seed.yml` with every candidate traced to its BI object.
- [ ] Every seed candidate appears in `seed_review.md` as accepted, modified or rejected; no seed metric view is registered without passing the SDK lint and single-grain rules; seed relationships appear only through `relationships/<domain>.yml`.
- [ ] With `dashboard_inputs` set and no import output, `docs/previews/bi_import.md` and an owner request are written and the build passes.
- [ ] The context stage no longer runs its own BI-file extraction (skill test).

**Sequencing.** After B19 (needs the relationship file) and before B20 (the dashboard uses the seed layout).

## B32. Genie sub-agent routers and the 50-source agent limit

**Problem.** When a domain has more metric views than one Genie Agent can hold, `geniespace.plan_agents` splits it into subdomain agents that only point to each other through `related_agents` instructions, so users must know which agent to ask. There is also no single entry point across several domains. Separately, the SDK splits at `MAX_DATA_SOURCES = 30`, while the current Genie Agent docs give 50 tables, views or metric views per agent, so domains are split more than needed.

**Evidence.** [genie-sub-agents](../../research/genie-sub-agents.md) (Genie Agent subagents Beta, released 2026-12-02: the parent chooses subagents by title, description and per-subagent guidance and combines their answers in Agent mode; up to 50 subagents, 5 levels including the parent, 20 subagent runs per question, same workspace only; the parent cannot query subagent tables; UI-only attach in the public docs; not on the HIPAA / compliance pages; agents auto-created with dashboards cannot be subagents). `src/genie_ontology_modeled_knowledge_sdk/geniespace.py` (`MAX_DATA_SOURCES = 30`, `effective_max_per_agent`, `related_agents`), `config.py` (`AGENT_DATA_SOURCE_LIMIT = 30` warning), `docs/customer-path/sdk_config.example.json` (`max_metric_views_per_agent: 30`). Decisions D11-D15 (decided 2026-12-14).

**Change.**
1. **Agent limit 30 -> 50 (D14).** Keep one named constant, `geniespace.MAX_DATA_SOURCES = 50`, with a comment naming the source (current Genie Agent docs) and the B17 verification; `config.AGENT_DATA_SOURCE_LIMIT` follows it (single source, no second literal); the split stays `min(max_metric_views_per_agent, MAX_DATA_SOURCES)`; `config_warnings` warns above 50; `validate_space` allows 1-50 data sources; `max_metric_views_per_agent` default stays 50 (this supersedes B4 item 2, which moved the default to 30); `docs/customer-path/sdk_config.example.json` uses 50; L200-G wording via B29. If B17 finds the API or bundle limit is still 30, the constant goes back to 30 with no other change.
2. **`subagents_mode: off | suggest | apply`, default `suggest` (D4).** `regulated_domain: true` forces `off` (sub-agents are Beta and not on the HIPAA / compliance pages); a sensitive-data guard keeps PII and regulated values out of generated routing guidance and descriptions. `related_agents` pointer instructions stay as the fallback whenever sub-agents are off or not attached (D12).
3. **Domain router (Wave 6, D11).** When `plan_agents` returns more than one agent for a domain, also generate `<domain>_router_agent`: no tables, the domain description, and one guidance entry per subdomain agent built from subdomain metadata, metric view names, measures, synonyms and UC Pages terms, with "don't ask it about ..." lines from the sibling agents and a preference rule where they overlap.
4. **Cross-domain router (project level, D11).** A project-level step builds one parent over domain-level agents listed in a new config list (proposed key `subagents.cross_domain_agents`, agents in the same workspace). It counts nesting levels (parent = level 1, at most 5) and subagents per parent (at most 50) and refuses a plan that exceeds either; agents auto-created with dashboards are never listed.
5. **Relationships first (D13).** The router only routes and combines answers; cross-subdomain and cross-domain data questions are answered by metric view relationships (B19, B23) and the dashboard semantic model (B22). Router guidance sends join-style questions to the agent whose metric views carry the relationship.
6. **`suggest` (default).** Write the router definitions (`ontology-genie-agents/agents/<domain>_router_agent.geniespace.json` and the cross-domain parent), the per-subagent guidance, a manual attach checklist (UI steps, CAN EDIT on the parent, CAN VIEW on each subagent) and an owner request to `docs/previews/subagents.md`. Routers are written but not attached.
7. **`apply`.** Blocked until B17 finds a supported API, `serialized_space` / `genie_agents` field or bundle path to attach subagents; until then it falls back to `suggest` with a warning and an owner request (D4). Preflight in `setup_project.check_previews`: the admin preview "Subagents in Genie Agents" is on; the deploying identity has CAN EDIT on the parent and CAN VIEW on each child.
8. **Wave 7 grants.** The agent bundle grants CAN VIEW on every subagent to the same principals as its parent (otherwise users silently get partial answers), through the existing `agent_permissions` variables.
9. **Wave 8 routing benchmarks.** A routing category run on the parent in **Agent mode** (Chat mode ignores subagents): questions for exactly one subagent, questions that need two, and negative questions; routing failures are tracked separately from SQL failures; tuning order stays metric views first, then subagent titles, descriptions and guidance, and only then parent instructions.

**Files.** `src/genie_ontology_modeled_knowledge_sdk/geniespace.py` (`MAX_DATA_SOURCES`, router plans, `validate_space`), `config.py` (`AGENT_DATA_SOURCE_LIMIT`, warning), new `src/genie_ontology_modeled_knowledge_sdk/subagents.py` (router plans, guidance, nesting and count checks), `schemas/sdk_config.schema.json` (`subagents_mode`, `subagents.cross_domain_agents`), `setup_project.py` (preview and permission preflight), `previews.py`, `skills/ontology-agent-curation/SKILL.md`, `skills/ontology-tuning/SKILL.md`, `benchmark.py` (routing category, Agent mode), `templates/ontology-genie-agents/` (router agent file, grants), new `templates/run/plans/08c_router_curation.md`, new `templates/run/plans/20_cross_domain_router.md`, `templates/run/waves.json`, `docs/customer-path/sdk_config.example.json`, new `docs/design/L200-M-genie-subagent-router.md`, `tests/test_geniespace.py`, `tests/test_config.py`, new `tests/test_subagents.py`, `tests/test_run_kit.py`.

**Acceptance criteria.**
- [ ] `MAX_DATA_SOURCES` is 50 in exactly one place, `config.AGENT_DATA_SOURCE_LIMIT` reads it, a 50-view domain plans one agent, a 51-view domain splits, `validate_space` accepts 50 and rejects 51, and `config_warnings` warns only above 50 (tests).
- [ ] `docs/customer-path/sdk_config.example.json` uses 50 and validates with 0 errors.
- [ ] A split domain in `suggest` produces `<domain>_router_agent` with no tables and one guidance entry per subdomain agent, plus `docs/previews/subagents.md` with the attach checklist and an owner request; subdomain agents keep their `related_agents` pointers.
- [ ] `regulated_domain: true` resolves `subagents_mode` to `off`; the guard rejects guidance text containing a fixture identifier.
- [ ] `apply` falls back to `suggest` with a warning while no attach path is verified, and the build passes.
- [ ] A cross-domain plan that exceeds 5 levels or 50 subagents, or lists a dashboard-created agent, is refused with a clear error.
- [ ] Every subagent gets CAN VIEW for the parent's principals (template test).
- [ ] The routing benchmark category runs in Agent mode and reports routing failures separately from SQL failures.

**Sequencing.** After the B17 spike (limit and attach-path answers), B18 (flags, preflight) and B23 (relationships first); before B29.

## Decisions (D1-D15)

**All decisions D1-D15 are Decided (user, 2026-12-14).** D1-D10 cover the modeled knowledge feature set (B17-B31); D11-D15 cover Genie sub-agents (B32).

| # | Question | Options | Recommended | Status |
|---|---|---|---|---|
| D1 | Which bundle deploys the companion dashboard? | (a) extend DAB 2 `ontology-genie-agents`; (b) a new DAB 3 | **Chosen: (a).** Extend the existing agent bundle so AI/BI dashboards and Genie Agents deploy together in one wave; no third bundle | Decided (user, 2026-12-14) |
| D2 | Dashboard grain | (a) one per domain; (b) one per Genie Agent / subdomain | **Chosen: (a).** One AI/BI dashboard per domain; cross-subdomain relationships are modeled into that dashboard's single semantic model, so the domain relationship file covers relationships across subdomains and the one-semantic-model-per-dashboard limit is met by design | Decided (user, 2026-12-14) |
| D3 | Relationship source of truth | (a) one `relationships/<domain>.yml` rendering to the dashboard (GA) and UC (Beta); (b) dashboard-only relationships | **Chosen: (a).** One shared relationship file per domain is the single source of truth; it feeds both the dashboard relationships (GA, applied) and the UC `ALTER VIEW` metric view relationships (Beta, suggested or applied), so the two cannot drift apart | Decided (user, 2026-12-14) |
| D4 | Preview default mode, and `apply` when the probe fails | default `suggest` or `off`; on probe failure fall back to `suggest` with a warning, or fail the build | **Chosen.** Preview (Beta / Public Preview) features default to `suggest` (not `off`); when a feature is set to `apply` but the preview detection check fails, the build drops that feature to `suggest`, warns, and raises an owner request instead of failing | Decided (user, 2026-12-14) |
| D5 | Dashboard publish state | (a) draft by default; (b) published (viewer data access mode and run-as identity to choose) | **Chosen: (a), with per-target overrides.** Dashboards are built on a feature branch and deployed through bundle development mode into a dev catalog and dev schema, so the developer is the run-as user and dashboards deploy as drafts. Publishing, data access mode and run-as identity are per-target bundle variables applied at promotion through the normal SDLC / CI-CD (for example a service principal on promoted targets). The SDK has no default beyond draft: the publish setting defaults to `false` and can be overridden per target | Decided (user, 2026-12-14) |
| D6 | Companion Genie on published dashboards | keep, or turn off (it duplicates the SDK's Genie Agent) | **Chosen: ignore it.** The SDK does not rely on or configure the auto-created companion Genie Agent of a published dashboard; the SDK's own Genie Agent is the one that matters (benchmarks, tuning, KPI agreement) | Decided (user, 2026-12-14) |
| D7 | Local metric views | (a) suggest-only permanently; (b) allow `apply`; (c) `local_mv_mode`: `off \| suggest \| apply_extend` | **Chosen: (c)**, replacing the earlier suggest-only recommendation. Default `suggest`. `apply_extend` may only create local metric views that extend an SDK-generated UC metric view with dashboard-only fields or measures (no new sources, joins or filters); local measure names carry a prefix (for example `dash_`) and must not collide with any UC measure in the domain; every one is logged to the promotion backlog `docs/recommendations/local_mv_backlog.md` (B27); it is `off` in regulated domains unless explicitly enabled; and it is not available on parameterized UC metric views (they cannot be extended locally). Rationale: Genie Agents cannot use local metric views, Genie One may learn from them at lower authority than governed assets, and local metric views went GA on 2026-08-20 | Decided (user, 2026-12-14) |
| D8 | Pages default status | (a) keep DRAFT, publish through `pages_publish`; (b) publish by default | **Chosen: (a).** SDK-created UC Pages default to DRAFT; publishing happens only through the explicit `pages_publish` flag (`off \| suggest \| apply`, default `suggest` per D4). Consistent with D5: the dev build produces drafts, and publishing happens at promotion and needs `MANAGE PAGES` on the target domain | Decided (user, 2026-12-14) |
| D9 | Power BI / Tableau dashboard inputs | (a) native import as a seed, normalized to SDK YAML; (b) SDK extraction, native import only for the dashboard; (c) defer | **Chosen: (a), as a Wave 4 seed.** Use the native Power BI / Tableau import (Genie Code "Import BI files", `dashboards/manage/import-bi`) as a seed: the SDK ingests its output, uses it to recommend metric views (candidate metric views, dimensions, measures and relationships found in the BI file) for Wave 4 synthesis and to inform the companion dashboard (tile layout, datasets, relationships), instead of building its own extraction. Everything the import produces stays a recommendation that goes through the SDK's own validation (single grain, MV lint rules, shared relationship file per domain per D3); the SDK never trusts it blindly. Owned by B31 | Decided (user, 2026-12-14) |
| D10 | Where the feature set lands | (a) build 2 as B17-B29, behind B1 / B14; (b) a separate build 3 | **Chosen: (a).** Fold the modeled knowledge feature set (B17-B29, plus B30 and B31) into build 2 on branch `mg-genie-ontology-build-2-plan`, sequenced behind the B1 / B14 / B16 hardening and the B17 platform-checks spike; one build branch and one PR (like build 1); no separate build 3 | Decided (user, 2026-12-14) |
| D11 | Sub-agent router scope | (a) per-domain router only; (b) cross-domain router only; (c) both | **Chosen: (c).** Both a per-domain router over split subdomain agents and a project-level router across several domains (parent over domain-level agents), within the 5-level nesting and 50-subagent limits, same workspace only. B32 | Decided (user, 2026-12-14) |
| D12 | Fallback when sub-agents are off | (a) keep `related_agents` pointer instructions; (b) drop them | **Chosen: (a).** `related_agents` pointers stay as the fallback whenever sub-agents are off or not attached. B32 | Decided (user, 2026-12-14) |
| D13 | Sub-agents vs. relationships | (a) relationships first, sub-agents add routing; (b) sub-agents replace relationships | **Chosen: (a).** Complementary, relationships first: the parent cannot join across subagents, so cross-subdomain and cross-domain data questions are answered by metric view relationships (B19, B23) and the dashboard semantic model (B22); sub-agents add routing. B32 | Decided (user, 2026-12-14) |
| D14 | Per-agent data-source limit | (a) keep 30; (b) raise to 50 per the current Genie Agent docs | **Chosen: (b).** `MAX_DATA_SOURCES` 30 -> 50 as one named constant, verified by B17 for API- and bundle-created agents (revert to 30 if the spike finds the lower limit). B32 | Decided (user, 2026-12-14) |
| D15 | Where the sub-agent work is documented | (a) inside B21 / B23; (b) new request plus a new L200 | **Chosen: (b).** New request B32 and new design doc L200-M (`docs/design/L200-M-genie-subagent-router.md`). B32, B29 | Decided (user, 2026-12-14) |

### Open items before planning

Only items that are still unresolved:

1. **B17 spike questions** (answered by the spike, step 1): relationships and wikis across `CREATE OR REPLACE VIEW`; dashboard relationships through `.lvdash.json` export/import and bundle deploy; `dataset_catalog` / `dataset_schema` substitution in dashboard SQL; API responses when Pages or wikis are disabled; `DESCRIBE TABLE EXTENDED ... AS JSON` relationship output; naming, permissions, publish state and required grants of a dashboard deployed in bundle development mode; whether the native Power BI / Tableau import output is accessible programmatically and where it lands; whether API / export shows subagents, whether a bundle redeploy removes UI-attached subagents, the real per-agent limit (50) for API- and bundle-created agents, and routing behavior with the 20-run cap (B32).
2. **Proposed names not yet confirmed by the owner:** the `sdk_config.json` key `regulated_domain` (D7); the per-target bundle variables `dashboard_publish`, `dashboard_run_as`, `dashboard_data_access` (D5); the `sdk_config.json` key `bi_import_dirs` (B31); the router agent name `<domain>_router_agent` and the config key `subagents.cross_domain_agents` (B32).
3. **Stale research doc status:** `docs/research/aibi-dashboards.md` lists local metric views as Public Preview (2026-04-09); per D7 they are GA since 2026-08-20. Update the status table before planning.

## Sequencing

Build order for build 2 (D10 decided 2026-12-14): one build branch `mg-genie-ontology-build-2-plan` and one PR, with the modeled knowledge feature set (B17-B29, B31) and Genie sub-agents (B32) behind the B1 / B14 / B16 hardening and the B17 spike. Requests in the same step can run as parallel sessions only if their owned files are disjoint. B2-B13 and B15 are placed into steps when Genie Code synthesizes `waves.json`.

| Step | Requests | Why here |
|---|---|---|
| 1 | B1, B14, B16, B17 (spike), B30 | Release and versioning hygiene, plus the platform answers every later request depends on. B30 has no dependencies and must land before any build-2 run that loops over metric views on a customer workspace, so the next release includes it |
| 2 | B18, B19 | Config, flags and probes (`config.py`, `setup_project.py`, `previews.py`; merged with B4, B5) in parallel with the relationship model (`relationships.py`, EDA and synthesis skills) |
| 2b | B31 | Native BI import as a Wave 4 seed (D9): after B19 (seed relationships go into the relationship file) and before B20 (the dashboard uses the seed layout) |
| 3 | B20, B23, B25, B26 | In parallel, disjoint files: dashboard generation, UC relationships task, wikis, Pages publish flag |
| 3b | B32 | Genie sub-agent routers and the 30 -> 50 limit: after the B17 spike (limit and attach path), B18 (flags, preflight) and B23 (relationships first, D13); touches `geniespace.py`, `subagents.py`, the curation skill and router plans, disjoint from step 3 |
| 4 | B21, B22 | Together: one DAB 2 deploy wave for the dashboard and its relationships |
| 5 | B24, B28 | Query-time joins and the KPI agreement check need deployed agents and dashboards |
| 6 | B27, then the customer-path run | The recommendations wave; then a TPC-H plus second-domain customer-path run with previews off, then on in a preview-enabled workspace |
| 7 | B29 | Design docs reflect what was built and the confirmed decisions |

## Fixed during build 1

These interventions were fixed in the SDK during the P1-6 run, with a regression test that fails on the old template. Build 2 keeps the tests; nothing else to do.

| # | Row | Fix | SDK commit |
|---|---|---|---|
| F1 | 11 | Run kit waves 2-3 validate only the metric-views bundle (agent files are written in wave 4) | `39020cf` |
| F2 | 14 | Templates name bundles `{{project_name}}-ontology-*`, so projects never share bundle state | `cc19637` |
| F3 | 15 | Wave 13 `asymptote` check passes with an owner-committed `docs/tuning/owner_acceptance.md` when tuning is exhausted | `6313597` |
| F4 | 2 (B2) | `sdk_release` job keeps every version under `releases/<version>/`; templates default `sdk_wheel_subpath` to it; 0.1.1 rebuilt from `4e7c635` | 0.1.2 release commit |
