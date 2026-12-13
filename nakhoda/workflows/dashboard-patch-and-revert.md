---
title: Dashboard patch and revert
order: 50
---

A patch is a small, reviewable change set applied to an imported template dashboard: add a chart, set a filter, remove an item. Nakhoda stores the previous panels with every patch, so an administrator can undo it. This replaces editing the panel JSON by hand.

> **Unverified:** No screen in the `/nakhoda` app drives this loop in the code at HEAD. The Inspector's **Edit & re-run** control is not connected to it. You use the API methods below, or an agent that calls them.

## Before you start

- Only `Nakhoda Admin` or `System Manager` can apply or revert (`frappe.only_for`).
- The dashboard must be an imported [template dashboard](template-dashboards.md).

## Apply a patch

Call `nakhoda.api.dashboards.apply_dashboard_patch(dashboard_name, ops, thread_turn=None)`. `ops` is a non-empty list; each item has an `op`:

| `op` | Required keys | Optional keys |
|---|---|---|
| `add_chart` | `chart_type`, `query`, `layout` | `dimension`, `measure`, `title` |
| `set_filter` | `i` (item), `column`, `operator`, `value` | |
| `remove_item` | `i` | |

Rules:

- `layout` must be an object with exactly the keys `x`, `y`, `w`, `h`, all non-negative integers.
- `operator` is one of `=`, `!=`, `>`, `>=`, `<`, `<=`, `between`, `in`, `not in`.
- New panels receive ids `chart_N`. Shipped panels are stamped `panel_N` on first normalisation.
- `remove_item` marks the item as `removed: True` and leaves it in place, so the layout does not shift.

Typical validation messages: "patch: must be a non-empty list of ops", "ops[i].op: must be one of ['add_chart', 'set_filter', 'remove_item'], got ...", "...layout: must be an object with exactly 'x','y','w','h'", "...no item '...' on this dashboard".

## What the system does

1. The patch is validated and a **diff** is computed. Each diff row has `i`, `title`, `state` (`added`, `will_change` or `removed`), `field` and `op`.
2. A read-only `Nakhoda Dashboard Version` row is written with `dashboard`, `applied_by`, `applied_on`, `patch_ops`, `diff` and `prior_panels`.
3. The dashboard's `panels` are updated with `db_set`.
4. If `thread_turn` names a `Nakhoda Thread Turn`, its `applied_version` is set to the new version row.

## Revert a patch

Call `nakhoda.api.dashboards.revert_dashboard_patch(dashboard_name, version_name)`. It restores `prior_panels` exactly, sets `reverted`, `reverted_by` and `reverted_on` on the version row, and clears `Nakhoda Thread Turn.applied_version` for that version.

| Error | Meaning |
|---|---|
| {0} does not belong to this dashboard | The version row is for another dashboard |
| {0} has already been reverted | A version can be reverted once |

The revert restores the snapshot taken before that patch (`prior_panels`) verbatim. It does not undo later patches selectively.

## Verify

- Call `panel_data` on the new panel id, or open the template record and compare `panels` before and after.
- Open the `Nakhoda Dashboard Version` rows (`/app/nakhoda-dashboard-version`) and check `diff` matches what you intended.
