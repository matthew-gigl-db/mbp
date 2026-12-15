"""Setup warning for tests named for a session's owned source that no session in the wave owns (P2,
docs/plans/2026-12-13_build-efficiency-proposals.md)."""

import pytest

import waves_manifest as wm

# Shaped like the Clean Rooms SDK Build 2 case: session C bumps the manifest schema (JSON files in a
# schema/ folder), and tests/unit/test_schema.py, which pins the version, is owned by nobody.
REPO = {
    "src/pkg/manifest/__init__.py": "",
    "src/pkg/manifest/schema/cleanroom.schema.json": '{"x-schema-version": "1.2"}',
    "src/pkg/manifest/loader.py": "",
    "src/pkg/other/thing.py": "",
    "src/pkg/cli.py": "",
    "tests/unit/test_schema.py": "SCHEMA = load('manifest/schema/cleanroom.schema.json')\n",
    "tests/unit/test_loader.py": "from pkg.manifest.loader import load\n",
    "tests/unit/test_manifest_new.py": "import pkg.manifest\n",
    "tests/unit/test_thing.py": "from pkg.other import thing\n",
    "tests/unit/test_cli.py": "from pkg.cli import main\n",
    "tests/unit/test_init.py": "import pkg\n",
    "tests/README.md": "schema loader\n",
}


def _read(path):
    return REPO[path]


def _manifest(**over):
    m = {
        "workflow": {"mode": "git"},
        "waves": [
            {"wave_id": "2-1", "sessions": [
                {"session_id": "A", "owned_paths": ["src/pkg/other/**", "tests/unit/test_thing.py"]},
                {"session_id": "C", "owned_paths": ["src/pkg/manifest/**", "tests/unit/test_manifest_new.py"]},
            ]},
        ],
    }
    m.update(over)
    return m


def _warnings(m, repo=REPO):
    return wm.unowned_test_warnings(m, list(repo), _read)


@pytest.mark.parametrize("path,subject", [
    ("tests/unit/test_schema.py", "schema"), ("tests/schema_test.go", "schema"), ("tests/schema.test.ts", "schema"),
    ("tests/schema.spec.js", "schema"), ("spec/schema_spec.rb", "schema"), ("tests/SchemaTest.java", "schema"),
    ("tests/conftest.py", None), ("tests/helpers.py", None), ("tests/README.md", None), ("tests/test_.py", None)])
def test_subject_of_test(path, subject):
    assert wm.subject_of_test(path) == subject


def test_owned_names_files_and_glob_folders():
    names = wm.owned_names(_manifest()["waves"][0]["sessions"][1], list(REPO), ["tests/"])
    # __init__ is too generic; schema/ comes from the folder of a file matched through a glob.
    assert names == {"cleanroom.schema": "src/pkg/manifest/schema/cleanroom.schema.json",
                     "schema": "src/pkg/manifest/schema/", "manifest": "src/pkg/manifest/",
                     "loader": "src/pkg/manifest/loader.py"}
    # An exact file path gives only the file's name, not its folder's.
    assert wm.owned_names({"owned_paths": ["src/pkg/cli.py"]}, list(REPO), ["tests/"]) == {"cli": "src/pkg/cli.py"}


def test_build_2_case_warns_for_the_unowned_pinning_test():
    w = _warnings(_manifest())
    assert len(w) == 1, w
    assert w[0].startswith("session C (wave 2-1) owns the source of 2 test(s) that no session in wave 2-1 owns: ")
    assert "tests/unit/test_schema.py (for src/pkg/manifest/schema/)" in w[0]
    assert "tests/unit/test_loader.py (for src/pkg/manifest/loader.py)" in w[0]
    assert "test_thing.py" not in w[0] and "test_cli.py" not in w[0] and "test_init.py" not in w[0]


def test_no_warning_when_a_session_in_the_wave_owns_the_test():
    m = _manifest()
    m["waves"][0]["sessions"][1]["owned_paths"] += ["tests/unit/test_schema.py", "tests/unit/test_loader.py"]
    assert _warnings(m) == []
    # Owned by the other session of the same wave also counts (it can apply a request in the same wave).
    m = _manifest()
    m["waves"][0]["sessions"][0]["owned_paths"] += ["tests/unit/test_schema.py", "tests/unit/test_loader.py"]
    assert _warnings(m) == []


def test_owned_by_a_later_wave_still_warns():
    m = _manifest()
    m["waves"].append({"wave_id": "2-2", "sessions": [{"session_id": "T", "owned_paths": ["tests/**"]}]})
    assert len(_warnings(m)) == 1


