---
title: Nakhoda Metric
order: 60
---

A **Nakhoda Metric** is a named, defined measure over one DocType: "Net Sales is the sum of `base_net_total` on Sales Invoice". It gives the agent a vocabulary of business terms with an owner and a written definition, so that "what were net sales" resolves to one agreed column and aggregate instead of whatever the model guesses.

Only **certified** metrics count. A metric becomes evidence for retrieval (its name and synonyms are matched against the question) when `certified` is on; an uncertified metric is a draft. The `definition` is prose for humans and is not scored.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Metric | `metric_name` | Data | Yes | The name; also the record name and title. |
| Document | `document` | Link (DocType) | Yes | The DocType the measure is computed over. |
| Fieldname | `fieldname` | Data | Conditional | The column to aggregate. Required for every aggregate except `Count`. |
| Aggregate | `aggregate` | Select | No | Options: `Sum`, `Count`, `Distinct Count`, `Average`, `Min`, `Max`. Default `Sum`. |
| Definition | `definition` | Small Text | Yes | What the measure means, in words, including what it excludes. |
| Filters | `filters` | Small Text | No | Conditions the measure always applies. For documentation: nothing compiles this field. |
| Grain | `grain` | Data | No | The level the measure is meaningful at. |
| Synonyms | `synonyms` | Data | No | Other names people use for it. |
| Steward | `steward` | Link (User) | No | The person who answers for the definition. |
| Certified | `certified` | Check | No | Default `0`. Needs a steward. |

## Naming and type

- DocType: `Nakhoda Metric` (module Nakhoda), standard, not submittable. Track changes is on.
- Naming: `field:metric_name`. Title field `metric_name`.
- Linked DocTypes: `DocType`, `User`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |
| Nakhoda User | Yes |  |  |  |  |

Admin roles also have email, export, print, report and share; Nakhoda User also has email, export, print, report and share. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

`validate` runs on every save.

| Title | Message | When |
|---|---|---|
| `Incomplete Measure` | `{metric_name} needs a column to {aggregate} over.` (for example `Net Sales needs a column to Sum over.`) | `aggregate` is anything but `Count` and `fieldname` is blank. |
| `No Steward` | `A certified measure needs a steward: someone answers for this definition.` | `certified` is on and `steward` is blank. |

`on_update` and `on_trash` clear the cached semantic index, so a change is seen by the next question.

## Related pages

[Nakhoda Semantic Model](nakhoda-semantic-model.md), [Nakhoda Verified Query](nakhoda-verified-query.md), [Reference](README.md).
