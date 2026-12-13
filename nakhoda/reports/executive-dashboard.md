---
title: Executive dashboard
order: 20
---

The Executive dashboard (**Overview** in the sidebar, route `/nakhoda/executive-dashboard`) gives a leader one screen for the whole company: headline figures, a health score, and the handful of metrics that are off target. It reads from the other dashboards' data, so every number can be traced to one of the pages in this section.

![Executive dashboard with health score, headline metrics and monthly revenue](../images/executive-dashboard-01-overview.png)

## Who uses it

Owners, finance directors and department heads. Access follows the departments you can read (below), so a sales manager sees the sales and customer sections and not payroll.

## Controls

| Control | Does |
|---|---|
| Period | `FISCAL_PERIOD_RANGES`: MTD, QTD, YTD (default), TTM, or a custom range |
| **Executive reports** | Opens `/nakhoda/executive-reports`; see [Executive reports](../workflows/executive-reports.md) |
| **Export** | Downloads `executive_dashboard_<period>_<date>.json` from the browser |
| **Refresh** | Recomputes. See [Shared controls](shared-controls.md) |

## What the page shows

| Block | What it shows |
|---|---|
| KPI strip | Up to six headline figures |
| Revenue by month | Monthly revenue for the period |
| **Needs attention** | "Metrics that are off or near target, with the target" |
| Health score, 0 to 100 | One company score |
| Health score by department, 0 to 100 | One score per department |
| Other metrics on target | The metrics that are fine, so you can confirm nothing is hidden |
| Customers, Operations, People | Sections for those domains. An unavailable domain says "Customer data is unavailable." or "Operations data is unavailable." |

Empty state: "No executive figures yet".

## How the numbers are computed

The endpoint is `nakhoda.api.intelligence.executive` with `get_executive_summary(period="YTD")`, backed by `intelligence/executive_intelligence.py`. It reads a cached roll-up (`get_cached_executive_summary`) and applies per-user filtering (`_scoped_rollup`).

**Red, amber, green.** Each metric is graded by `_rag(value, green, amber, reverse)`. Each KPI carries a direction:

| Direction | Metrics |
|---|---|
| Lower is better | churn_risk, stockout_rate, attrition_rate, aggregate_risk, credit_risk, operational_risk, compliance_risk |
| Neutral (not graded) | revenue, pipeline_value, inventory_value, headcount |
| Higher is better | The rest |

**Health score.** A department's score is the average of its metric scores, where green scores 100, amber 70 and red 30. The company score is the weighted mean of the departments that have data:

| Department | Weight |
|---|---|
| Financial | 0.25 |
| Sales | 0.20 |
| Customer | 0.15 |
| Operations | 0.12 |
| HR | 0.10 |
| Manufacturing | 0.10 |
| Risk | 0.08 |

A department with no data is listed in `unavailable_departments` and left out of the mean; the page shows "Health coverage: {0} of {1} departments" so you know how much of the company the score covers.

**Specific rules.** Inventory turnover uses the trailing twelve months whatever the period picker says. Stockout rate is `out_of_stock_count / total_skus`. A payroll figure with no Salary Slips is `None` (shown as no data), never 0.

> **Unverified:** The module is 1,371 lines. The individual KPI formulas beyond those above were not traced; for each KPI, follow its source dashboard page.

## Permissions

`frappe.has_permission` is checked on the department DocTypes (`_DEPARTMENT_DOCTYPE`). The per-department endpoints gate on the DocType of the department you request, so a user who can read only sales data cannot call it with `department="hr"` to read payroll. Without access: "Ask an administrator for executive dashboard access."
