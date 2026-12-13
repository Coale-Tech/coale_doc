---
title: Operation grammar
order: 20
---

The grammar is the contract between a language model and the database. A model never writes SQL: it writes an ordered list of operations from a closed set of eleven, and each operation is validated before anything touches the database. This page lists every operation, its JSON shape, its rules and the error it produces. The source is `nakhoda/engine/operations.py` and `nakhoda/engine/expression.py`; `operations.py` states that the list is closed and that `custom_operation`, `sql` and `code` are a standing refusal.

## A pipeline

A pipeline is a JSON array of objects. Each object has a `type` key naming the operation.

```json
[
  {"type": "source", "table": "tabSales Invoice"},
  {"type": "filter", "where": {"fn": "eq", "args": [{"col": "docstatus"}, {"lit": 1}]}},
  {"type": "summarize",
   "by": [{"name": "customer", "expr": {"col": "customer"}}],
   "measures": [{"name": "total", "expr": {"fn": "sum", "args": [{"col": "base_net_total"}]}}]},
  {"type": "order_by", "keys": [{"expr": {"col": "total"}, "desc": true}]},
  {"type": "limit", "n": 10}
]
```

Structural rules (`validate_pipeline`), checked without a database:

| Rule | Error |
|---|---|
| The value is a list | `operations must be a list` |
| It is not empty | `a pipeline needs at least a source` |
| Each element is an object | `operations[i]: expected an object` |
| `type` is one of the eleven | `operations[i]: unknown operation 'x'. Admitted: [...]` |
| `source` appears first and only first | ``operations[i]: `source` must be the first operation and appear exactly once`` |
| An ML operation is last | `operations[i]: 'forecast' must be the last operation - a pipeline is SQL, then optionally one ML step, never SQL-ML-SQL ...` |

The shape is "SQL, then optionally one ML step". `split_pipeline` slices the ML operation off the end; the SQL prefix goes to the bridge and the ML step runs on the rows that come back.

Column existence cannot be checked without a table, so it is checked when the pipeline is compiled and run. Each operation says what it puts in scope, so a bad column reference fails at that step, naming it. After `summarize`, only the group keys and measures are in scope: a pipeline cannot read back through an aggregation to the raw grain.

## Table slot

`source.table` and `join.table` are one of:

| Form | Meaning |
|---|---|
| `"tabCustomer"` (non-empty string) | A physical table. |
| `{"type": "query", "query_name": "<name>"}` | Another stored query's result. The reference is by name, so editing the base query changes every query built on it. |

Errors: `table must be a non-empty string`; `a table object must be {'type': 'query', 'query_name': ...}, got ...`; `query_name must be a non-empty string`; `table must be a table name or a query reference, got ...`. Query composition is limited to `MAX_QUERY_DEPTH = 10`, and a cycle is refused.

## Named lists

`join.select`, `select.columns`, `summarize.by` and `summarize.measures` are named lists: arrays of `{"name": <string>, "expr": <expression>}`. Names must be non-empty strings and unique within the list. Errors: `expected a list`, `must not be empty`, `expected an object`, `name must be a non-empty string`, `duplicate name 'x'`.

## Query operations

| Operation | Keys | Rules |
|---|---|---|
| `source` | `table` | Must be first. Defines the grain. |
| `join` | `table`, `how` (`inner` or `left`, default `inner`), `left_on`, `right_on`, `select` | `left_on` and `right_on` are expressions and cannot aggregate (`a join key cannot be an aggregate`). `select` is a named list of the columns to bring in from the right table, and may be empty. A brought-in name that is already in scope is refused: `already in scope. Name the joined column something else - this pipeline does not merge namespaces.` |
| `filter` | `where` | Must be a boolean expression (`expected a condition, got ...`) and cannot contain an aggregate: `cannot filter on an aggregate. Summarize first, then filter the result - a post-aggregate filter is a separate step, not a HAVING clause.` |
| `select` | `columns` (named list, non-empty) | Chooses and renames columns. Cannot aggregate: `` `select` cannot aggregate; use `summarize` ``. |
| `summarize` | `by` (named list, may be empty), `measures` (named list, non-empty) | Every measure must aggregate (`... does not aggregate. Every measure must collapse rows, ...`). A group key cannot aggregate. A name cannot be both a key and a measure: `[...] named as both a group key and a measure`. |
| `order_by` | `keys`: non-empty list of `{"expr": <expression>, "desc": <bool>}` | `desc` defaults to false and must be a boolean. Through the bridge, a key that is a computed expression is refused (select it as a column first). |
| `limit` | `n` | A positive integer (not a boolean). The bridge refuses `n` above 1,000,000. |

`join` stays reviewable by someone who knows neither schema: `{"type": "join", "table": "tabCustomer", "how": "left", "left_on": ..., "right_on": ..., "select": [{"name": "customer_territory", "expr": {"col": "territory"}}]}` states which columns it takes and what to call them.

## ML operations

These cannot be expressed as SQL. They run on the rows the SQL prefix returned, through `engine/ml.py`, and require pandas and scikit-learn or statsmodels on the worker.

