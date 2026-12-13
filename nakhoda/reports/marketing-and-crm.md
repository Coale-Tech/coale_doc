---
title: Marketing and CRM
order: 100
---

The Marketing & CRM dashboard (route `/nakhoda/marketing-crm-intelligence`) follows leads from creation to a sale: how many came in, how many converted, which channels pay back, and which open leads are most likely to close. It reads Lead and Quotation (and GL Entry for cost per lead).

## Who uses it

Marketing managers and sales leads.

## Filters

Period from `FISCAL_PERIOD_RANGES`: MTD, QTD, YTD, TTM (default) or custom. Changes are against the prior period of equal length: percent for counts and money, percentage points for ratios.

## Tabs

| Tab | Content |
|---|---|
| Funnel | Leads created in the period, "by the stage they have reached today". Stages are `Lead.status` values ordered along the CRM funnel. Open statuses are `Lead`, `Open`, `Inquiry` and `Interested`; the won status is `Converted` |
| Channels | Value per lead by channel, won revenue by channel, lead source performance (volume, conversion, revenue) |
| Trend | Leads by calendar month: the latest 12 beside the same months a year earlier, with the converted bar inside; peak month; last-3-month average |
| Coverage | Conversion by territory and by lead owner, and unassigned leads |
| Win probability | A scored view of open leads (below) |

KPIs: New leads, Conversion rate, Won revenue (ordered quotations in the period), Expired quotation value (quoted, never ordered), Win rate by value.

Conversion shown for fewer than 50 leads (`MIN_RATE_LEADS = 50`) is greyed so a small sample is not read as a trend.

"Months here are calendar months, whatever the period picker says, so the 12-month totals differ from this period's lead count on the Funnel tab."

## Win probability

`model_ops.lead_conversion` is a weighted score, not a fitted model. It runs only with at least 50 won and 50 lost leads. The tab shows "Closed leads learned from", "Open leads scored", "Overall win rate", "Highest-probability open leads" and "Historical win rate by source". See [Machine learning](machine-learning.md).

## Permissions

Read on Lead (`frappe.has_permission("Lead", "read")`), and on GL Entry for cost per lead. Without access: "Ask an administrator for Lead read access."

> **Unverified:** the cost-per-lead formula was not traced.
