# Publishing the SDK wheel

Verified by build-1 session 23b (wave 1-2b) with **Databricks CLI v1.27.0** (`databricks version`) on target `dev`. Committed files never name the real catalog, schema or volume; this document writes the SDK bundle's `sdk_wheels` volume as `<sdk_volume_path>` (`/Volumes/<sdk_catalog>/<sdk_schema>/sdk_wheels`; read the resolved value from `databricks bundle summary -t <target>`).

## What the CLI does on deploy

`databricks bundle deploy -t <target>` at the SDK root:

1. builds the wheel with `artifacts.sdk_wheel.build` (`python -m pip wheel --no-deps --no-build-isolation -w dist .`) into the gitignored `dist/`,
2. uploads every wheel the bundle references (`resources/sdk_smoke.job.yml` depends on `../dist/*.whl`) to `workspace.artifact_path` (`${resources.volumes.sdk_wheels.volume_path}`),
3. rewrites the job dependency to the uploaded volume path.

## Upload sub-path (checked)

| Question | Answer |
|---|---|
| Sub-path under `artifact_path` | `.internal/` (no hash, timestamp or deploy id). The volume root holds only `.internal/`. |
| Uploaded file | `<sdk_volume_path>/.internal/genie_ontology_modeled_knowledge_sdk-<version>-py3-none-any.whl` |
| Stable across deploys of the same version | Yes. A second `bundle deploy` re-uploaded the same file name in place (same size, newer modification time); the folder still held exactly one wheel. |
| Version changed by dynamic versioning | No. The file name carries the static `pyproject.toml` version (`0.1.0`); the installed package reports `__version__` `0.1.0`. |
| Deployed job dependency | `<sdk_volume_path>/.internal/genie_ontology_modeled_knowledge_sdk-0.1.0-py3-none-any.whl` (from `jobs get`) |

**`.internal/` keeps only the latest deploy.** Session 23b found the path stable for one version, but a deploy of a new version replaces the folder's contents: the 0.1.0 wheel disappeared when 0.1.1 was deployed, and 0.1.1 when 0.1.2 was deployed. So `.internal/` is not the path projects pin.

## Versioned releases (since 0.1.2)

The `sdk_release` job (`resources/sdk_release.job.yml`, `notebooks/sdk_release.ipynb`) copies the deployed wheel to a folder that later deploys do not touch:

```
<sdk_volume_path>/releases/<sdk_version>/genie_ontology_modeled_knowledge_sdk-<sdk_version>-py3-none-any.whl
```

* It reads the version from `pyproject.toml` (or the `version` parameter), copies `.internal/<wheel>` to `releases/<version>/`, installs the release copy into a scratch folder and imports it in a fresh interpreter, and fails unless `__version__` matches.
* A published version is never changed: if `releases/<version>/` already holds a different wheel, the run fails (`allow_replace=true` overrides it on purpose). Rerunning on an identical wheel reports `already published (identical)`.
* With `version=<older>` and no matching wheel in `.internal/`, it only verifies the existing release copy.
* The metric-views template and the TPC-H example default `sdk_wheel_subpath` to `releases/${var.sdk_version}`, so `sdk_wheel` composes to the release path with no override. Projects scaffolded before 0.1.2 default to `.internal`; set `sdk_wheel_subpath` to `releases/<version>` in their `variable-overrides.json`.

Checked on 2026-11-30 (dev): `sdk_release` published `releases/0.1.2`; 0.1.1 was rebuilt from commit `4e7c635` (all 11 modules identical to that commit's `src/`) and uploaded to `releases/0.1.1`, and `sdk_release version=0.1.1` verified it. The bakehouse customer-path project's `register_metric_views` job passed on `releases/0.1.1`, then again after re-pinning to `releases/0.1.2`. Both release folders were still present after a further SDK deploy.

Caveats:

* Redeploying the **same** version overwrites the wheel in place. Bump the version for any change consumers should see; never change code under a published version.
* `.internal/` is a CLI-managed folder. If a later CLI version changes the upload sub-path, re-check with the listing below and either update `sdk_wheel_subpath` or publish a copy under `releases/<version>/` and point `sdk_wheel_subpath` at `releases/<version>`.

## Smoke test

`databricks bundle run sdk_smoke -t <target>` runs the serverless `sdk_smoke` job, which installs the wheel from the volume through the job environment and exits with `{"__version__": "<version>", "file": "<site-packages path>"}`. In session 23b it ended `TERMINATED SUCCESS` with `__version__` `0.1.0` and `__init__.py` under the job environment's `site-packages`.

## Check the volume

```bash
databricks bundle summary -t dev                       # volume_path of resources.volumes.sdk_wheels
databricks fs ls dbfs:<sdk_volume_path> -l             # expect .internal and releases
databricks fs ls dbfs:<sdk_volume_path>/.internal -l   # the latest deployed wheel only
databricks fs ls dbfs:<sdk_volume_path>/releases -l    # one folder per published version
```

## Publishing a new version

1. Bump `[project] version` in `pyproject.toml` (the single source; `__version__` reads it).
2. Add the release to `CHANGELOG.md`.
3. `databricks bundle validate --strict -t <target>` and `databricks bundle deploy -t <target>` at the SDK root.
4. `databricks bundle run sdk_smoke -t <target>`: must end SUCCESS and print the new `__version__`.
5. `databricks bundle run sdk_release -t <target>`: must end SUCCESS with `action` `published` and list the new version under `releases`.
6. List `<sdk_volume_path>/releases/`: every earlier version is still there.

## Pinning the SDK in a project

A project bundle (from `templates/ontology-metric-views`) installs the wheel through its job environment (`dependencies: [${var.sdk_wheel}]`). Set in the project's gitignored `.databricks/bundle/<target>/variable-overrides.json`:

| Variable | Value |
|---|---|
| `sdk_volume_path` | `<sdk_volume_path>` (required, no default) |
| `sdk_version` | the SDK version to pin, e.g. `0.1.2` (rendered by the scaffold) |
| `sdk_wheel_subpath` | `releases/${var.sdk_version}` (template default since 0.1.2; older projects set `releases/<version>`) |

Consumers need `USE_CATALOG` on `<sdk_catalog>`, `USE_SCHEMA` on the SDK schema and `READ_VOLUME` on `sdk_wheels` (see [README.md](README.md#grants)).