| Operation | Keys (defaults) | Validation | Output columns added |
|---|---|---|---|
| `forecast` | `column`, `date_column`, `periods`, `method` (`auto`, `holt_winters`, `linear`; default `auto`), `freq` (`D`, `W`, `M`, `Q`, `Y`; default `D`), `confidence` (default 0.95) | `column` and `date_column` non-empty strings; `periods` a positive integer; `confidence` in (0, 1). Needs at least 2 data points at run time. | Replaces the frame with one row per historical date plus one per forecast period: `date_column`, `column` (null on forecast rows), `forecast`, `forecast_lower`, `forecast_upper` (null on historical rows). Failure text: `forecast: needs at least 2 historical points, got N`. |
| `detect_anomalies` | `column`, `method` (`isolation_forest`), `contamination` (default 0.05) | `contamination` in (0, 0.5]. | `anomaly_score`, `is_anomaly` |
| `segment` | `id_column`, `date_column`, `value_column`, `method` (`rfm`), `clusters` (default 4) | The three columns are non-empty strings; `clusters` an integer of 2 or more. | `recency`, `frequency`, `monetary`, `segment` |
| `score` | `target`, `id_column`, `feature_columns`, `method` (`auto`, `logistic`, `gradient_boosting`; default `auto`) | `feature_columns` a non-empty list of non-empty strings; `target` is not one of them. Needs at least 10 labelled rows and at least 2 classes. | `id_column`, `target`, `score` |

An invalid value gives, for example, `operations[i].method: must be one of [...], got 'x'`.

## Expressions

Every expression is a JSON object with exactly one of three shapes:

| Shape | Example |
|---|---|
| Column | `{"col": "posting_date"}` |
| Literal | `{"lit": 1}`. Types: string, integer, float, boolean, null, date, datetime. |
| Function call | `{"fn": "sum", "args": [{"col": "base_net_total"}]}` |

A shorthand like `{"and": [...]}` is not valid. A live model once emitted it, which raised an uncaught error. That is why the validators raise a common base class, `GrammarError(ValueError)`, and why callers catch the base and not individual subclasses (see below).

### Functions (`FUNCTIONS`)

| Group | Functions |
|---|---|
| Aggregates | `count`, `count_distinct`, `sum`, `avg`, `min`, `max` |
| Arithmetic | `add`, `sub`, `mul`, `div` |
| Comparison | `eq`, `ne`, `gt`, `gte`, `lt`, `lte`, `in`, `is_null`, `is_not_null` |
| Logical | `and`, `or`, `not` |
| Scalar | `abs`, `coalesce`, `date`, `date_trunc` |

`avg` and `div` return float. `date_trunc` takes a literal unit as an argument: `year`, `quarter`, `month`, `week`, `day`, `hour`, `minute` or `second`.

Errors: `name() takes N argument(s), got M`; `unknown function 'x'. Admitted: [...]`; `no column 'x' in scope. Available: [...]`.

## Errors

| Class | Raised for |
|---|---|
| `GrammarError(ValueError)` (`engine/errors.py`) | Base class. Catch this. |
| `OperationError` | A malformed pipeline. |
| `ExpressionError` | A malformed expression. |
| `insights_bridge.TranslateError` | A valid pipeline the bridge cannot express in stock Insights. |
| `engine.dashboard.PatchError(ValueError)` | A malformed dashboard patch. |

`run_pipeline` converts a `GrammarError` into `frappe.ValidationError` with the title **Invalid pipeline**, so a caller watching for `frappe.ValidationError` sees all of them. The model-facing text of the error is the message in the tables above.

### What the bridge refuses

`insights_bridge.translate` accepts a pipeline the grammar accepts and still refuses some: any function not in the grammar; an ML operation (`... is not a query operation; run it on the rows the earlier operations return`); an `order_by` key that is not a column; a `limit` above 1,000,000; a column name stock Insights would rewrite (`... cannot be kept, stock Insights would write it ...`); an expression longer than 20,000 characters; and a join that would need the right table's column list. Hidden scratch columns it adds are prefixed `nkx_`. The data source name is `Site DB`.

## Dashboard patches

A second, smaller grammar edits a dashboard's panels (`engine/dashboard.py`). `PATCH_OPS` is `add_chart`, `set_filter` and `remove_item`. Layout keys are `x`, `y`, `w`, `h` and must be non-negative integers. Filter operators are `=`, `!=`, `>`, `>=`, `<`, `<=`, `between` (a two-element list) and `in` (a non-empty list). A removed item stays in `panels` with `removed: true`, so a revert restores the stored `Nakhoda Dashboard Version.prior_panels` verbatim. `NakhodaIntelligenceTemplate.apply_patch` and `revert` are gated by `frappe.only_for(["Nakhoda Admin", "System Manager"])`. Revert errors: `{0} does not belong to this dashboard`, `{0} has already been reverted`.

## Extending the grammar

The list is closed on purpose. `operations.py` notes that fourteen is the ceiling and that raw SQL and code operations are refused. A new operation means: add its name to `OPERATIONS` (and `ML_OPERATIONS` if it is not SQL), add its validation to `_validate_one`, add compilation to the retained ibis compiler, add translation to the bridge, and add gold pipelines and tests. It also changes the grammar text given to models (`nakhoda.bench.driver.grammar()`), which changes benchmark results; treat it as a design decision, not a patch.
