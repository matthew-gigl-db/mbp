# Session Summaries — genie-build-waves

## 2026-12-15

| Session | Summary |
|---|---|
| [build-efficiency-p2-p4-p8](2026-12-15_build-efficiency-p2-p4-p8.md) | Decisions recorded for the Build 2 efficiency proposals (P7 deferred, rest adopted). P2: setup warns when a session owns the subject of a test (by test name) that no session in its wave owns (`test_roots`); name matching chosen after import matching gave 58 warnings on the real repo. P4: monitor section 0 (push check at start, effective level, new session after credential rotation, owner-push mode). P8: dedicated build Git folder guidance. 238 pass. |

## 2026-11-25

| Session | Summary |
|---|---|
| [backlog-build-verdict-repair-guide](2026-11-25_backlog-build-verdict-repair-guide.md) | Backlog items 12 (no build-level verdict across runs: build ledger + `BUILD_COMPLETE` line) and 13 (repair guide still says a `w<w>_sessions` repair reruns a failed session; split into fresh run vs repair). |
| [monitor-slack-escalation](2026-11-25_monitor-slack-escalation.md) | Draft: optional Slack escalation inputs for the monitor (channel/thread, owner Slack user id, `native_sync` or bounded `poll`); only the owner's Slack user can answer; Slack answers cannot widen authority. Needs the Devin Slack integration or MCP first. |
| [branch-and-approval-checks](2026-11-25_branch-and-approval-checks.md) | Setup pulls the manifest's top-level `branch` (job default as fallback); `validate_manifest` warns without it and rejects main/master; setup warns when a deploying session runs a job or deploys a subfolder bundle without a matching approval (manifest and plan text). Backlog: item 7 adopt, new items 10 (owner decisions in Git) and 11 (machine-checked wave preconditions). |
| [monitor-owner-fixes](2026-11-25_monitor-owner-fixes.md) | Monitor skill: level 4 starts a fresh run from `w<w>_sync` without asking when the owner reports a fix outside Git (gitignored file, workspace setting, grant); "goal over mechanism" rule for owner answers whose named repair would not reach their stated goal. |

## 2026-11-15

| Session | Summary |
|---|---|
| [tiered-authorizations](2026-11-16_tiered-authorizations.md) | Tiered approvals rendered into each session's prompt (tier 1 implied, tier 2 owner, tier 3 monitor grants within policy, tier 4 never); verdict `PARAMETER_OVERRIDE`; no memory writes; SQL `:param` planner note. |
| [setup-helper-notebook](2026-11-15_setup-helper-notebook.md) | Generic `scripts/setup_helper` notebook (widgets + vars file): validate manifest with the real validator, print deploy commands, find jobs from bundle state, run setup and show its result. README: run `deploy_instance.py` in the web terminal. |
| [framework-backlog](2026-11-15_framework-backlog.md) | Agentic Trading build 4 request rewritten as a generic backlog (`docs/plans/2026-11-15_framework-backlog.md`): 5 open, 3 partly done, 1 documented; proposed adopt / defer / drop each. Applied items 1, 2, 3, 5 (planner rules, unattended-operations list, one `requests` schema in runner and integrator). |
| [monitor-fresh-run-for-session-fixes](2026-11-15_monitor-fresh-run-for-session-fixes.md) | B1: level 4 monitor starts a fresh run (not a repair) when its fix is in the failed session's files. B2: `files` scope belongs in the OAuth secret. Design note for making failed session iterations fail. |
| [agent-handoff-notifications-spike](2026-11-15_agent-handoff-notifications-spike.md) | Research only: channels for owner notifications and agent-to-agent handoff (job notifications, GitHub issues as bot + Mobile push, reply forwarder, Genie One MCP responder, folder handoff). No code changes. |

## 2026-11-12

| Session | Summary |
|---|---|
| [monitor-level-4-and-lessons](2026-11-12_monitor-level-4-and-lessons.md) | Monitor skill level 4 "act for the owner" (`max_repairs` 3, 2 attempts per failure, stop conditions, first run and one fresh run allowed). Lessons from the first external-monitor test folded into the monitor requirements, repair prompt, planner skill and README. 173 pass. |

