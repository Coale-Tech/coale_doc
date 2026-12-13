---
title: Verified queries
order: 30
---

A verified query is a saved pipeline that someone accountable has checked and submitted. When a user's question is the same as the saved question, Ask returns the saved result with no model call. Use verified queries for the figures that must never vary between askers, such as month-end revenue or open receivables.

## Before you start

| Need | Detail |
|---|---|
| Role to author | `Nakhoda User` can read, write and create a draft. Only `Nakhoda Admin` or `System Manager` can submit, cancel and amend |
| A data source | `data_source` is a link to an Insights Data Source v3 and is required |
| A pipeline | A JSON list of operations in the closed grammar (see [Query engine and warehouse](query-engine-and-warehouse.md)) |

The split between author and approver is deliberate: anyone on the team may propose a query, but only an administrator can make it the official answer.

## Create and submit

1. Open `/app/nakhoda-verified-query/new`.
2. Fill in the fields:

   | Field | Notes |
   |---|---|
   | `title` | Required. Describes the query for people |
   | `question` | Required. The exact question the query answers. Ask matches on this text |
   | `data_source` | Required link |
   | `operations` | Required JSON. Must validate against the grammar |
   | `notes` | Free text for reviewers |

3. Save. Validation runs `validate_pipeline`. A bad pipeline fails with the grammar message; broken JSON fails with "Operations must be valid JSON: {0}".
4. As an administrator, review the pipeline and submit. On submit the system stamps `verified_by` and `verified_on`.

The read-only fields `last_row_count`, `last_execution_time`, `last_executed_on` and `last_executed_by` are updated each time the query runs.

## How Ask matches

`nakhoda.agent.verified.match` normalises case, punctuation and whitespace and compares whole strings for equality. Only submitted records (`docstatus == 1`) are considered; drafts and cancelled records are skipped. "What is our revenue this month?" and "what's our revenue this month" match; "revenue this month" does not.

Write the `question` the way people ask it, and create one record per common phrasing.

## Run a query from the API

| Method | Purpose |
|---|---|
| `nakhoda.api.execute_verified(query, limit)` | Run a submitted verified query by name |
| `nakhoda.api.run` | Run a pipeline supplied by the caller |
| `nakhoda.api.validate` | Check a pipeline; returns `{valid, error}` |
| `nakhoda.api.default_source` | The default data source |

Execution runs as the asking user, so row permissions apply. The result carries `source: "verified"`, the `question`, `verified_by` and `verified_on`.

If the document is not submitted, `execute` refuses with a `PermissionError`: "{doctype} has not been verified."

## Verify

- Open the submitted record and run it from the API; check `last_row_count` updates.
- Ask the exact question in **Ask**. The badge must read **Verified** and the title "Matched verified query".
- Turn AI off by disabling the Flow Model: the verified question must still answer.

## Errors

| Message | Fix |
|---|---|
| Invalid pipeline | The pipeline used an operation or expression outside the grammar |
| Operations must be valid JSON: {0} | Fix the JSON syntax in `operations` |
| {doctype} has not been verified. | Submit the record first |
