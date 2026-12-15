# Build efficiency proposals from a consumer build

**Status:** decided 2026-12-15 (owner confirmed the proposed decisions; see Decisions). P2, P4 and P8 done on branch `mg-genie-build-waves-efficiency-p2-p4-p8`; the rest are scheduled in the order below.
**Date:** 2026-12-13
**Source:** a consumer project's second build (3 runnable waves, 6 sessions, level 4 external monitor). Wave 2-1 needed three runs, two fresh runs and two owner or monitor pushes before it passed; waves 2-2 and 2-4 then ran without intervention.
**Related:** `2026-11-15_framework-backlog.md` (items 7, 10, 11, 12), `2026-11-15_failing-session-iterations-design.md`, `src/skills/genie-build-monitor/SKILL.md`, `docs/prompts/repair-failed-wave.md`, `src/notebooks/waves_manifest.py`.

## What happened

| Run | Wave 2-1 result | Cause | Fix |
|---|---|---|---|
| 1 | Sessions A, B pass; session C `blocked` | Session C bumped the manifest schema version; the unit test that pins the version was in no session's `owned_paths` | Owner pushed the test update |
| 2 (fresh) | A, B re-ran and passed again; C `blocked` | The tests run in place in the build Git folder and read a gitignored bundle cache (`<bundle>/.databricks/`) left there by an interactive `bundle validate` | Monitor pushed a test filter, after a new monitor session (see P4) |
| 3 (fresh) | Pass | | |

Every problem was reported precisely: the gate and session status named the file, the cause and the exact fix each time. The cost was in the mechanics around those reports: a blocked session could not be re-run by a repair, so each fix needed a fresh run that also re-ran the two sessions that had already passed, and each restart of the external monitor needed a hand-written brief.

## Summary

| # | Proposal | Relation to backlog | Proposed | Effort |
|---|---|---|---|---|
| P1 | Blocked on an unowned file must be re-runnable by a repair | Amends item 7 and the design note | **Adopt** (with item 7) | Medium |
| P2 | Validator warns when a session owns source but not its tests | New | **Adopt** | Small |
| P3 | Run tests in a clean copy, and a build-root hygiene check | New | **Adopt** | Small to medium |
| P4 | Monitor credentials: preflight push check and "restart after rotation" rule | New (monitor docs) | **Adopt** (docs) | Small |
| P5 | Monitor hand-off file | Extends item 12 (build ledger) | Adopt (with item 12) | Medium |
| P6 | `protected_resources` and `blackout_windows` in the manifest | New; complements item 11 | Adopt | Medium |
| P7 | Blocked sessions park their work on a side branch | Related to item 10 | Defer (after P1) | Medium |
| P8 | Dedicated build Git folder per instance | New (README / planner guidance) | **Adopt** (docs) | Small |

Suggested order: P2, P4, P8 (docs and a validator warning, no job-graph change), then P3, then P1 with backlog item 7, then P5 with item 12, P6, P7.

## Decisions (2026-12-15)

The owner confirmed every proposed decision.

| # | Decision | State |
|---|---|---|
| P1 | Adopt, with backlog item 7 | Open; next framework build that changes the job graph (test on a scratch instance) |
| P2 | Adopt | **Done** (branch above): `waves_manifest.unowned_test_warnings`, setup "Validate manifest" cell, manifest `test_roots`, planner rule, `tests/test_unowned_tests.py`. Matches tests **by name** (`test_schema.py` for an owned `schema.py` or `schema/` folder), not by import: on the Build 2 repo, import matching gave 58 warnings and missed `tests/unit/test_schema.py`; name matching gives 4 (one per session), including that test. `shared_test_paths` not added (it needs gate support; revisit with P3) |
| P3 | Adopt | Open; next |
| P4 | Adopt (docs) | **Done**: monitor skill section 0 (push check at start, effective level in the first message, credentials fixed per session, owner-push mode), section 6, requirements doc, README |
| P5 | Adopt, with backlog item 12 | Open |
| P6 | Adopt | Open |
| P7 | Defer until P1 ships | Deferred |
| P8 | Adopt (docs) | **Done** (docs): README "A dedicated build Git folder per instance", planner Step 7. The setup warning for recent human activity in `build_root` is not built (needs audit or Repos history); revisit with P3's hygiene check |

