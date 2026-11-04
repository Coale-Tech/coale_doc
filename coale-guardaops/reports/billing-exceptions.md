---
title: Billing Exceptions
order: 10
---

**Billing Exceptions** lists guard posts that have completed work (Guard Deployments in status `Checked-Out`) in a date range but for which no Sales Invoice line appears to exist. It is the control report for the month-end billing run: anything it lists is revenue that has been delivered and not yet invoiced.

It is a Script Report on [Guard Deployment](../reference/guard-deployment.md) (`ref_doctype` is Guard Deployment, `report_type` is Script Report). It is pinned on the **GuardForce Operations** workspace under *Reports*.

## Who uses it

- Billing and finance staff reconciling delivered work against invoices at month end.
- Operations managers checking that a newly added site or post is actually being invoiced.

The Report record grants access to two roles only: **GuardForce Ops Manager** and **GuardForce Admin** (from `billing_exceptions.json`, `roles`). System Manager can also open it because System Manager sees every report.

## Filters

| Filter | Fieldname | Type | Required | Default (Desk) | Description |
|---|---|---|---|---|---|
| **From Date** | `from_date` | Date | No | First day of the current month | Start of the range, compared with `Guard Deployment.date` (inclusive). |
| **To Date** | `to_date` | Date | No | Last day of the current month | End of the range (inclusive). |

If a caller runs the report without a value (for example an Auto Email Report with empty filters), the Python falls back to **today** for both dates, so the range is a single day. The Desk form always supplies the month defaults shown above.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Exception Type** | `type` | Data | Always the literal `Unbilled Deployments`. It is the only exception type the report implements. |
| **Client Site** | `client_site` | Link → [Client Site](../reference/client-site.md) | Site of the unbilled deployments. |
| **Guard Post** | `guard_post` | Data | Post name as stored on the deployment (the post name from the site's [Guard Post](../reference/guard-post.md) table). |
| **Details** | `details` | Data | The text `<n> deployments not yet invoiced`, where `<n>` is the number of matching deployments for that site and post. |

One row is produced per (client site, guard post) pair. There is no total row (`add_total_row` is `0`).

## How numbers are calculated

The report runs one query on `tabGuard Deployment`:

1. Select deployments with `status = 'Checked-Out'` and `date` between the two filters.
2. Keep a deployment only if **no** row exists in `tabSales Invoice Item` whose `description` contains both the deployment's guard post name **and** its client site name (two `LIKE '%…%'` tests).
3. Group by client site and guard post and count the deployments.

Points that follow from this logic and that you must keep in mind when reading the result:

- **The match is on text, not on a link.** There is no foreign key from an invoice line to a deployment. A line counts as "billing" the post if its description mentions the post and the site. The description format that the billing function [`generate_invoices`](../administration/api-reference.md) writes is `<guard post> at <client site> - <date>`, so invoices produced by it are recognised.
- **The invoice date is not compared.** If any invoice item that ever mentioned that post and site exists, every checked-out deployment of that post and site in the range is treated as billed, even when the invoice covers a different month. A site/post that was invoiced once in the past will therefore stop appearing in this report.
- **Invoice status is not checked.** Draft, cancelled and unpaid invoice items all count as billed.
- **Only `Checked-Out` deployments are counted.** Scheduled, Checked-In, No-Show and Relieved deployments are ignored.
- Invoices that you type by hand with a description that does not contain both names are not recognised, and their deployments keep appearing.

> **Known issue:** the app's own billing function `coale_guardaops.api.billing.generate_invoices` currently fails with `Unknown column 'reference_name'` and nothing in Desk calls it, so in practice every checked-out deployment appears here until you invoice it manually. See [Troubleshooting](../administration/troubleshooting.md#known-issues).

## Screenshot

![Billing Exceptions report for November 2026 listing unbilled deployments per post](../images/billing-exceptions-01-report.png)

The screenshot was taken on the sandbox with the default month range (1 to 30 November 2026). Each row is a site and post with checked-out deployments and no matching invoice line: for example the post `Weighbridge` has 2 deployments not yet invoiced and `Yard Patrol` has 1.

## Export and scheduling

- **Export:** use the report's **Menu → Export** (Excel or CSV) like any Frappe Script Report. The exported file contains the four columns above.
- **Scheduling:** to e-mail it on a schedule, create an **Auto Email Report** (Desk → Auto Email Report → New), choose the report, set the frequency and recipients. Set the filters explicitly: with empty filters the report covers only today (see Filters).
- The report is not a Prepared Report (`prepared_report` is not enabled) and runs live on every open.

## Related

- [Guard Deployment](../reference/guard-deployment.md) · [Client Site](../reference/client-site.md) · [Guard Post](../reference/guard-post.md)
- [Site Profitability](site-profitability.md) uses the same billing rates to estimate revenue.
- [Reports overview](README.md)
