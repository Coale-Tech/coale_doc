---
title: Roster-to-invoice billing
order: 90
---

The app contains an invoicing routine that turns checked-out deployments into Sales Invoices, and a report that lists work that has not been billed. **The routine cannot run in the current source** (see below), so billing is currently done by hand from the report.

## Goal

Know how billing is designed, what works today and how to invoice delivered guard hours.

## Prerequisites

- Checked-out Guard Deployments in the period ([Check-in and check-out](check-in-and-check-out.md)).
- Billing terms on each Guard Post: **Billing Type** (`Hourly`, `Monthly`, `Per-Shift`), **Standard Rate**, **Negotiated Rate**, **Overtime Rate** ([Client sites and guard posts](client-sites-and-guard-posts.md)).
- A Customer on each Client Site.

## What works today (manual billing)

1. Open the report **Billing Exceptions** (`/app/query-report/Billing Exceptions`), set **From Date** and **To Date**. It lists, per site and post, checked-out deployments that have no Sales Invoice Item whose description mentions the site and post.
2. Open [Site Profitability](../reports/site-profitability.md) for the same period to see hours and value per site, using the negotiated rate if set, otherwise the standard rate.
3. Create the Sales Invoice in ERPNext by hand for the Client Site's customer, using the delivered hours and the post's rate.
4. Re-run Billing Exceptions after naming the site and post in the invoice item descriptions so the lines drop off the report.

![Billing Exceptions report](../images/billing-exceptions-01-report.png)

Report details: [Billing Exceptions](../reports/billing-exceptions.md).

## How the invoicing routine is meant to work

`coale_guardaops.api.billing.generate_invoices(company, period_start, period_end, billing_mode="per_site")` is whitelisted. Nothing in Desk, the web app or the phone calls it.

1. It validates `billing_mode` is `per_site` or `per_client`.
2. It selects Checked-Out deployments of the company in the period that are not already referenced by a Sales Invoice Item.
3. It groups them by Client Site (`per_site`) or by Customer (`per_client`), creates one Sales Invoice per group (company, customer, posting date today, due date 30 days later) with one item per deployment using the item `GUARD-SERVICE` (created if missing, non-stock, group Services).
4. Quantity is the worked hours for `Hourly` posts and 1 otherwise; the rate is the post's negotiated rate if set, otherwise the standard rate.
5. It inserts the invoices, commits and returns their names.

## Known issue

The deployment-selection query refers to `reference_name` on Sales Invoice Item, a column that does not exist in the installed ERPNext. The call fails with **`Unknown column 'reference_name'`**, so no invoice is created. Details and the workaround are in [Troubleshooting, known issue 1](../administration/troubleshooting.md#known-issues).

## Verify

- Billing Exceptions shows no lines for the period after all work is invoiced.
- Sales Invoice list shows an invoice for each Client Site customer.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| `Unknown column 'reference_name'` | Defect in `generate_invoices` | Invoice by hand |
| Billing Exceptions empty although work was done | Deployments not Checked-Out, or dates outside the range | Check statuses and dates |
| Wrong rate in Site Profitability | Negotiated rate empty or 0, standard rate used | Fill the post's rate |