## 2026-11-09

| Session | Summary |
|---|---|
| [monitor-principal-grants](2026-11-09_monitor-principal-grants.md) | New `monitor_principal` variable: setup grants it least privilege to read the UC monitor skill (USE CATALOG, USE SCHEMA, READ VOLUME on the skill only, skipping held grants, never raising). Build job grant declared in the bundle (`monitor_job_level`, default `CAN_VIEW`; the bundle owns the job ACL, clearing revokes). 173 pass. |
| [build-monitor-skill](2026-11-09_build-monitor-skill.md) | New generic `genie-build-monitor` skill (CLI + Git only): report, repair per a level 1-3 decision table, fix and repair via `w<wave>_sync`, code review after `BUILD_PASSED`. Setup publishes it to UC as `genie_build_monitor` (`monitor_skill_id` variable). Field names and CLI flags checked against the code and CLI v1.23.0. |
| [branch-sync-task](2026-11-09_branch-sync-task.md) | New `w<wave>_sync` -> `w<wave>_synced` tasks at the start of each git/hybrid wave pull the build branch into the Git folder (Repos API, never raises, `workflow.sync_branch` to opt out), so a fix pushed from another clone reaches a repair from `w<wave>_sync`. `build_verdict` fails on a failed sync. Monitor requirements gain an optional level 3. 167 pass. |

## 2026-11-08

| Session | Summary |
|---|---|
| [verdict-warning-generic-docs](2026-11-08_verdict-warning-generic-docs.md) | `build_verdict` ends `BUILD_WARNING` (run succeeds) when no gate was checked, e.g. every wave disabled. Project names and real IDs removed from plans, design doc, skills, tests and comments (session summaries keep them). Planner skill and follow-up/repair prompts now cover `continuation_passes`, disabled waves and the warning. 138 pass. |

## 2026-11-07

| Session | Summary |
|---|---|
| [verdict-skips-disabled-waves](2026-11-07_verdict-skips-disabled-waves.md) | `build_verdict` ignores gate tasks that end `DISABLED` (waves disabled in the job after an earlier run) like `EXCLUDED`, and lists them as skipped in the message. AgenticTrading run C went from 9 failed gates (5-0..5-7 disabled + 5-10) to 1 (5-10). New test; 137 pass. No redeploy needed. |

## 2026-10-26

| Session | Summary |
|---|---|
| [probe-helpers-skill-doc](2026-10-26_probe-helpers-skill-doc.md) | Session runner `SKILL.md` now states that `probe_client` returns `(client, identity_label)` and `run_app_probes` returns `(results, problems)`, shows both unpacked as the gate does, and says to catch `probe_client`'s `ValueError` (missing `probe_auth` / secret) as `blocked`. Doc-only; raised twice by sGt build 4 session 36. README needs no change. |
| [instance-state-isolation](2026-10-26_instance-state-isolation.md) | A `-smoke` deploy took over the sGt jobs through the CLI's shared local state cache (`instance_suffix` isolates remote state only); sGt build job restored. New `instance_guard.py` ownership checks, `scripts/deploy_instance.py` (cache aside, check, deploy, check), setup guard (`INSTANCE_GUARD_FAILED`, `force=true`), README rewrite. Bug reproduced and fix verified on throwaway `-iso-a` / `-iso-b`; 83 tests pass. |
| [visible-failures](2026-10-26_visible-failures.md) | Failed waves and sessions made visible: final `build_verdict` task (`ALL_DONE`, depends on every gate) fails the run with `BUILD_FAILED` (the gate never raises, so the Exclusion cascade stays); gate names step-limited / incomplete sessions with conversation id from the Jobs API; runner `progress` at milestones; wave `required_checks`; Genie space freshness passes when content matches the bundle source (`source_file` / `resource_key`), probes still run. New `gate_helpers.py`, `build_verdict.ipynb`; 65 tests pass. Needs setup rerun after merge. |

## 2026-10-25

| Session | Summary |
|---|---|
| [inherited-files-gate](2026-10-25_inherited-files-gate.md) | Gate and integrator credit files a rerun converge session inherits from its earlier run's status file (`session_status.py`): `files_changed` = inherited + union of attempts, inherited files must be owned; recorded as `kind: "inherited"` carryover and committed with the session. 9 new tests (41 pass); verified on AgenticTrading 35a. |

