---
title: Nakhoda Intelligence ML Operation
order: 75
---

A **Nakhoda Intelligence ML Operation** is one machine-learning step attached to a [Nakhoda Intelligence Template](nakhoda-intelligence-template.md): a forecast, an anomaly scan, a segmentation or a score over a column of the template's data. It is a child table (`ml` on the template) with no controller behaviour of its own.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Operation | `operation` | Select | Yes | Options: `forecast`, `detect_anomalies`, `segment`, `score`. These are the engine's machine-learning operations (`engine/operations.py`). |
| Column | `column` | Data | No | The column the operation reads. |
| Params | `params` | JSON | No | Operation-specific settings, checked by the engine when the operation runs. The shipped sales template uses `column`, `date_column`, `method`, `periods`, `freq` and `confidence`. |

> **Unverified:** I found no code that runs these rows from a template (see the note on [Nakhoda Intelligence Template](nakhoda-intelligence-template.md)). The engine does run the same operation names as the last step of a pipeline.

## Naming and type

- DocType: `Nakhoda Intelligence ML Operation` (module Nakhoda), a **child table** (`istable`).
- Parent: `Nakhoda Intelligence Template`, field `ml`.

## Permissions

A child table has no permission rows of its own; access follows the parent. See [Nakhoda Intelligence Template](nakhoda-intelligence-template.md#permissions).

## Controller behaviour

None. `params` is not validated on save.

## Related pages

[Nakhoda Intelligence Template](nakhoda-intelligence-template.md), [Reference](README.md).
