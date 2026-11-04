---
title: Site Profitability
order: 70
---

**Site Profitability** estimates, for each client site, the revenue earned from checked-out deployments in a period, the labour cost of the guards who worked them, and the resulting margin. It answers "which contracts make money" from operational data alone.

It is a Script Report on [Guard Deployment](../reference/guard-deployment.md), using the post rates on [Guard Post](../reference/guard-post.md) and the Cost to Company (CTC) field of Employee. It estimates revenue; it does not read Sales Invoices. Compare it with [Billing Exceptions](billing-exceptions.md), which checks what was actually invoiced.

## Who uses it

- Country managers and regional directors reviewing contract profitability.
- Finance and account managers preparing contract renewals (see [Contract Expiry](contract-expiry.md)).

Access is granted to **GuardForce Ops Manager**, **GuardForce Country Manager**, **GuardForce Regional Director** and **GuardForce Admin** (from `site_profitability.json`, `roles`).

## Filters

| Filter | Fieldname | Type | Required | Default | Description |
|---|---|---|---|---|---|
| **Company** | `company` | Link → Company | No | none (all companies) | Matches `Client Site.company`. |
| **From Date** | `from_date` | Date | No | First day of this month | `Guard Deployment.date` on or after. |
| **To Date** | `to_date` | Date | No | Last day of this month | `Guard Deployment.date` on or before. |

Always set both dates. The revenue query tolerates a missing date, but the cost estimate does not (see below): with an empty date the cost column is `0` and the margin is overstated.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Client Site** | `client_site` | Link → Client Site | One row per site. |
| **Customer** | `customer` | Link → Customer | `Client Site.customer`. |
| **Company** | `company` | Link → Company | `Client Site.company`. |
| **Total Deployments** | `total_deployments` | Int | Count of `Checked-Out` deployments of the site in the period. |
| **Total Hours** | `total_hours` | Float | Sum of check-out minus check-in, in **whole hours per deployment** (see below). |
| **Revenue** | `revenue` | Currency | Estimated billing, see below. |
| **Cost** | `cost` | Currency | Estimated labour cost, see below. |
| **Margin** | `margin` | Currency | Revenue − Cost. |
| **Margin %** | `margin_pct` | Percent | Margin ÷ Revenue × 100; 0 when revenue is 0. |

Rows are ordered by revenue, highest first. The report has a **total row** (`add_total_row = 1`): Frappe sums Deployments, Hours, Revenue, Cost and Margin, and shows the **average** of the Margin % rows (a simple average, not weighted by revenue).

## How numbers are calculated

**Which deployments count.** Only status `Checked-Out`, in the date range, grouped by site.

**Total Hours.** `TIMESTAMPDIFF(HOUR, check_in_time, check_out_time)` per deployment, then summed. MySQL truncates to whole hours, so a 11 h 58 min shift counts 11 hours and a deployment that lasted 40 seconds counts 0. These hours can therefore differ from `delivered_hours` on the deployments (which are rounded to 2 decimals) and from [Delivered Hours Summary](delivered-hours-summary.md).

**Revenue.** For each deployment the rate is found on the Guard Post child row of the Client Site whose **Post Name** equals the deployment's `guard_post`:

- rate = **Negotiated Rate** if it is non-zero, otherwise **Standard Rate**;
- if the post's **Billing Type** is `Hourly`: revenue = whole hours × rate;
- any other billing type (`Monthly`, `Per-Shift`): revenue = the rate **once per deployment**, regardless of hours. For a `Monthly` post this means the whole monthly rate is counted for every deployment day, so the figure is only meaningful for `Hourly` and `Per-Shift` posts. [Inference from the SQL; the controller does not special-case Monthly.]
- if no Guard Post row matches the deployment's post name, the deployment contributes no revenue (it is still counted in Deployments and Hours).

Overtime rate (`overtime_rate` on the post) is not used.

**Cost.** For each site row the report runs a second query: for every employee who has checked-out deployments at that site in the date range, `daily cost = Employee CTC ÷ 30`, and cost = daily cost × the number of that employee's deployments at the site. An employee with no CTC contributes 0. The `ctc` field is the stock "Cost to Company (CTC)" field on Employee. The estimate ignores overtime, allowances, shift length (a night and a day shift cost the same) and months that do not have 30 days. If either date filter is empty the query's `BETWEEN` receives `NULL`, matches nothing and cost is 0.

## Worked example from the sandbox

Sandbox data for November 2026 (screenshot below), site "DOCS Westlands Business Park": 5 deployments, 58 hours, revenue Sh 25,880.00, cost Sh 6,266.67, margin Sh 19,613.33, margin 75.78 % (19,613.33 ÷ 25,880). The second site has 3 deployments, 23 hours, revenue Sh 14,000.00, cost Sh 5,300.00, margin Sh 8,700.00 (62.14 %). The total row shows 8 deployments, 81 hours, revenue Sh 39,880.00, cost Sh 11,566.67, margin Sh 28,313.33 and a margin of 68.96 %, the average of 75.78 and 62.14.

For the same sandbox period, for instance, a checked-out Hourly post with standard rate 400 and a 06:00 to 18:30 shift counts 12 whole hours and bills 4,800; a Per-Shift post with rate 4,800 bills 4,800 for the deployment whatever its duration.

## Screenshot

![Site Profitability for November 2026 showing two sites and a total row](../images/site-profitability-01-report.png)

The Margin % column is cut off at the right edge of the capture; scroll the report to see it.

## Export and scheduling

Use **Menu → Export** (Excel or CSV) or **Print / PDF**. For a monthly e-mail create an **Auto Email Report** and set all three filters. Run it as a normal report: it is not a Prepared Report, and the per-site cost query means execution time grows with the number of sites.

## Related

- [Guard Post](../reference/guard-post.md) (billing type and rates), [Client Site](../reference/client-site.md), [Guard Deployment](../reference/guard-deployment.md)
- [Billing Exceptions](billing-exceptions.md), [Reports overview](README.md)