## 2026-10-24

| Session | Summary |
|---|---|
| [jobs-api-2-2-archived-waves](2026-10-24_jobs-api-2-2-archived-waves.md) | All Jobs calls on API 2.2 with full `next_page_token` paging (`jobs_api.py`), so jobs with more than 100 tasks reset safely. Wave-level `"archived": true` + `build` label (`waves_manifest.py`): validated, no tasks, archived dependencies satisfied, `<build>-<n>` wave ids with backtick-escaped gate_check references. Skills, gate, docs and 32 unit tests updated. |

## 2026-10-23

| Session | Summary |
|---|---|
| [planning-guidance](2026-10-23_planning-guidance.md) | Batch C from consumer feedback: planner now enforces one runtime_targets entry per converge session with attempt-budget guidance; migrations tip requires convergence after schema-touching edit waves; integrator checks branch exists on remote before first wave; retarget-after-merge docs in repair prompt and README. |
| [session-resilience](2026-10-23_session-resilience.md) | Batch B from consumer feedback: setup notebook now updates job parameter defaults during jobs/reset (repair_run no longer falls back to wrong values); repair prompt and README add job_parameters; runner writes provisional in_progress status file before work starts; integrator credits files to incomplete sessions instead of flagging them as strays. |
| [gate-accuracy-improvements](2026-10-23_gate-accuracy-improvements.md) | Batch A from consumer feedback: dropped ELIFECYCLE from DEFAULT_ERROR_PATTERNS, added DEFAULT_IGNORE_PATTERNS for redeploy SIGTERM/ELIFECYCLE noise, tagged error samples with match reason (severity vs pattern), added JSON level error pattern for AppKit logs. Updated runner skill, manifest schema, converge example. |
| [generic-prompt-examples](2026-10-23_generic-prompt-examples.md) | Removed project-specific `agenticTrading-follow-up-build.md`. Added three generic copy-paste prompt templates in `docs/prompts/`: `new-project.md` (initial build planning), `follow-up-build.md` (convergence waves after completed build), `repair-failed-wave.md` (re-starting from a failed wave with `repair_run` and fresh-run fallback). Updated README with a "Prompt examples" section linking to all three. |

## 2026-10-22

| Session | Summary |
|---|---|
| [runtime-gate-phases-4-7](2026-10-22_runtime-gate-phases-4-7.md) | Phases 5, 4, 6, 7. Live job runs showed Apps reject a job's own credential (302 even with `CAN_MANAGE`), so `probe_auth` is now required; the smoke checks Genie `CAN_EDIT`. Genie `probe_questions` (pass = SQL generated and ran, `warn` by default). Pipeline `max_failed_records` / `max_dropped_records` from the UC event log table or the API. New `table` target (columns, rows, freshness by type). Open: an accepted SP request needs a `CAN_USE` grant or a fresh secret. |
| [genie-space-static-checks](2026-10-22_genie-space-static-checks.md) | Phase 3: `genie_space` runtime target. Gate checks `update_time` (raw API; SDK model lacks it), warehouse, tables / metric views, stale `column_configs` (found in 2 of 10 real spaces), example SQL `EXPLAIN`. Name lookup must match exactly one space. |
| [app-probes-min-traces](2026-10-22_app-probes-min-traces.md) | Phase 2 of runtime target extensions: authenticated app `probes` (HTTP / MCP `initialize`) and `min_traces` (SERVER spans by default, because idle apps emit CLIENT export spans) in the gate notebook; shared `app_probes.py`; new smoke task `app_probe_check` proves app auth from a job (job-identity fallback later removed: Apps reject it; see runtime-gate-phases-4-7). |
| [dashboard-target-validate-bundles](2026-10-22_dashboard-target-validate-bundles.md) | Phase 1 of runtime target extensions: `dashboard` runtime target (published in this run, every dataset passes `EXPLAIN` or `LIMIT 1` with `execute_datasets`; `EXPLAIN` errors come back as SUCCEEDED rows, so the plan text is inspected) and wave `validate_bundles` (integrator validates each bundle, gate notebook checks coverage). Phases 2–4 (app probes, `genie_space`, probe questions in `warn` mode) recorded in `docs/design/runtime-target-extensions.md`. |
| [pitch-document-polish](2026-10-22_pitch-document-polish.md) | Rebuilt hero animation as Genie Code → Lakeflow Job → Genie Code three-act narrative. Replaced columnar job view with animated Gantt-style run timeline (bars fill left-to-right, parallel iterations, attempt counting, soak window). Fixed dark-mode product logos via `<picture>` + white lockup variants. Scoped `.bp-list > li` so nested bullets no longer get numbered circles. Made deploy steps 4–5 actionable with real CLI commands. Fixed `-p` → `--params` smoke-test flag in pitch and README. |