## P1. Blocked on an unowned file must be re-runnable by a repair

The design note keeps `blocked` iterations SUCCESS because "a repair cannot clear a manual prerequisite". This build shows a second kind of blocked: blocked on a file the session may not edit. That cause is cleared by a push, exactly like a `fail`, but the iteration ends SUCCESS, so a repair from `w<w>_sync` pulls the fix and re-runs nothing. The monitor correctly started fresh runs, and each one re-ran every session of the wave (two already-passed sessions ran three times in total) and used one of its `max_repairs`.

Proposed:

* The runner skill's status file gets a `blocked_on` field: `manual_prereq` (default, today's meaning), `unowned_path` (with `paths`), `request` (scope change for another session).
* When item 7 ships (Option A per-session child job), `status_check` fails the iteration for `fail`, `error` and `blocked` with `blocked_on: unowned_path`; it keeps `manual_prereq` and `request` SUCCESS.
* Until then, a cheaper interim: a fresh-run mode that skips sessions whose status is `pass` and whose commit is already on the branch head (for example a job parameter `skip_passed_from_run=<run_id>` read by the runner, which writes a `pass` status file with `reused_from` and exits). This removes the re-run of passed sessions, which was most of the wasted time.
* The monitor decision table row "A fix is needed in a file no re-running session owns" then becomes a plain repair from `w<w>_sync` for `unowned_path`.

## P2. Validator warns when a session owns source but not its tests

The planner gave the schema session `src/<pkg>/manifest/**` and its new test file, but not the existing test that pins the schema version. Nothing flags this until the gate, one full session run later.

Proposed (`waves_manifest.validate_manifest`, warnings only):

