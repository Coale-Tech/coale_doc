---
title: Permission model implementation
order: 30
---

Nakhoda never gives a user data the user could not open in Desk. There is no setting to turn that off (**Nakhoda Settings** deliberately has no "ignore permissions" field). How the rule is enforced depends on which of three layers a request goes through. This page describes each, so you know which one to change and which one a new endpoint must use.

For the roles an administrator assigns, see [Roles and permissions](../getting-started/roles-and-permissions.md).

## Layer 1: the bridge to stock Insights (primary path)

Ask, verified queries and template dashboards run through `insights_bridge.run`.

- It **only runs as the signed-in user**. If the user it is asked to run as differs from `frappe.session.user`, it raises `frappe.PermissionError("The bridge runs only as the signed-in user.")`.
- It builds an `Insights Query v3` document and calls its `.build()` as that user, with `cache=False`. Table, field and row permission are whatever stock Insights enforces for that user.
- Insights raises `NotPermitted` when the user may not read something. The bridge calls `forget_refusal` and passes the exception up. It never substitutes an empty result, because an empty answer would be indistinguishable from "no rows" (ADR 0001, D5).
- Rows removed by row-level rules are not counted. `run_pipeline` returns `notice = {"narrowed": true}` when Insights narrowed the result and `None` otherwise (ADR 0001, D6-B). The SPA's `PermissionNotice` component shows it.
- `use_live_connection` defaults to true.
- Nakhoda itself never reads rows with elevated rights on this path.

Because enforcement is delegated, the endpoints `api.run`, `api.validate`, `api.default_source`, `api.agent.ask` and `api.agent.get_answer` contain no explicit permission check. That is deliberate: they are outside `GUARDED_PREFIXES`.

## Layer 2: the retained ibis policy (benchmark and tests only)

`engine/permissions.py` is the second implementation, used by `engine/pipeline.py` and the benchmark. No production module calls it.

| Function | Behaviour |
|---|---|
| `FrappePolicy`, `UnrestrictedPolicy` | Policy objects. `UnrestrictedPolicy` is for tests and fixtures. |
| `permitted_resolver` | Wraps a connector's table resolver so every table is returned already filtered. |
| `row_filter` | Takes Frappe's `build_match_conditions()` SQL fragment and translates it with sqlglot into an ibis predicate. If a fragment cannot be translated, it yields an **empty table** (fail closed). |
| Child tables | Semi-joined to the parent on `parent` / `parenttype`, so a child row is visible only if its parent is. |
| `excluded_resolver`, `filters_applied`, `policy_for`, `for_connector` | Hide columns the user cannot see, report which filters ran, and choose the policy for a connector. `for_connector` reads `Connector.describes_doctypes` (a foreign schema has no `tabDocPerm` rules to apply). |

The connection used by this path is the ordinary Frappe database user, not a privileged one. The privilege that matters is removed in `permitted_resolver`, not by the connection.

## Layer 3: the intelligence permission layer

The ported dashboards run their own SQL and are guarded by `nakhoda/intelligence/permissions.py`, a **separate model** from layer 2.

### Row filtering

`permitted(t, doctype, extra_columns)` returns the table restricted to rows the user may read, as an unconditional, lazy `name IN (SELECT ...)`. A condition it cannot decide is treated as "filter". Administrator is **not** special-cased: the filter is applied the same way, which keeps the output of a given user the same on every path. Every direct read of a DocType in intelligence code is expected to go through it. The audit surface is about 239 direct-read sites; `tests/restricted_reader_registry.py` classifies endpoints as `ROW_SENSITIVE` or `ROW_INSENSITIVE` so a new reader that skips the layer fails a test.

`permission_tables()` also feeds the [DuckDB registry](../administration/warehouse-and-duckdb.md): the tables the filter reads are copied too.

### Dashboard authorisation

`authorize_dashboard(type)` requires read permission on **every** DocType in `DASHBOARD_DOCTYPES[type]`.