## 2026-10-21

| Session | Summary |
|---|---|
| [retries-carryover-repair](2026-10-21_retries-carryover-repair.md) | Automatic `max_retries` on Genie Code tasks for transient `INTERNAL_ERROR: start_agent_run` (manifest `task_retries`). Integrator classifies files left by earlier runs as `carryover_files` instead of strays (summaries committed, code left for its owner, unclaimed code fails the last wave). README repair guidance with `rerun_dependent_tasks`. Converge sessions re-check the branch before each deploy. |
| [converge-mode-runtime-gate](2026-10-21_converge-mode-runtime-gate.md) | Follow-up builds: sequential `converge` sessions (deploy, read OTel logs, fix, redeploy) plus a deterministic `runtime_gate` in the gate notebook, so a passing stable build is part of the pass criteria. Manifest validation (single-writer deploys), per-task timeouts, capability probe, automation leak fix, `instance_suffix` for one deployment per project. |
| [param-placeholder-fix](2026-10-21_param-placeholder-fix.md) | Root cause: automation `user_prompt` must contain `{{param}}` placeholders for Genie Code runtime substitution. Without them, agents never see resolved parameter values. Also: nonce-based smoke test for verifying the full `{{input.*}}` → `parameters` → `{{param}}` chain. |
| [if-else-cascade-and-deploy-pattern](2026-10-21_if-else-cascade-and-deploy-pattern.md) | Replaced raise-on-failure with If/else condition tasks for zero-compute cascade. Researched all six `run_if` options. Added `outcome: "true"` for condition task dependencies. Adopted `--var` deploy pattern. Enriched `for_each` inputs with session titles. |

## Commit History (branch `mg-genie-build-waves-init`)

| # | Commit | Description |
|---|---|---|
| 1 | `775a7ab` | Initial bundle: 16 files, full architecture |
| 2 | `8a23ef7` | Schema auto-creation, SDK skill publish, automation API fixes |
| 3 | `7225bb7` | `genie_task.context` → `parameters` (Jobs API field name) |
| 4 | `25aa240` | If/else gate checks for zero-compute cascade |
| 5 | `973ed14` | Add `outcome` to If/else condition task dependency |
| 6 | (refactor) | `--var` flags instead of editing `databricks.yml` |
| 7 | (fix) | Restore example placeholders in target variables |
| 8 | (feat) | Session titles in `for_each` inputs and task descriptions |
| 9 | (feat) | Nonce-based smoke test for parameter resolution |
| 10 | (fix) | `{{param}}` placeholders in automation prompts — the real root cause |
| 11 | `7df5ade` | Lava glow on hover for hero CTA buttons |
| 12 | `7836ab9` | Lava text-shadow glow on ghost button hover |
| 13 | `12459a3` | Lava glow on hover for hero product strip logos |
| 14 | `cf23dcb` | Replace static hero wave diagram with animated Genie Code session |
| 15 | `eedc294` | Hero animation: Genie Code → Lakeflow Job → Genie Code narrative |
| 16 | `efc0ae2` | Lakeflow Job run view becomes animated run timeline |
| 17 | `b20fa0d` | White product lockups in dark mode for Why Genie Code cards |
| 18 | `9f21771` | Nested bullets in Best Practices no longer get numbered circles |
| 19 | `8fc83dc` | Deploy steps 4-5 actionable; fix `-p` → `--params` smoke-test flag |