* For each session, list test files that import or name a module under its `owned_paths` (a simple text search over the repo's test roots, configurable as `test_roots` in the manifest, default `tests/`). Warn for each such test that no session in the same wave owns: `session C owns src/pkg/manifest/** but not tests/unit/test_schema.py, which imports it`.
* Planner skill: when a plan changes a version, constant, schema or public signature, the session also owns the tests that pin it, or the plan lists them as requests for a named session.
* Optional manifest field `shared_test_paths`: test files any session may update when its own change requires it; the integrator reports such edits separately so the owner sees them.

## P3. Run tests in a clean copy, and a build-root hygiene check

Sessions and the integrator run the project's test command in place, in `build_root`. Gitignored files there are part of the test environment: here a `bundle validate` cache made a file-set comparison test fail, after the owner's agent had wrongly assumed the gate used a clean copy. Wave 2-4 runs `bundle validate` again, so deleting the cache was not a fix.

Proposed:

* The integrator runs required test checks in a temporary copy of the tracked and untracked (not ignored) files (`git ls-files -co --exclude-standard`; on the workspace FUSE path, map notebook objects to their exported names, or skip non-file objects), and reports the result as today. Option per check: `in_place: true` for tests that need the real folder.
* The runner skill tells sessions to run tests the same way before writing `pass`, so a session and its gate agree.
* A `w<w>_sync` warning (not a failure) that lists gitignored directories under `build_root` that are not in the manifest's `expected_ignored` list (default: `.build-status/`, `dist/`, `node_modules/`), so a person sees leftovers from interactive work before sessions start.
* Document in the README which checks run in place.

## P4. Monitor credentials

The external monitor loads its personal secrets once, when its session starts. After the owner rotated the Git token, the running monitor session still got `401 Bad credentials`; only a new session picked up the new token. Before that, the monitor (correctly) stayed at level 2 behaviour because its push check failed, so a level 4 build silently became an escalate-every-diff build.

Proposed (docs, monitor skill and `docs/plans/2026-11-03_devin-monitor-requirements.md`):

* Section 1 (start): run the push dry run before the first run or repair, and report the effective level ("level 4 requested, level 2 in effect: push failed with <error>") in the first message.
* New rule: after a credential rotation, start a new monitor session with a hand-off (P5) and end the old one; do not ask the running session to reload.
* The escalate-the-diff fallback (owner pushes the monitor's exact diff, monitor continues without pushing) is a documented mode, not an improvisation: the monitor posts file, lines and diff, and continues after the owner's reply names the commit.

## P5. Monitor hand-off file

Restarting the monitor twice needed two long hand-written briefs: run ids, gate problems, uncommitted session files, branch head, repairs used, the owner's hard stops and corrections. A new monitor rebuilt the same state from gate files.

Proposed:

* `build_verdict` (and each `w<w>_gate_check`) writes `<status_dir>/handoff_<build>.json`: manifest `build`, branch and remote head, runs so far with their verdicts, per-wave latest gate status and problems (verbatim), sessions with status and `blocked_on`, uncommitted files credited to sessions, repairs and fresh runs used against the monitor's `max_repairs`, open requests.
* This is the same data as backlog item 12's build ledger plus the uncommitted-file and budget fields; build them together.
* The monitor skill starts with: if a hand-off file exists, read it and report the state before acting. The owner's brief then only needs goal, level, budget and hard stops (P6 moves most hard stops into the manifest).

## P6. `protected_resources` and `blackout_windows` in the manifest

The build ran in a workspace that also held pre-staged resources for a customer demonstration the next working day. The constraints "never touch these rooms, volumes and tables" and "nothing may run Monday 08:00-10:30 ET" existed only in prose: in one plan and in each monitor brief. One plan initially lacked the room-name guard and was patched during the run.

Proposed:

* Manifest `protected_resources`: list of `{type, name_pattern, reason}` (types: `uc_object`, `volume_path`, `clean_room`, `job`, `app`, `workspace_path`). Setup renders them into every session prompt and the monitor hand-off; the runner skill treats a needed change to one as `blocked` with `blocked_on: request`; the integrator flags any session summary or status that names one in its changed objects.
* Manifest `blackout_windows`: list of `{start, end, tz, reason}`. `w<w>_sync` (or a tiny first task) refuses to start a wave that would begin inside a window and reports `BLACKOUT: <reason>`; the monitor skill must not start or repair a run inside one or within `margin_minutes` before it.
* `validate_manifest` checks shapes and that windows are in the future when the build starts (warning only).

## P7. Blocked sessions park their work on a side branch

After each blocked attempt, the session's 7 files stayed uncommitted in the shared build folder for the next run. That works, but an incoming commit touching one of those files breaks the next sync, interactive work in the folder can overwrite them, and nothing outside the workspace records them.

Proposed (defer until P1, which makes most blocked sessions re-runnable):

* The integrator commits a blocked session's credited files to `build/<run_id>/s<session>` (pushed, never merged) and restores the build folder to the branch head; the gate file records the side branch.
* The re-run of that session (fresh run or P1 repair) starts by merging its side branch, and the integrator deletes it after the session passes.
* Owner decisions that accept the parked work (backlog item 10) can reference the side branch commit.

## P8. Dedicated build Git folder per instance

The build root was the same Git folder the owner used for interactive work and for a live demonstration. Interactive commands left the cache in P3; the build switched the folder's branch and kept it dirty for hours; the demo fallback became "check out another branch in that folder before the meeting".

Proposed (README "Instances" and planner skill):

* Recommend a Git folder used only by the build instance (`build_root`), separate from the owner's interactive folder; the owner reviews from the remote branch or their own folder.
* Setup warns when `build_root` has a commit, checkout or file write by a person in the last 24 hours (workspace audit or Repos API `head_commit` changes not made by a wave sync), or when the folder is shared with an open notebook session.
* Note in the README that an instance's configured branch can only be changed by redeploying the instance, so plan the branch name before the first build.

## Done when

The owner has confirmed adopt / defer / drop for each item, with a branch or plan for the adopted ones, and the backlog summary table links this file for P1 and P5. (Decisions recorded and backlog linked 2026-12-15.)
