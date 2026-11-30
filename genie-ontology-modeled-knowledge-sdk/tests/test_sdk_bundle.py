"""The SDK bundle (databricks.yml + resources/) declares the SDK schema and sdk_wheels volume."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "resources"
NEW_SCHEMA_TARGETS = ("dev", "prod")
EXISTING_SCHEMA_TARGET = "prod_existing_schema"
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
HEX_ID = re.compile(r"\b[0-9a-f]{16}\b")
# Schema and volume files are target-scoped (schema modes differ per target);
# job files are top-level resources shared by every target.
TOP_LEVEL_RESOURCE_FILES = ("sdk_smoke.job.yml", "sdk_release.job.yml")


def test_release_job_publishes_to_versioned_folder():
    """sdk_release copies the deployed wheel to releases/<version>/ (kept across deploys), never .internal."""
    job = yaml.safe_load((RESOURCES / "sdk_release.job.yml").read_text(encoding="utf-8"))["resources"]["jobs"]["sdk_release"]
    params = {p["name"]: p["default"] for p in job["parameters"]}
    assert params["sdk_volume_path"] == "${resources.volumes.sdk_wheels.volume_path}"
    assert params["allow_replace"] == "false"
    assert job["tasks"][0]["notebook_task"]["notebook_path"] == "../notebooks/sdk_release.ipynb"
    nb = (ROOT / "notebooks" / "sdk_release.ipynb").read_text(encoding="utf-8")
    assert "/releases/{version}/{name}" in nb and "a published version is never changed" in nb


@pytest.fixture(scope="module")
def bundle() -> dict:
    return yaml.safe_load((ROOT / "databricks.yml").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def target_resources() -> dict[str, dict]:
    """Merged ``targets.<t>.resources`` from every resources/*.yml file."""
    merged: dict[str, dict] = {}
    for path in sorted(RESOURCES.glob("*.yml")):
        if path.name in TOP_LEVEL_RESOURCE_FILES:
            continue
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        assert "resources" not in doc, f"{path.name}: resources are target-scoped (schema modes differ per target)"
        for target, spec in (doc.get("targets") or {}).items():
            for kind, items in (spec.get("resources") or {}).items():
                merged.setdefault(target, {}).setdefault(kind, {}).update(items)
    return merged


def test_wheel_artifact(bundle):
    art = bundle["artifacts"]["sdk_wheel"]
    assert art["type"] == "whl" and art["path"] == "."
    assert "wheel" in art["build"] and "dynamic_version" not in art


def test_artifact_path_is_sdk_volume(bundle):
    for name, target in bundle["targets"].items():
        assert target["workspace"]["artifact_path"] == "${resources.volumes.sdk_wheels.volume_path}", name


def test_smoke_job_environment_references_wheel():
    doc = yaml.safe_load((RESOURCES / "sdk_smoke.job.yml").read_text(encoding="utf-8"))
    job = doc["resources"]["jobs"]["sdk_smoke"]
    envs = {e["environment_key"]: e for e in job["environments"]}
    assert envs["sdk"]["spec"]["dependencies"] == ["../dist/*.whl"]
    (task,) = job["tasks"]
    assert task["environment_key"] == "sdk"
    nb = task["notebook_task"]["notebook_path"]
    assert (RESOURCES / nb).resolve().is_file(), nb


def test_sync_is_limited(bundle):
    excludes = set(bundle["sync"]["exclude"])
    for pattern in ("docs/**", "examples/**", "skills/**", "templates/**", "tests/**", "ci/**"):
        assert pattern in excludes, pattern
    assert "notebooks/**" not in excludes  # sdk_smoke.ipynb must sync


def test_bundle_basics(bundle):
    assert bundle["bundle"]["name"] == "genie_ontology_modeled_knowledge_sdk"
    assert bundle["include"] == ["resources/*.yml"]
    variables = bundle["variables"]
    for name in ("sdk_catalog", "warehouse_id"):
        assert "default" not in variables[name], f"{name} must be required (no default)"
    assert "sdk_consumer_group" not in variables
    assert variables["sdk_schema"]["default"] == "ontology_sdk"


def test_targets(bundle):
    targets = bundle["targets"]
    assert set(targets) == {*NEW_SCHEMA_TARGETS, EXISTING_SCHEMA_TARGET}
    assert targets["dev"]["mode"] == "development" and targets["dev"]["default"] is True
    for name in ("prod", EXISTING_SCHEMA_TARGET):
        assert targets[name]["mode"] == "production"
        assert targets[name]["workspace"]["root_path"].startswith("/Workspace/.bundle/${bundle.name}/")


def test_sync_excludes_non_bundle_folders(bundle):
    excluded = set(bundle["sync"]["exclude"])
    assert {"examples/**", "templates/**", "docs/**"} <= excluded


@pytest.mark.parametrize("target", NEW_SCHEMA_TARGETS)
def test_new_schema_mode_declares_schema_and_volume(target_resources, target):
    res = target_resources[target]
    schema = res["schemas"]["sdk"]
    assert schema["catalog_name"] == "${var.sdk_catalog}"
    assert schema["name"] == "${var.sdk_schema}"
    volume = res["volumes"]["sdk_wheels"]
    assert volume["name"] == "sdk_wheels"
    assert volume["catalog_name"] == "${resources.schemas.sdk.catalog_name}"
    assert volume["schema_name"] == "${resources.schemas.sdk.name}"


def test_grant_variables_default_per_target(bundle):
    # Readers: `account users` by default (production targets), the deploying developer in dev.
    variables = bundle["variables"]
    for name, privs in (("sdk_schema_grants", ["USE_SCHEMA"]), ("sdk_volume_grants", ["READ_VOLUME"])):
        assert variables[name]["type"] == "complex"
        assert variables[name]["default"] == [{"principal": "account users", "privileges": privs}]
        assert bundle["targets"]["dev"]["variables"][name] == [
            {"principal": "${workspace.current_user.userName}", "privileges": privs}
        ]
        for target in ("prod", EXISTING_SCHEMA_TARGET):
            assert name not in (bundle["targets"][target].get("variables") or {})


@pytest.mark.parametrize("target", NEW_SCHEMA_TARGETS)
def test_new_schema_targets_use_grant_variables(target_resources, target):
    res = target_resources[target]
    assert res["schemas"]["sdk"]["grants"] == "${var.sdk_schema_grants}"
    assert res["volumes"]["sdk_wheels"]["grants"] == "${var.sdk_volume_grants}"


def test_existing_schema_mode_omits_schema_resource(target_resources):
    res = target_resources[EXISTING_SCHEMA_TARGET]
    assert "schemas" not in res
    volume = res["volumes"]["sdk_wheels"]
    assert volume["catalog_name"] == "${var.sdk_catalog}"
    assert volume["schema_name"] == "${var.sdk_schema}"


def test_no_raw_schema_var_in_new_schema_volume():
    text = (RESOURCES / "sdk_wheels.volume.yml").read_text(encoding="utf-8")
    assert "${var.sdk_schema}" not in text


def test_no_committed_workspace_values():
    paths = [ROOT / "databricks.yml", *sorted(RESOURCES.glob("*.yml"))]
    for path in paths:
        text = path.read_text(encoding="utf-8")
        assert "host:" not in text, path.name
        assert "/Workspace/Users/" not in text, path.name
        assert not EMAIL.search(text), f"{path.name}: e-mail address"
        assert not HEX_ID.search(text), f"{path.name}: warehouse-id shaped value"
