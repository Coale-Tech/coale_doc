---
title: Logs and error codes
order: 80
---

Nakhoda has no numeric error codes. Failures are identified by the **Error Log** title they are written under, by the `status` of a record, or by an exact message. This page lists where each kind of failure goes and quotes the messages the code produces, so you can search for them.

## Where to look

| Source | What it holds | How to find it |
|---|---|---|
| **Error Log** | Unhandled exceptions and the named failures below | Filter on **Method** or title: `Nakhoda ...` |
| **Scheduled Job Log** | Whether a scheduler job ran and failed | Filter on the method names in [Scheduled jobs](scheduled-jobs.md) |
| **Nakhoda Agent Run** | One row per question on the older manager path, with `status` `ok` or `error` and an `error` field | List view; see [Nakhoda Agent Run](../reference/nakhoda-agent-run.md) |
| **Flow Run**, **Flow Trigger** | Ask runs, domain-agent runs and the executive report triggers | Flow's own list views |
| **Executive Report** | The stored reports, sent or not | See [Executive Report](../reference/executive-report.md) |
| **Email Queue** | The outgoing mail of an executive report | Standard Frappe list |
| RQ worker logs | Jobs killed without an exception (out of memory) | The bench's `logs/worker*.log` |
| `frappe.logger("nakhoda")` | Informational lines such as `semantic curation sync: {done}` | The bench's `logs/nakhoda.log` |

## Error Log titles

| Title | Raised by | Meaning |
|---|---|---|
| `Nakhoda Intelligence: <label>` | `intelligence.utils.run` | An intelligence endpoint threw. The client got `{"status": "error"}`. `frappe.PermissionError` is **not** logged here; it propagates as HTTP 403. |
| `Nakhoda API Error` | `api.response.error(message, exc)` | An envelope function was given an exception to log. |
| `Nakhoda semantic profile refresh/curation failed` | After-migrate job | The post-migrate semantic scan or curation sync failed. Never blocks migrate. |
| `Nakhoda semantic curation sync failed` | `api.semantic.run_regenerate` | A regenerate job failed. Previous rows are intact. |
| `Nakhoda warehouse: tables missing on this site` | Warehouse sync | Registry tables that do not exist were skipped. |
| `Invalid Intelligence Template manifest` | Template discovery | A template folder has a bad `manifest.json`; message `Skipping template {app}/{folder}`. |
| `Failed to sync intelligence template {name}` | After-migrate template sync | One imported copy could not be updated; it was rolled back. |
| `Notebook kernel error`, `Notebook kernel unavailable` | `api.notebooks.run_cells` | The Docker notebook kernel failed or cannot start. |
| `Nakhoda: could not profile {name}` | Semantic profile scan | A table could not be read; the scan continued. |

## Grammar and pipeline errors

These come from `engine/operations.py`, `engine/expression.py` and `insights_bridge.py`. All are subclasses of `GrammarError` (`engine/errors.py`), which is the one class callers catch: a malformed expression and a malformed pipeline are the same event to a caller. A grammar refusal reaches the user as a `frappe.ValidationError` titled **Invalid pipeline**; the model is shown the same text so it can repair its query.

