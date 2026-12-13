---
title: Tax
order: 50
---

The Tax dashboard (route `/nakhoda/tax-intelligence`) is built for the Indian indirect-tax regime: GST returns, input tax credit, e-Invoice IRN, e-Waybill, TDS and TCS, and customs. It is useful only on a site that posts India-compliance data.

> **Read this before you rely on it in Kenya.** There is no KRA, eTIMS, VAT or KES-specific logic anywhere in the Nakhoda app. A Kenyan site will see empty or zeroed figures here. Do not use this page for KRA returns, and do not read its "e-Invoice coverage" as eTIMS coverage.

## Who uses it

Tax and compliance managers on a site that holds India GST data (the drill-downs read a `GST Inward Supply` DocType).

## Filters

| Control | Detail |
|---|---|
| Period | **Last 3 Months** (`3m`), **Last 6 Months** (`6m`), **Last 12 Months** (`12m`), **Current FY** (`fy`) or `custom:<start>:<end>`. Anything else is read as `fy` |
| Company | The endpoint accepts a company, limited to the companies you may read |
| **Refresh** | See [Shared controls](shared-controls.md) |

## Tabs

Overview, GST, Compliance, TDS & TCS, Income tax, Notices & Legal, Customs, Action queue.

## What it shows

| Figure | Meaning |
|---|---|
| Output GST, less input credit, **Net GST payable** | The GST position for the period |
| **ITC at risk** | Input credit on purchases where the supplier has not filed |
| Filing status | GSTR-1, GSTR-3B, GSTR-2B, e-Waybill and TDS challan |
| e-Invoice coverage | The financial-year share of invoices with an IRN, against a target |
| Reconciliation match rate | Purchase invoices matched to GSTR-2A or 2B |
| Compliance health score | 80 or more is good |
| Forecast net GST next month | A regression with a 95% prediction band |
| TDS | The next instalment and challans |
| Other | Bills of Entry, reverse charge (RCM), legal matters (open, demand under review, provision, paid under protest, replies due soon) and an action queue (open, at stake, overdue, unassigned) |

The e-Waybill threshold is `eway_bill_threshold_inr` (the UI default is 50,000).

> **Unverified:** the formulas behind the compliance score and the GST forecast were not traced line by line.

## Endpoints and data

`nakhoda.api.intelligence.tax`: `tax_intelligence(refresh, period="fy", company=None)` (cached under `insights_ml_tax_intelligence:v2:<period>:<company>`), `gst_summary`, `itc_health`, `tds_summary` and `get_tax_detail(metric, filters)`. The model is `intelligence/india_tax_intelligence/model.py`. Drill-downs read Sales Invoice, `GST Inward Supply`, Purchase Invoice and two site-specific DocTypes (an action board and a legal-case register).

> **Code mismatch:** those two site-specific DocTypes carry a client prefix in their names and are hard-coded in the shipped app, so on any other site the Notices & Legal and Action queue tabs have nothing to read. Report this to the app maintainers.

## Permissions

Read on GL Entry and your permitted companies. Without access: "Ask an administrator for tax dashboard access."

## What to use instead in Kenya

Nakhoda has no Kenyan tax view. Use [Ask](../workflows/asking-a-question.md) for ad hoc questions about GL Entry and Sales Invoice, and keep VAT reporting in your existing tax tooling.
