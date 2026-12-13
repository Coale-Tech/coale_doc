---
title: Nakhoda Semantic Model
order: 50
---

A **Nakhoda Semantic Model** describes one DocType in business terms so that the agent can find the right tables for a question and use their columns correctly: what a row represents (its grain), a description, synonyms people use for it, and a per-column profile. One record exists per DocType. The agent's retrieval scores questions against these records; an administrator curates them to teach Nakhoda the company's vocabulary.

Records are created and refreshed by `semantic/curation.py:sync`; you curate them by editing the description, grain and synonyms. The fields marked read-only below are measured, not typed.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Document | `doctype_name` | Link (DocType) | Yes | The DocType described. Also the record name. Shown in the list view and used as a standard filter. |
| Label | `label` | Data | No | Display name; the title field. |
| Grain | `grain` | Data | No | What one row is, in a phrase (for example "one line on a sales invoice"). |
| Description | `description` | Small Text | No | What the DocType is for. Sent to the model as context. |
| Synonyms | `synonyms` | Small Text | No | Other names for it, separated by whitespace or commas. Weighted 3.0 in retrieval. |
| Fields | `fields` | Table (Nakhoda Semantic Field) | No | One row per column. See [Nakhoda Semantic Field](nakhoda-semantic-field.md). |
| Is Child Table | `is_child` | Check | No | Read-only. |
| Parent Documents | `parent_doctypes` | Small Text | No | Read-only. For a child table, the DocTypes that contain it. |
| Row Count | `row_count` | Int | No | Read-only. |
| Reporting Artifacts | `reporting_count` | Int | No | Read-only. Charts, cards and reports that point at this document; an input to retrieval ranking. |
| Empty Columns | `empty_column_count` | Int | No | Read-only. Columns this site never fills; they are left out of the description the model reads. |
| Token Cost | `token_cost` | Int | No | Read-only. What this table costs to put in front of the model, in the tokens retrieval spends against its budget. |
| Curated | `curated` | Check | No | Read-only. Maintained by `validate`: on when a person has changed the description or entered synonyms. |
| Source Checksum | `source_checksum` | Data | No | Read-only. Checksum of the last generated description, used to tell a person's edit from the generated text. |
| Generated On | `generated_on` | Datetime | No | Read-only. When the model was last generated or refreshed. |

Layout: the main section, a **Fields** section and a **Derivation** section holding the read-only measurements.

## Naming and type

- DocType: `Nakhoda Semantic Model` (module Nakhoda), standard, not submittable. Track changes is on.
- Naming: `field:doctype_name`. Rename is not allowed. Title field `label`.
- Child table: [Nakhoda Semantic Field](nakhoda-semantic-field.md) (`fields`).
- Linked DocTypes: `DocType`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |
| Nakhoda User | Yes |  |  |  |  |

Admin roles also have email, export, print, report and share; Nakhoda User also has email, export, print, report and share. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **`validate`** sets `curated`. It becomes `1` when the description is non-empty and its checksum (the first 16 characters of a SHA-256) differs from `source_checksum`, or when synonyms exist on the model or on any field row; otherwise `0`. An empty description does not count as an edit.
- **`on_update` and `on_trash`** clear the cached semantic index so the next question sees the change.
- **`sync(doctypes=None)`** (`semantic/curation.py`) upserts records. With no argument it refreshes every DocType that already has a record; it runs after `bench migrate`. It skips Single and virtual DocTypes and DocTypes that no longer exist. A **curated** record keeps its description and grain; the statistics are always refreshed. The `fields` rows are rebuilt and field synonyms are carried over by fieldname. It returns `{created, updated, preserved}` and saves with permissions bypassed.
- **Adding new DocTypes** is an explicit action (`api/semantic.py:regenerate`), not something `sync` does on its own.
- After migrate, `nakhoda.semantic.profile.enqueue_after_migrate` runs, and `nakhoda.semantic.profile.refresh` runs on the `daily_long` scheduler event.

## Related pages

[Nakhoda Semantic Field](nakhoda-semantic-field.md), [Nakhoda Metric](nakhoda-metric.md), [Nakhoda Agent Run](nakhoda-agent-run.md), [Reference](README.md).
