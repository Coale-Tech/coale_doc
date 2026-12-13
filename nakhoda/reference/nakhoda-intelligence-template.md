---
title: Nakhoda Intelligence Template
order: 65
---

A **Nakhoda Intelligence Template** is a domain dashboard stored as a record: an identity (`key`, `title`, icon, colour), one [verified query](nakhoda-verified-query.md) as its data `source`, a list of headline metrics computed on top of that query, a layout of panels, an optional playbook (`skill`) for the agent, and optional ML operations. Dashboards in the app are these records; this is what Nakhoda calls a "dashboard" elsewhere in the reference (for example the `dashboard` link on [Nakhoda Thread Turn](nakhoda-thread-turn.md)).

Nakhoda ships six templates: customer, financial, inventory, procurement, production and sales. An administrator imports one into the site, after which it is an ordinary record that can be edited. Changes made by the agent go through [Nakhoda Dashboard Version](nakhoda-dashboard-version.md) so they can be reverted.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Key | `key` | Data | Yes | The domain identifier, for example `financial` or `sales`. |
| Title | `title` | Data | Yes | Shown on the dashboard; the title field. |
| Icon | `icon` | Data | No | Icon name. |
| Color | `color` | Data | No | Hex colour. |
| Source | `source` | Link (Nakhoda Verified Query) | No | The one query this dashboard computes its metrics from. It must be submitted (verified) for metrics to be computed. |
| Metrics | `metrics` | Table ([Nakhoda Intelligence Metric](nakhoda-intelligence-metric.md)) | No | Headline numbers. |
| Panels | `panels` | JSON | No | Default `[]`. The panel layout: charts and tables with their positions and filters. Edited through patches, not by hand. |
| Skill | `skill` | Long Text | No | A playbook fragment given to the converse agent when a question is asked from this dashboard. |
| ML Operations | `ml` | Table ([Nakhoda Intelligence ML Operation](nakhoda-intelligence-ml-operation.md)) | No | Forecast, anomaly, segment or score operations. |
| From Template | `from_template` | Data | No | Read-only. Which shipped template this record was imported from, as `{app}/{folder}`. Blank on a dashboard you created. |
| Imported Version | `imported_version` | Int | No | Read-only. The shipped version at the last import or update. |
| Imported Checksum | `imported_checksum` | Data | No | Read-only. SHA-256 of the content fields at the last import or update. Used to tell whether you have changed the record since. |

Layout: identity, then **Metrics**, **Panels**, **Skill**, **ML Operations** and **Distribution** (the three read-only provenance fields) sections.

> **Unverified:** I found no code that executes the rows in `ml`. `get_dashboard_data` returns metrics and panels only, and `skill` is the only content field the agent reads. The rows are stored and travel with the template; confirm how a running site uses them before documenting them as active.

## Child tables

- `metrics`: [Nakhoda Intelligence Metric](nakhoda-intelligence-metric.md).
- `ml`: [Nakhoda Intelligence ML Operation](nakhoda-intelligence-ml-operation.md).

Both are plain data tables with no controller behaviour of their own, so they are described on their own pages.

## Naming and type

- DocType: `Nakhoda Intelligence Template` (module Nakhoda), standard, not submittable.
- Naming: hash. Title field `title`. Rename allowed.
- Linked DocTypes: `Nakhoda Verified Query`. Linked from `Nakhoda Dashboard Version.dashboard` and `Nakhoda Thread Turn.dashboard`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |
| Nakhoda User | Yes |  |  |  |  |

Admin roles also have email, export, print, report and share; Nakhoda User also has email, export, print, report and share. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller does no validation on save: Frappe's field types reject malformed child rows, and a malformed `panels` value is rejected as invalid JSON. It adds two methods, both restricted to System Manager and Nakhoda Admin (`frappe.only_for`).

| Method | What it does |
|---|---|
| `apply_patch(ops)` | Normalises the stored panels, validates and applies the patch operations (`add_chart`, `set_filter`, `remove_item`), inserts a [Nakhoda Dashboard Version](nakhoda-dashboard-version.md) holding the prior panels and the diff, then writes the new `panels`. Returns `{diff, version}`. |
| `revert(version_name)` | Writes a version's saved panels back and marks it reverted. Refuses with `{0} does not belong to this dashboard` or `{0} has already been reverted`. |

### Importing and updating shipped templates

Shipped templates live in the app at `nakhoda/intelligence_templates/<folder>/` as a `manifest.json` (`version`, `title`, `description`, `module`, `required_apps`, `source_doctypes`) and a `template.json` (the content fields plus a `source_query` used to create the source).

| Step | Detail |
|---|---|
| Import | `create_intelligence_template` is limited to Nakhoda Admin and System Manager. If the site already has a copy it returns that copy. Otherwise it sets `from_template`, creates and **submits** a Nakhoda Verified Query from `source_query` (or reuses one with the same question), makes Administrator the owner, shares the record read-only with everyone, and records `imported_version` and `imported_checksum`. |
| Refused imports | `Intelligence template {0} requires apps that are not installed: {1}` when a required app is missing; `Unknown intelligence template: {0}` for an unknown name. |
| Manual update | `update_intelligence_template` is limited to the same roles. |
| After migrate | `sync_intelligence_template_updates` runs. A copy whose content still matches its stored checksum is updated when the shipped version is higher. A copy you have edited, or one with no checksum, is left alone. A failure is logged as `Failed to sync intelligence template {template_name}`. |

### Computing the metrics

`get_dashboard_data` appends one `summarize` step, one measure per metric row, to the source query's pipeline and runs it once as the current user. If there is no source or the source is not submitted, or an expression is malformed, the dashboard still returns its panels with `metrics_available` false and a reason (`No source query configured`, `Source query is not verified`, or the error text).

## Related pages

[Nakhoda Intelligence Metric](nakhoda-intelligence-metric.md), [Nakhoda Intelligence ML Operation](nakhoda-intelligence-ml-operation.md), [Nakhoda Dashboard Version](nakhoda-dashboard-version.md), [Nakhoda Verified Query](nakhoda-verified-query.md), [Nakhoda Intelligence Settings](nakhoda-intelligence-settings.md), [Reference](README.md).
