---
title: Sustainability
order: 120
---

The Sustainability page (route `/nakhoda/esg-intelligence`) is intentionally empty. Nakhoda removed its ESG engine on 2026-08-04 because it returned fabricated figures, and the page now declines to show a score rather than invent one.

## What you see

The empty state reads "No ESG score to show yet" with the explanation that a score would have to be invented, and a link "See supplier spend on Procurement". The agent for this page is `nakhoda/ESG Intelligence`; it is told to state the limitation, not to fill it.

## What the API does

`get_esg_overview(period="YTD")` and `export_esg_report` check `frappe.has_permission("Employee", "read")` and return:

```json
{"status": "not_implemented", "message": "ESG intelligence is not yet backed by real data"}
```

> **Code mismatch:** the page message says "Ask an administrator for Sustainability read access." but the API checks read on `Employee`.

## Alternatives

Use [Procurement](procurement.md) for supplier spend and [Ask](../workflows/asking-a-question.md) for specific questions about your own records. Do not treat this page as an ESG report.