| Message (variable parts in braces) | Cause |
|---|---|
| `operations must be a list` | The `operations` value is not a JSON array. |
| `a pipeline needs at least a source` | The array is empty. |
| ``operations[i]: `source` must be the first operation and appear exactly once`` | `source` is missing, repeated or not first. |
| `operations[i]: expected an object` | An element is not a JSON object. |
| `unknown operation 'x'. Admitted: [...]` | The operation's `type` is not one of the eleven. |
| `must be the last operation - a pipeline is SQL, then optionally one ML step, never SQL-ML-SQL...` | An ML operation is followed by something else. |
| `already in scope. Name the joined column something else - this pipeline does not merge namespaces.` | A joined column collides with one already present. |
| `cannot filter on an aggregate. Summarize first, then filter the result - a post-aggregate filter is a separate step, not a HAVING clause.` | `filter.where` contains an aggregate. |
| `expected a condition, got ...` | `filter.where` is not boolean. |
| `` `select` cannot aggregate; use `summarize` `` | An aggregate inside `select`. |
| `unknown function 'x'. Admitted: [...]` | The function is not in the closed set. |
| `name() takes N argument(s), got M` | Wrong argument count. |
| `no column 'x' in scope. Available: [...]` | Unknown column. |
| `is not a query operation; run it on the rows the earlier operations return` | The bridge was handed an ML operation. |
| `stock Insights can order only by a column, so select the computed key as a column first` | `order_by` on a computed expression. |
| `cannot be kept, stock Insights would write it ...` | A column name stock Insights would rewrite. |
| `The bridge runs only as the signed-in user.` | `frappe.PermissionError`: the bridge was called with a user other than the session user. |

Further bridge refusals: a `limit` above 1,000,000 rows, an expression longer than 20,000 characters, and a join that needs a column list the bridge does not have. The full grammar is in [Operation grammar](../developer/operation-grammar.md).

Result limits: `Nakhoda Settings.max_rows` (default 100000) caps the rows returned; the answer then carries `truncated: true`. `notice` is `{"narrowed": true}` when Insights removed rows the user is not permitted to see, and `null` otherwise. Nakhoda does not report how many rows were removed.

## Permission and dashboard errors

| Message | Cause |
|---|---|
| `Unknown dashboard type: ...` | `frappe.ValidationError` from `authorize_dashboard`. |
| `Not permitted to read ..., which the ... dashboard is built from.` | `frappe.PermissionError`. The user cannot read one of the dashboard's DocTypes. |
| `Not permitted to view HR aggregate analytics` | The user lacks `HR Manager` or `HR User`. |
| `Not permitted to report on company X.` | The company filter is outside the user's permitted companies. |
| `Not permitted to report on any company.` | The user has no readable company. |
| `{0} does not belong to this dashboard` / `{0} has already been reverted` | Dashboard patch revert errors. |
| `No source query configured` / `No panel {0} on this dashboard` | `dashboards.panel_data`. |

## AI errors

See the [provider page](ai-providers-and-models.md) for the provider messages. In addition:

| Message | Source |
|---|---|
| `empty question` | `manager.ask` |
| `could not build the semantic index: {exc}` | `manager.ask` |
| `no model available` | `manager.ask` |
| `The model could not produce a query this engine can run ({detail})` | `manager.ask`, after the repair attempt failed |
| `no untried model for tier {tier}` | `manager.ask` |
| `Ask a question.` | `ai.ask.start` with no question |
| `AI is not set up. Add a model under Flow settings, then run migrate.` | `ai.ask.start` |
| `Ask needs the Flow User role. Ask your administrator to add it.` | `ai.ask.start` |
| `That answer does not exist.` | `ai.ask.answer` for an unknown run |
| `The answer did not finish ({status}).` | `ai.ask.answer` for a run that ended in a non-final status |
| `That answer ran no pipeline, so there is nothing to draw.` | `agent.run_chart` |
| `{0} is not an enabled Flow Model.` | `agents.set_model` |
| `Settings must be an object of field values.` / `Settings were not saved.` / `These fields cannot be saved here: {0}` | `business_settings.save_settings` |
| `{0} has no column {1}` | `semantic.save_model` |
| `Unknown model: {0}` | `model_ops.retrain` |
| `Intelligence template {0} requires apps that are not installed: {1}` / `Unknown intelligence template: {0}` | Template import |
| `Command is required for a Stdio server.` / `URL is required for a Streamable HTTP server.` | **Nakhoda MCP Server** validation |
| `elicitation expired or not found` | MCP plugin resume |
| `exceeded 10 MRTR rounds` | MCP plugin loop |
| `Refusing to strip DocTypes that hold rows (SPEC assumption 2): ...` | `strip_stock_doctypes` patch |
