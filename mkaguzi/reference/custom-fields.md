---
title: Custom fields
order: 1000
---

Mkaguzi does not add custom fields to stock Frappe, ERPNext or HRMS DocTypes. The only Custom Field records it ships are two fields on its own [Audit GL Entry](audit-gl-entry.md) DocType. They are exported as fixtures (`mkaguzi/fixtures/custom_field.json`, module Mkaguzi) and are imported on every install and migrate.

## Custom fields on Audit GL Entry

| Field label | Fieldname | Type | Options | Inserted after | List view | Standard filter |
|---|---|---|---|---|---|---|
| **Engagement Reference** | `engagement_reference` | Link | -> `Audit Engagement` | `naming_series` | Yes | Yes |
| **Sampling Strategy** | `sampling_strategy` | Select | blank, `Random`, `Stratified`, `Judgmental`, `High-Risk Account`, `Period End` | `engagement_reference` | Yes | Yes |

## What the fields are for

- **Engagement Reference** ties a sampled General Ledger entry to the [Audit Engagement](audit-engagement.md) whose work it supports, so a reviewer can filter the GL samples of one engagement.
- **Sampling Strategy** records how the entry was selected. The GL sampling functions in the testing workflow use the same five values; see [Testing and sampling](../workflows/testing-and-sampling.md).

## Related pages

- [Audit GL Entry](audit-gl-entry.md)
- [GL Sample Review](../reports/gl-sample-review.md)
- [Hooks and events](../developer/hooks-and-events.md)