| Type | DocTypes that must all be readable |
|---|---|
| `financial` | Account, GL Entry, Payment Entry, Purchase Invoice, Sales Invoice |
| `sales` | Quotation, Sales Invoice, Sales Invoice Item |
| `procurement` | Purchase Invoice, Purchase Invoice Item, Purchase Order, Purchase Receipt, Purchase Receipt Item |
| `inventory` | Bin, Delivery Note, Delivery Note Item, Item, Item Reorder, Stock Ledger Entry |
| `production` | Job Card, Work Order |
| `customer` | Customer, Lead, Sales Invoice |
| `hr` | Appraisal, Attendance, Employee, Employee Checkin, Job Applicant, Leave Application, Salary Slip |
| `strategic_finance` | Account, Asset, Depreciation Schedule, Fiscal Year, GL Entry, Journal Entry, Journal Entry Account, Payment Entry, Purchase Invoice, Sales Invoice |
| `budget_variance` | Account, Budget, Department, GL Entry |

Failures:

| Exception | Message |
|---|---|
| `frappe.ValidationError` | `Unknown dashboard type: ...` |
| `frappe.PermissionError` | `Not permitted to read ..., which the ... dashboard is built from.` |
| `frappe.PermissionError` (type `hr` only) | `Not permitted to view HR aggregate analytics`, unless the user has `HR Manager` or `HR User`. Plain read on Employee is not enough because the ESS `Employee` role holds it. |

Company scoping: `permitted_company` raises `Not permitted to report on company X.`; `permitted_companies` raises `Not permitted to report on any company.`

### Caching under permissions

Cached dashboard payloads are keyed by user and by a 12-character hash of the user's roles and User Permissions, so a permission change gives the user a new key and no user can be served another's payload (see [Caching](../administration/caching.md)). `tests/test_no_global_cache.py` statically scans every `frappe.cache` call in the intelligence code and requires its key to derive from the scoped key or the session user. The fork it replaces had two leaks: a compiled-SQL key built from `str(expr)`, which ibis truncates at 80 characters, and a dashboard cache with no user in the key.

## Endpoint guards

`tests/test_endpoint_guard.py` fails the build if:

- any whitelisted function sets `allow_guest=True` (`NoAllowGuest`);
- a function under `GUARDED_PREFIXES = ("nakhoda.api.intelligence", "nakhoda.api.ai_settings")` has no guard call. `DELEGATES` (functions allowed to rely on a callee's guard) is empty.

The guard calls the test recognises are `frappe.has_permission`, `frappe.permissions.has_permission`, `frappe.only_for`, `authorize_dashboard`, `permissions.authorize_dashboard`, `authorize`, a document's `check_permission`/`has_permission`, and (per the test's docstring) `frappe.get_list`. New endpoints in those packages must contain one.

Admin-only features use the role pair `["Nakhoda Admin", "System Manager"]` (`ADMIN_ROLES` in `api/notebooks.py` and the template doctype).

## Roles at a glance

| Role | Where it is used |
|---|---|
| `System Manager`, `Nakhoda Admin` | Full rights on settings, spaces, MCP servers, templates, agent runs; notebook execution; template import; dashboard patches. |
| `Nakhoda User` | Read on spaces, templates, semantic models; read/create on agent runs and verified queries. |
| `Nakhoda Intelligence` | Gate for the dashboard chat (`CHAT_ROLE`) and read on **AI Usage Log**. |
| `Insights User` | Declared in `fixtures/role.json` with desk access off; read on **AI Usage Log**. |
| `Flow User` | Required by Frappe Flow to start an Ask run. |
| `HR Manager`, `HR User` | Required, in addition to DocType read, for the `hr` dashboard. |

> **Unverified:** whether `Nakhoda Admin`, `Nakhoda User` and `Nakhoda Intelligence` are created automatically. The only role in `fixtures/role.json` is `Insights User`; the others are referenced by DocType permissions, which Frappe creates on DocType import if absent.
