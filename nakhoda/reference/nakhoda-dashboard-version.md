---
title: Nakhoda Dashboard Version
order: 80
---

A **Nakhoda Dashboard Version** is the undo record for a change to a [Nakhoda Intelligence Template](nakhoda-intelligence-template.md): the operations that were applied, the diff they produced, and a copy of the panels as they were before. The converse agent can only *propose* a dashboard change ([Nakhoda Thread Turn](nakhoda-thread-turn.md) holds the proposal); when a person applies it, a version is written, and reverting restores the saved panels exactly.

Rows are created by `NakhodaIntelligenceTemplate.apply_patch` with permissions bypassed. You do not create them by hand: the DocType is `in_create` and every field is read-only.

## Fields

All fields are read-only.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Dashboard | `dashboard` | Link (Nakhoda Intelligence Template) | Yes | The dashboard that was changed. |
| Applied By | `applied_by` | Link (User) | Yes | Who applied the patch. |
| Applied On | `applied_on` | Datetime | Yes | |
| Patch Ops | `patch_ops` | JSON | No | The operations applied: a list of `add_chart`, `set_filter` and `remove_item`. |
| Diff | `diff` | JSON | No | One row per affected item: `i` (item), `title`, `state` (`added`, `will_change` or `removed`) and `field`. |
| Prior Panels | `prior_panels` | JSON | No | The panels before the patch. A revert writes this back unchanged. |
| Reverted | `reverted` | Check | No | Default `0`. |
| Reverted By | `reverted_by` | Link (User) | No | |
| Reverted On | `reverted_on` | Datetime | No | |

Layout: a **Patch** section (`patch_ops`, `diff`, `prior_panels`) and a **Revert** section.

## Naming and type

- DocType: `Nakhoda Dashboard Version` (module Nakhoda), standard, not submittable. Naming: hash.
- Linked DocTypes: `Nakhoda Intelligence Template`, `User`. Linked from `Nakhoda Thread Turn.applied_version`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |
| Nakhoda User | Yes |  |  |  |  |

Admin roles also have email, export, print, report and share; Nakhoda User also has email, export, print and report. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller has no validation. Behaviour comes from the template's two admin-only methods:

- **Apply** (`apply_patch`) validates the operations against the closed grammar (`add_chart`, `set_filter`, `remove_item`), inserts this record, then updates the dashboard's `panels`. A bad operation is refused before anything is written.
- **Revert** (`revert(version_name)`) writes `prior_panels` back verbatim without changing the dashboard's modified time, and sets `reverted`, `reverted_by` and `reverted_on`. It refuses with `{0} does not belong to this dashboard` or `{0} has already been reverted`. `api.dashboards.revert_dashboard_patch` also clears `applied_version` on every thread turn that pointed at the version.
- The API wrapper `apply_dashboard_patch(dashboard_name, ops, thread_turn)` records the version on the turn.

## Related pages

[Nakhoda Intelligence Template](nakhoda-intelligence-template.md), [Nakhoda Thread Turn](nakhoda-thread-turn.md), [Reference](README.md).