def test_test_must_mention_the_name():
    repo = dict(REPO, **{"tests/unit/test_loader.py": "import json\n"})
    w = wm.unowned_test_warnings(_manifest(), list(repo), repo.get)
    assert len(w) == 1 and "test_loader.py" not in w[0] and "test_schema.py" in w[0], w


def test_ts_and_java_test_names():
    repo = {"web/src/schema.ts": "", "tests/web/schema.test.ts": "import { v } from '../../web/src/schema';\n",
            "tests/java/SchemaTest.java": "class SchemaTest { Schema s; }\n"}
    m = _manifest()
    m["waves"][0]["sessions"][1]["owned_paths"] = ["web/src/schema.ts"]
    w = wm.unowned_test_warnings(m, list(repo), repo.get)
    assert len(w) == 1 and "tests/web/schema.test.ts" in w[0] and "tests/java/SchemaTest.java" in w[0], w


def test_exclude_paths_respected():
    m = _manifest()
    m["waves"][0]["sessions"][1]["exclude_paths"] = ["src/pkg/manifest/schema/**", "src/pkg/manifest/loader.py"]
    assert _warnings(m) == []


def test_skipped_for_workspace_mode_archived_waves_and_other_modes():
    assert _warnings(_manifest(workflow={"mode": "workspace"})) == []
    m = _manifest()
    m["waves"][0]["archived"] = True
    assert _warnings(m) == []
    m = _manifest()
    m["waves"][0]["sessions"][1]["mode"] = "execute"
    assert _warnings(m) == []


def test_custom_test_roots():
    repo = {"src/pkg/manifest/schema.rb": "", "spec/schema_spec.rb": "require 'pkg/manifest/schema'\n"}
    m = _manifest(test_roots=["spec/"])
    w = wm.unowned_test_warnings(m, list(repo), repo.get)
    assert len(w) == 1 and "spec/schema_spec.rb" in w[0]
    assert wm.unowned_test_warnings(_manifest(), list(repo), repo.get) == []  # default tests/ only


def test_unreadable_file_is_ignored():
    def boom(path):
        raise OSError(95, "Operation not supported")
    assert wm.unowned_test_warnings(_manifest(), list(REPO), boom) == []


def test_tests_per_warning_are_capped():
    repo = {f"src/pkg/mod{i}.py": "" for i in range(7)}
    repo.update({f"tests/test_mod{i}.py": f"import pkg.mod{i}\n" for i in range(7)})
    m = _manifest()
    m["waves"][0]["sessions"][1]["owned_paths"] = ["src/pkg/*.py"]
    w = wm.unowned_test_warnings(m, list(repo), repo.get)
    assert len(w) == 1 and "owns the source of 7 test(s)" in w[0] and " and 2 more." in w[0], w


def test_warnings_are_capped():
    repo = {f"src/pkg/mod{i}.py": "" for i in range(22)}
    repo.update({f"tests/test_mod{i}.py": f"import pkg.mod{i}\n" for i in range(22)})
    m = {"workflow": {"mode": "git"}, "waves": [{"wave_id": "1", "sessions": [
        {"session_id": f"s{i}", "owned_paths": [f"src/pkg/mod{i}.py"]} for i in range(22)]}]}
    w = wm.unowned_test_warnings(m, list(repo), repo.get)
    assert len(w) == wm.MAX_TEST_OWNERSHIP_WARNINGS + 1
    assert w[-1] == "... and 2 more test ownership warning(s)"


@pytest.mark.parametrize("value,ok", [(["tests/"], True), (["spec", "tests/unit"], True), ([], False),
                                      ("tests", False), (["/abs/tests"], False), (["../tests"], False), ([""], False)])
def test_test_roots_validation(value, ok):
    m = _manifest(test_roots=value)
    errors, _ = wm.validate_manifest(m)
    assert (not any("test_roots" in e for e in errors)) == ok, errors


def test_list_repo_files_skips_dot_dirs_and_node_modules(tmp_path):
    (tmp_path / "src" / "pkg").mkdir(parents=True)
    (tmp_path / "src" / "pkg" / "a.py").write_text("")
    for d in (".databricks/bundle", ".build-status/1", "node_modules/x", "src/pkg/__pycache__"):
        (tmp_path / d).mkdir(parents=True)
        (tmp_path / d / "f.py").write_text("")
    assert wm.list_repo_files(str(tmp_path)) == ["src/pkg/a.py"]
