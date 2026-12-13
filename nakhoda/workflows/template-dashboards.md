---
title: Template dashboards
order: 40
---

An Intelligence Template is a ready-made dashboard definition shipped inside the Nakhoda app: a source query, a list of metrics, a list of panels and, optionally, ML operations. Importing one copies it into your site as an editable `Nakhoda Intelligence Template` record. Templates exist so that a new site gets working finance, sales and inventory views without building queries by hand.

> **Unverified:** The code has no screen in the `/nakhoda` app that lists templates or renders a template dashboard. You reach them through Desk (`/app/nakhoda-intelligence-template`) and the API methods below. Check whether a Desk page lists them on your site.

## Shipped templates

Each template lives in `nakhoda/intelligence_templates/<folder>/` as `manifest.json` plus `template.json`. All six are version 1 and require the `erpnext` app.

| Folder | Title | Description | Source DocTypes |
|---|---|---|---|
| `customer` | Customer Intelligence | Customer segmentation, retention, and lifetime value | Sales Invoice, Customer |
| `financial` | Financial Analytics | Revenue, expenses, profit/loss and cash flow, with GL anomalies flagged automatically | GL Entry |
| `inventory` | Inventory Insights | Stock levels, turnover, and slow-moving items by warehouse | Bin, Stock Ledger Entry |
| `procurement` | Procurement Intelligence | Supplier performance, spend analysis, and cost outliers | Purchase Invoice |
| `production` | Production Analytics | Manufacturing efficiency and work order cost outliers | Work Order |
| `sales` | Sales Intelligence | Sales performance, customer insights and conversion, with a forecast on the trend | Sales Invoice |

Templates are found through the hook `nakhoda_intelligence_templates = "intelligence_templates"`, so other apps can ship their own. A template id has the form `{app}/{folder}`.

## List templates

Call `nakhoda.api.templates.get_intelligence_templates` (any logged-in user) for the library, or `list_dashboards` for the imported ones. The library output marks `update_available` when the shipped version is newer than your copy, and `customized` when your copy was edited.

## Import a template

1. Sign in as `Nakhoda Admin` or `System Manager`.
2. Call `nakhoda.api.templates.create_intelligence_template` (POST) with the template id, for example `nakhoda/sales`.
3. The call creates one shared copy per site, protected by a file lock. The copy is owned by `Administrator` and shared read-only with everyone.
4. It also creates and submits the template's `source_query` as a [verified query](verified-queries.md) so the dashboard reads through the same permission-checked path as Ask.

| Error | Meaning |
|---|---|
| Unknown intelligence template: {0} | The id is not in any app's `intelligence_templates` folder |
| Intelligence template {0} requires apps that are not installed: {1} | Install the missing app first |

## What a template holds

| Field | Purpose |
|---|---|
| `key`, `title`, `icon`, `color` | Identity and appearance |
| `source` | Link to the submitted `Nakhoda Verified Query` the dashboard reads |
| `metrics` | Child table **Nakhoda Intelligence Metric**: `label`, `expression`, `format` (Number, Currency, Percent or Date), `direction` (Higher Is Better or Lower Is Better) |
| `panels` | JSON list of panels, each with a chart type, a measure and a dimension |
| `ml` | Child table **Nakhoda Intelligence ML Operation** (for example a Holt-Winters `forecast` on `revenue`, 12 monthly periods) |
| `from_template`, `imported_version`, `imported_checksum` | Read-only provenance used for updates |

Permissions on the record: `System Manager` and `Nakhoda Admin` read, write, create and delete; `Nakhoda User` reads.

## Read dashboard data

| Method | Behaviour |
|---|---|
| `get_dashboard_data(dashboard_name)` | Runs the source pipeline plus one `summarize` with one measure per metric row (`m0`, `m1`, ...), limited to one row |
| `panel_data(dashboard_name, panel_id, limit=None)` | Runs one panel. A panel with a `query` uses `{"type":"source","table":{"type":"query","query_name":...}}`; otherwise it uses the template's `source` plus the metric expression |

Both are whitelisted and require read permission on the template. Failures do not raise: the method returns the exception text and writes an Error Log titled "Nakhoda: could not compute dashboard {name}". The reasons "No source query configured" and "Source query is not verified" mean the `source` link is empty or the query is still a draft.

## Updates after an upgrade

After every `bench migrate`, `sync_intelligence_template_updates` compares each imported copy with the shipped one. A pristine copy (checksum unchanged) is updated when the shipped version is higher. A copy someone edited is left alone, so local changes are never overwritten. A failure logs "Failed to sync intelligence template {name}".

`update_intelligence_template` (POST, administrators only) forces an update of one template.

## Verify

- Open `/app/nakhoda-intelligence-template` and find the imported record; `from_template` should read `nakhoda/<folder>`.
- Call `get_dashboard_data` with its name. The response should hold one value per metric.
- Open the linked verified query. It must be submitted.
