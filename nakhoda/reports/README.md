---
title: Reports
order: 50
---

The Intelligence dashboards are the read-only analytical screens of the Nakhoda app. Each one turns ERPNext ledgers into a headline, a few ranked "needs attention" items and a set of tabs. This section documents what every screen shows and, for each number, where it comes from, so you can explain a figure to an auditor or reproduce it in a query.

Start with [Shared controls](shared-controls.md): period pickers, refresh, caching, drill-down and permission behaviour are the same on every dashboard and are explained once.

## How to read these pages

Each dashboard page lists its purpose, the people who use it, the filters, every card, chart and table, how each figure is computed, who can see it, and what you can export. Anything the code does not let me trace is marked `> **Unverified:**`.

> **Read this first.** Three dashboards do not match a Kenyan business. **Tax** is built for India (GST, TDS, e-Invoice IRN) and has no KRA or eTIMS logic. The **Compliance** tab of **Risk** is also GST and PAN based. **Sustainability** is not implemented and shows no score. See each page.

## Pages

| Page | What it covers |
|---|---|
| [Shared controls](shared-controls.md) | Period vocabularies, refresh and caching, drill-down, permission scoping, FC/AC/PY/PL labels |
| [Executive dashboard](executive-dashboard.md) | Company KPI strip, health score, needs-attention list, department roll-up |
| [Revenue and customers](revenue-and-customers.md) | Sales revenue, margins, forecast, attribution, RFM segments, churn, customer detail page |
| [Finance](finance.md) | Actuals (cash, receivables, payables, working capital, ratios, cost structure, forex) and planning (forecasts, scenarios, budget variance, break-even) |
| [Tax](tax.md) | The India-specific GST and TDS dashboard, and what it means outside India |
| [Procurement](procurement.md) | Spend, supplier scores, purchase prices, supplier risk, spend forecast |
| [Pricing](pricing.md) | Discounts, realised margin by item, price trend, price forecast |
| [Inventory](inventory.md) | Stock health, turnover, ABC/XYZ, FIFO ageing, reorder alerts, transfers |
| [Manufacturing](manufacturing.md) | Production against plan, capacity, bottlenecks, forecast; the partial OEE |
| [Marketing and CRM](marketing-and-crm.md) | Lead funnel, channels, trend, coverage, win probability |
| [People](people.md) | Headcount, attrition, payroll, department health, workforce plan |
| [Sustainability](sustainability.md) | The ESG screen, which is intentionally empty |
| [Risk](risk.md) | Credit, payables, cash flow, operational and compliance risk; predictive and ledger anomalies |
| [Machine learning](machine-learning.md) | The seven models, their data gates, retraining and runtime status |
| [Search](search.md) | Keyword search across dashboards |
| [Board presentations](board-presentations.md) | Slide decks built from dashboard data, and export formats |

For the report you can email or schedule, see [Executive reports](../workflows/executive-reports.md).
