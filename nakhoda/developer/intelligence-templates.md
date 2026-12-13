---
title: Intelligence templates
order: 50
---

An intelligence template is a ready-made dashboard definition: a source question, a set of metrics, some panels and optionally a skill and an ML step. Templates ship inside apps, appear in a library, and an administrator imports one to get an editable copy. This page describes the folder format, how discovery and import work, and how another app contributes templates.

Code: `nakhoda/api/templates.py`; the doctype is **Nakhoda Intelligence Template** (`nakhoda_intelligence_template`), with children **Nakhoda Intelligence Metric** and **Nakhoda Intelligence ML Operation**.

## The hook

An app opts in by setting `nakhoda_intelligence_templates` in its `hooks.py` to a directory path relative to the app, or a list of such paths. Nakhoda's own value is `"intelligence_templates"`.

Discovery is **live**. For each installed app, in sorted order, every subfolder of each hooked directory that contains a `manifest.json` is a template, keyed `{app}/{folder}`. Nothing is stored, and there is no migrate step: install the app and its templates appear. Other files in a template folder are ignored. A broken manifest is skipped and logged to **Error Log** as `Invalid Intelligence Template manifest` (`Skipping template {app}/{folder}`); it does not stop the others.

## Folder layout

```
<app>/<hooked dir>/<template folder>/
  manifest.json
  template.json
  preview.png        optional
```

`nakhoda/intelligence_templates/` ships six: `customer`, `financial`, `inventory`, `procurement`, `production`, `sales`.

### `manifest.json`

| Key | Required | Meaning |
|---|---|---|
| `version` | yes | Integer. Compared with the imported copy's `imported_version` to decide whether an update exists. Shipped templates use `1`. |
| `title` | yes | Shown in the library. |
| `description` | yes | |
| `required_apps` | yes (array) | Apps that must be installed. Shipped templates use `["erpnext"]`. |
| `source_doctypes` | yes (array) | DocTypes the source question reads, for example `["Sales Invoice"]`. |
| `module` | no | Shipped templates use `"Nakhoda"`. |

`preview.png`, if present, is served to the library as a base64 data URI.

Validation errors: `{path}: manifest omits required key(s) ...` and `{path}: field(s) ... must hold a JSON array`.

### `template.json`

The fields copied onto the doctype are `TEMPLATE_FIELDS = ("key", "title", "icon", "color", "source", "metrics", "panels", "skill", "ml")`. The file may also carry `source_query`, which is used at import and not stored on the doctype.

| Key | Meaning |
|---|---|
| `key` | Stable identifier of the dashboard type. |
| `title`, `icon`, `color` | Presentation. |
| `source` | `null` in the file. Import fills in the name of a **Nakhoda Verified Query**. |
| `source_query` | `{title, question, operations}`. The pipeline the dashboard reads. `operations` is a grammar pipeline (see [Operation grammar](operation-grammar.md)). It becomes a verified query at import. |
| `metrics` | List of `{label, expression, format, direction}`. `expression` is a JSON **string** holding a grammar expression, normally an aggregate. `format` is for example `Currency`; `direction` is for example `Higher Is Better`. |
| `panels` | List of `{type, title, measure, x}`: chart or table type (for example `line`, `table`), a measure name and the x column. Stored in canonical form by `engine.dashboard.normalise`. |
| `skill` | Name of a skill the dashboard's agent may load (see [Skills](skills.md)). |
| `ml` | List of `{operation, column, params}`, the ML steps offered on the dashboard. |

### Rendering

`get_dashboard_data(template_name)` appends one `summarize` step, built from the metrics, to the source query and runs it through `run_pipeline` as the signed-in user. If the source is missing or not submitted, the response has `metrics_available: false` and a reason, rather than an error. Its permission check is a `check_permission("read")` on the template record.

## Import and update

`create_intelligence_template` and `update_intelligence_template` are POST-only and need `Nakhoda Admin` or `System Manager`.

| Step | Detail |
|---|---|
| Check apps | `Intelligence template {0} requires apps that are not installed: {1}`; unknown key gives `Unknown intelligence template: {0}`. |
| Lock | A `filelock` named `nakhoda_intelligence_template_import_<key with / replaced by _>` (60 second timeout). There is one shared copy per site. |
| Insert | Creates the document and sets `from_template`. |
| Source | `_ensure_source` creates and submits a **Nakhoda Verified Query** from `source_query`, or reuses one with the same normalised question, or submits a draft left behind by an earlier failed import. |
| Ownership | `_reassign_to_administrator`, then `_share_with_organization` (read-only for everyone). |
| Stamp | `_stamp_version` records `imported_version` and `imported_checksum`, a SHA-256 over the exported `TEMPLATE_FIELDS`. |
| Commit | The import commits when done. |

**Customised** means the stored checksum is missing or differs from the current content. A customised copy is never overwritten by an update. After `bench migrate`, `sync_intelligence_template_updates` brings un-customised copies up to the shipped version.

## Contributing a template from another app

1. Add a directory with a `manifest.json` and `template.json`.
2. In the app's `hooks.py`: `nakhoda_intelligence_templates = "intelligence_templates"` (or a list).
3. List every app the template needs in `required_apps`, and every DocType its source reads in `source_doctypes`.
4. Make the source question's `operations` valid for the grammar. Do not add per-dashboard-type code to Nakhoda: the CI job `intelligence-templates` runs `nakhoda.tests.test_templates.NoLiveSurface`, which fails if the Python tree (outside the ported `intelligence/analytics/` engine) contains `DASHBOARD_TYPES`, `_calculate_kpis` or `_prepare_charts`. Dashboards are data, not code.
5. Bump `version` when you change a template and want un-customised copies to update.
