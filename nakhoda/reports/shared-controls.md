---
title: Shared controls
order: 10
---

Every Intelligence dashboard shares one shell, one set of period pickers and one caching layer. Reading this page once saves repeating the same explanation on fifteen others.

## The dashboard shell

Each page is built from `IntelligenceDashboardShell`. It provides the title, a measure line, a period picker, a **Refresh** button, an **Export** button where the page has one, and the states below.

| State | What you see |
|---|---|
| Warming | "Preparing your dashboard". The server has no cached copy and is computing it |
| No permission | A hint of the form "Ask an administrator for ... read access." Each page names the data it needs |
| No data | A named empty state such as "No executive figures yet" |
| Unavailable | A section that cannot be computed says so ("Customer data is unavailable.") rather than showing 0 |

A figure that cannot be measured is shown as a dash or "Not measured yet". It is never replaced by 0.

## Period pickers

Each dashboard uses one of four vocabularies.

| Set | Values | Used by |
|---|---|---|
| Rolling windows (`DEFAULT_DATE_RANGES`, server parameter `date_filter`) | 7d, 30d, 90d, 3m, 12m, 24m, 1y to 3y, ytd, fy, all, or `custom:<start>:<end>` | [Revenue and customers](revenue-and-customers.md), [Inventory](inventory.md), [Procurement](procurement.md). Default 12m |
| Finance set (`FINANCE_DATE_RANGES`) | Starts with `fy` (This Fiscal Year, taken from your Fiscal Year record), then MTD, QTD, YTD, TTM | [Finance](finance.md) |
| Fiscal periods (`FISCAL_PERIOD_RANGES`) | MTD, QTD, YTD, TTM, plus custom | [Executive dashboard](executive-dashboard.md) (default YTD), [People](people.md) and [Marketing and CRM](marketing-and-crm.md) (default TTM), [Manufacturing](manufacturing.md) (default YTD) |
| Tax set | Last 3 Months (`3m`), Last 6 Months (`6m`), Last 12 Months (`12m`), Current FY (`fy`), or `custom:` | [Tax](tax.md). Anything else is read as `fy` |

For a custom range the picker refuses an end date before the start date: "End date must be on or after the start date." Pricing and Risk have no picker; their window is fixed.

## Refresh and caching

Dashboard payloads are computed on the server by `cached_run` (`intelligence/utils.py`):

1. The permission check runs first on every request, cached or not.
2. The cache key is scoped by user and by a hash of your roles and User Permissions. If an administrator changes your access, you land on a fresh key.
3. A hit is returned immediately. A miss enqueues a background job (de-duplicated by `job_id`) and answers `{"status": "warming"}`; the page shows "Preparing your dashboard".
4. Entries live 24 hours (`CACHE_TTL = 24 * 3600`).
5. A key that fails three times (`_MAX_ATTEMPTS = 3`) stops retrying until someone presses **Refresh**.
6. **Refresh** keeps serving the existing payload while the new one is computed, so the page never blanks.
7. Errors are never cached.

Outside a web request (scheduled jobs, `bench execute`) the payload is computed inline.

Two things warm the cache for you:

| Mechanism | Detail |
|---|---|
| Cron `0 6,13 * * *` | `intelligence.utils.refresh_dashboard_caches` recomputes the dashboards people actually opened (a demand log), each as that user. Entries older than `_DEMAND_MAX_AGE` or for disabled users are dropped, up to `_WARM_BATCH` per run |
| Manual | `bench --site SITE execute nakhoda.intelligence.utils.warm_all`, with optional `--kwargs "{'users': 'a@x.com'}"` |

> **Code mismatch:** the docstring of `refresh_dashboard_caches` says "Hourly". `hooks.py` schedules it twice a day, at 06:00 and 13:00 server time.

## Drill-down

Many figures open a drill-down dialog (`useDrillDown`, `IntelligenceDrillDown`) that lists the underlying records through a `get_*_detail` endpoint (`get_finance_detail`, `get_tax_detail`, `get_ml_detail` and similar). Drill-down reads as you: it returns only rows you may read, and `narrowed.py` records when rows were removed for permissions.

## Permissions

`intelligence/permissions.py` enforces these rules for every dashboard:

| Rule | Detail |
|---|---|
| `authorize_dashboard(dashboard_type)` | Refuses a caller who cannot read every DocType the dashboard is built from. Financial: Account, GL Entry, Payment Entry, Purchase Invoice, Sales Invoice. Sales: Quotation, Sales Invoice, Sales Invoice Item. Procurement, Inventory, Production, Customer and HR have their own lists |
| `readable_columns` | A column you may not read is removed from the result, or raises if **Fail On Unreadable Columns** is on in **Settings** |
| `permitted_companies` / `permitted_company` | Rows are limited to the companies your User Permissions allow |
| HR aggregates | Require the role `HR Manager` or `HR User` in addition to DocType read; see [People](people.md) |

> **Unverified:** the list of DocTypes per dashboard type in `DASHBOARD_DOCTYPES` was read partly; where the list was cut it is not repeated here.

## Labels on charts

| Label | Meaning |
|---|---|
| AC | Actual |
| FC | Forecast |
| PY | Prior year (the same period a year earlier) |
| PL | Plan or budget |
| ΔPY, ΔPL | Actual less prior year, actual less plan |

Forecast bands carry a lower and upper bound and a confidence word. A forecast with too little history falls back to the historical mean or is withheld with a reason; the thresholds are on each dashboard page.

## Export

Only some pages export. The **Executive dashboard** has **Export**, which downloads a JSON file in the browser (`executive_dashboard_<period>_<date>.json`). Others use drill-down tables. See [Board presentations](board-presentations.md) and [Executive reports](../workflows/executive-reports.md) for decks and PDFs.
