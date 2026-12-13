---
title: Nakhoda Semantic Field
order: 55
---

A **Nakhoda Semantic Field** is one column of a [Nakhoda Semantic Model](nakhoda-semantic-model.md): its name, label, type, what values it may hold, which document it joins to, and any synonyms you add. It is a child table (the `fields` table on the semantic model) and has no controller behaviour of its own; the parent's `validate` reads its `synonyms` to decide whether the model is curated.

Rows are rebuilt from the live DocType each time the parent is synced. Only the `synonyms` you typed survive a rebuild, carried across by `fieldname`.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Fieldname | `fieldname` | Data | Yes | Column name on the table: what the generated query has to spell. |
| Label | `label` | Data | No | The column's label, often the only business word the schema carries. |
| Fieldtype | `fieldtype` | Data | No | Frappe fieldtype; it decides what the column can be compared with. |
| Domain | `domain` | Small Text | No | What values the column may hold, in the schema's own words: a Select's options verbatim, or a sentence describing a Link's target. Generated. |
| Join Target | `join_target` | Link (DocType) | No | For a Link column, the document it points at, the join the column makes possible. Generated. |
| Synonyms | `synonyms` | Data | No | Business words for this column that its name does not carry. Read as evidence for the parent document, exactly like the document's own synonyms. Only rows with synonyms change retrieval; the rest are there to be read. |
| Never Filled | `empty` | Check | No | Read-only. Generated. The site has never written a value in this column, so it is dropped from the description the model reads. A synonym on such a column buys nothing. |

## Naming and type

- DocType: `Nakhoda Semantic Field` (module Nakhoda), a **child table** (`istable`). Rows are named by Frappe and numbered in the parent (`idx`).
- Parent: `Nakhoda Semantic Model`, field `fields`.
- Linked DocTypes: `DocType` (through `join_target`).

## Permissions

A child table has no permission rows of its own; access follows the parent. See [Nakhoda Semantic Model](nakhoda-semantic-model.md#permissions).

## Controller behaviour

None. The controller holds only generated type annotations. The parent clears the semantic cache when saved, and `semantic/curation.py:sync` rebuilds the rows.

## Related pages

[Nakhoda Semantic Model](nakhoda-semantic-model.md), [Reference](README.md).
