---
title: Nakhoda Intelligence Metric
order: 70
---

A **Nakhoda Intelligence Metric** is one headline number on a [Nakhoda Intelligence Template](nakhoda-intelligence-template.md): a label, an expression computed over the template's source query, how to format it, and an optional target. It is a child table (`metrics` on the template) with no controller behaviour of its own.

All the metrics of a template are computed together in one run: each row becomes one measure appended to the source query's pipeline, so adding a metric does not add a query.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Label | `label` | Data | Yes | Shown above the number. |
| Expression | `expression` | Data | Yes | A JSON expression tree over the source query's columns, for example `{"fn": "sum", "args": [{"col": "grand_total"}]}`. Nodes are `col` (a column), `lit` (a literal) and `fn` (a function with `args`). Stored as text and parsed when computed. |
| Format | `format` | Select | No | `Number`, `Currency`, `Percent` or `Date`. Default `Number`. |
| Target | `target` | Float | No | The value the metric is compared with. |
| Direction | `direction` | Select | No | `Higher Is Better` or `Lower Is Better`. Default `Higher Is Better`. Decides whether being above target is good. |

> **Unverified:** The DocType's own description of `expression` calls it "an ibis-compilable expression". The code parses it as the JSON expression tree shown above (`frappe.parse_json` in `api/dashboards.py`, node shapes in `engine/expression.py`). The tree format is documented here. Frappe's `Data` type holds a short value (140 characters by default), which limits how long an expression can be.

## Naming and type

- DocType: `Nakhoda Intelligence Metric` (module Nakhoda), a **child table** (`istable`).
- Parent: `Nakhoda Intelligence Template`, field `metrics`.

## Permissions

A child table has no permission rows of its own; access follows the parent. See [Nakhoda Intelligence Template](nakhoda-intelligence-template.md#permissions).

## Controller behaviour

None. A malformed expression does not block a save; it surfaces when the dashboard is computed, as `metrics_available: false` with the parser or engine error as the reason.

## Related pages

[Nakhoda Intelligence Template](nakhoda-intelligence-template.md), [Reference](README.md).
