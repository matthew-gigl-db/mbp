# 2026-12-15 Build efficiency proposals: decisions, P2, P4, P8

Branch: `mg-genie-build-waves-efficiency-p2-p4-p8` (from `main` 1d7becd, which added `docs/plans/2026-12-13_build-efficiency-proposals.md`).

## Problems

Clean Rooms SDK Build 2 wave 2-1 needed three runs. Each cause was reported precisely, but the fixes were slow (see the proposals doc):

* Session 23 bumped the manifest schema; `tests/unit/test_schema.py`, which pins the version, was in no session's `owned_paths`. Found at the gate, one full session run later (P2).
* The level 4 monitor's Git token was rotated, but the running monitor session kept the old secret (`401 Bad credentials`). It stayed at level 2 because the push check failed, and nothing said so in its first message (P4).
* `build_root` was also the owner's interactive and demo folder: a `.databricks/` cache from an interactive `bundle validate` broke a test, and the demo had to share the folder with a dirty build (P8; the clean-copy fix is P3).

## Decisions

The owner confirmed every proposed decision: P1, P2, P3, P4, P5, P6, P8 adopt; P7 defer until P1. Recorded in the proposals doc ("Decisions (2026-12-15)") and in the backlog summary table (items 7 and 12 now link P1 and P5, plus a P1-P8 row).

## Changes

**P2: setup warning for unowned tests.** `waves_manifest.unowned_test_warnings(m, repo_files, read_file)` plus `list_repo_files(build_root)` and `owned_names`, `subject_of_test`; called from the setup notebook's "Validate manifest" cell (warnings only; a read error adds a "skipped" warning). New manifest field `test_roots` (default `["tests/"]`, validated as relative paths). One warning per session, at most 5 tests listed, at most 20 warnings.

* First version matched tests that *import* an owned module. On the real Build 2 repo (279 files) it gave 58 warnings and missed `test_schema.py`, which reads JSON files from `manifest/schema/` instead of importing a module.
* Final version matches by **name**: a test named for an owned file (`test_schema.py`, `schema_test.go`, `schema.test.ts`, `schema.spec.js`, `schema_spec.rb`, `SchemaTest.java`) or for the folder of a file owned through a wildcard glob, which also mentions that name. On the same repo: 4 warnings (sessions 22, 23, 24, 27), and session 23's lists `tests/unit/test_schema.py (for src/cleanroomsdk/manifest/schema/)`.
* Helper names avoid a `test_` prefix so pytest never collects them.
* Not built: `shared_test_paths` (needs gate support; revisit with P3).

**P4: monitor credentials (docs).** Monitor skill: new section 0 "Start of a session" (identity; levels 3-4 push check before the first run, repair or fix; effective level in the first message; credentials fixed per session and a new session after rotation; owner-push mode where the monitor posts the exact diff and continues once the owner names the commit). Section 6 now refers to section 0. Requirements doc: snapshot-at-start note and acceptance check 6. README monitor setup: same two points.

**P8: dedicated build Git folder (docs).** README: "A dedicated build Git folder per instance" (tests run in place, the folder stays on the build branch and can be dirty between runs, demos conflict) and pick `build_branch` before the first build; also a "Test ownership warning" paragraph. Planner skill Step 7: same guidance for `build_root` and `build_branch`, and a new tip "Own the tests that pin what you change". Not built: the setup warning about recent human activity in `build_root`.

## Verification

* `pytest` in a `/tmp` copy: 238 pass (208 before, 30 new in `tests/test_unowned_tests.py`).
* Real-repo check (read-only) against the Clean Rooms Build 2 manifest and folder, results above.
* No build run was active when the mbp Git folder was switched to the feature branch (checked twice).

## Next

* After merge: run each instance's setup job to republish the monitor UC Skill (`genie_build_monitor`); external monitors that read the repo copy get it from Git. The planner skill is read from the repo. Jobs read notebooks from the live mbp folder, so the setup-cell change needs no redeploy.
* P3 (tests in a clean copy and a build-root hygiene check), then P1 with backlog item 7.

## Files

* `src/notebooks/waves_manifest.py`, `src/notebooks/setup_build_waves_job.ipynb`, `tests/test_unowned_tests.py` (new)
* `src/skills/genie-build-planner/SKILL.md`, `src/skills/genie-build-monitor/SKILL.md`
* `README.md`, `docs/manifest-schema.md`, `docs/plans/2026-11-03_devin-monitor-requirements.md`
* `docs/plans/2026-12-13_build-efficiency-proposals.md`, `docs/plans/2026-11-15_framework-backlog.md`
* `docs/sessions/2026-12-15_build-efficiency-p2-p4-p8.md` (this file), `docs/sessions/INDEX.md`
