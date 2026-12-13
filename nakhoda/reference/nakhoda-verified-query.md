---
title: Nakhoda Verified Query
order: 30
---

A **Nakhoda Verified Query** is a stored question together with the pipeline of operations that answers it, approved by a person. Submitting the document is the approval. A submitted query is the only thing Nakhoda will run without asking a model to write the query, which is why it is the trusted path: the answer is the same every time, it does not spend AI quota, and it works when AI is switched off.

The DocType sits at the start of three processes: the agent matches a typed question against submitted queries before it calls any model ([Nakhoda Agent Run](nakhoda-agent-run.md) records the match with `source` `verified`); a [Nakhoda Intelligence Template](nakhoda-intelligence-template.md) names one as its `source` and computes its metrics on top of it; and the API call `nakhoda.api.execute_verified` runs one by name.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Name shown in lists and links. |
| Question | `question` | Small Text | Yes | The plain-language question this query answers. Shown in the list view. This is the text the matcher compares a typed question against. |
| Data Source | `data_source` | Link (Insights Data Source v3) | Yes | The source the pipeline runs on. |
| Operations | `operations` | JSON | Yes | The pipeline: a list of operations in the engine's closed grammar. Checked on save (see below). |
| Notes | `notes` | Text | No | Free-text notes for reviewers. |
| Verified By | `verified_by` | Link (User) | No | Read-only. Set on submit. |
| Verified On | `verified_on` | Datetime | No | Read-only. Set on submit. |
| Rows Returned | `last_row_count` | Int | No | Read-only. Row count of the last execution. |
| Execution Time (Seconds) | `last_execution_time` | Float | No | Read-only. Precision 3. |
| Last Executed | `last_executed_on` | Datetime | No | Read-only. |
| Last Executed By | `last_executed_by` | Link (User) | No | Read-only. |

Layout: the main section, then **Verification** (`verified_by`, `verified_on`) and **Last Execution** sections. Once the document is submitted, Frappe locks every field; the `last_*` fields are written directly by the code, not through a save.

## Naming and type

- DocType: `Nakhoda Verified Query` (module Nakhoda), standard and **submittable**.
- Naming: hash. Title field `title`. Rename allowed.
- Linked DocTypes: `Insights Data Source v3`, `User`. Linked from `Nakhoda Agent Run.matched_verified_query` and `Nakhoda Intelligence Template.source`.
- Lifecycle: Draft (`docstatus` 0) is editable and never run; Submitted (1) is verified; Cancelled (2) is no longer matched. To change a verified query you cancel it and amend it, then submit the amendment.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes |
| Nakhoda Admin | Yes | Yes | Yes | Yes | Yes |
| Nakhoda User | Yes | Yes | Yes |  |  |

System Manager and Nakhoda Admin also have cancel, amend, email, export, print, report and share. Nakhoda User also has email, export, print, report and share, but **cannot submit, cancel or delete**, so a user can draft a query and an administrator approves it. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

### Validation on save

The `operations` value is parsed and checked against the pipeline grammar (`engine.operations.validate_pipeline`) every time the document is saved, so a draft cannot hold a pipeline the engine would refuse.

| Message | When |
|---|---|
| Title `Invalid pipeline`; the message is the grammar error | The pipeline breaks a grammar rule, for example an unknown operation type. |
| `Operations must be valid JSON: {0}` | `operations` cannot be parsed. |

### On submit

`verified_by` is set to the submitting user and `verified_on` to the current time.

### Running a query

`execute(limit=None)` is the only way the document runs.

| Message | When |
|---|---|
| `{0} has not been verified.` (raised as a permission error) | `docstatus` is not 1. A draft or cancelled query cannot run. |

Otherwise the pipeline runs **as the session user**: row-level and column permissions apply to the person asking, not to whoever verified the query. The response is the engine result plus `source: "verified"`, `question`, `verified_by` and `verified_on`. The `last_*` fields are then updated without changing the record's modified time; if that update fails, the failure is logged as `Nakhoda: could not record verified query execution` and the answer is still returned. `limit` follows the same rule as other runs (see `max_rows` on [Nakhoda Settings](nakhoda-settings.md)).

`execute_verified(query, limit)` requires read permission on the record.

### Matching a question

`agent/verified.match(question)` compares the typed question with the `question` of every submitted query. Both are lowercased, stripped of punctuation and have whitespace collapsed, and must then be **equal**. There are no embeddings and no fuzzy matching. The scan reads submitted queries without a permission check; the permission check happens when the matched query is executed.

### Templates

Importing an intelligence template creates and submits a verified query from the template's `source_query` (or reuses one with the same question), so a freshly imported dashboard has a verified source.

## Related pages

[Nakhoda Agent Run](nakhoda-agent-run.md), [Nakhoda Intelligence Template](nakhoda-intelligence-template.md), [Nakhoda Settings](nakhoda-settings.md), [Reference](README.md).
