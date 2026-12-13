---
title: Manufacturing
order: 90
---

The Manufacturing dashboard (route `/nakhoda/manufacturing-intelligence`) compares what the shop floor produced with what was planned, and shows how heavily workstations are used. It is only as good as your Work Orders, Job Cards and Workstation set-up.

## Who uses it

Production managers and plant accountants.

## Filters

Period: MTD, QTD, YTD (default), TTM or `custom:<start>:<end>`. Endpoint `nakhoda.api.intelligence.manufacturing.get_manufacturing_overview`.

## What it shows

KPIs and tabs: quantity produced against plan, work orders completed, pending material requests, efficiency (`consistency_rating`), worked hours by workstation, **Capacity**, **Bottlenecks**, **Production forecast**, **Quality** and **Recommendations** (a table with Priority, Category, Recommendation, Detail and Next step). The link **Open work orders in ERPNext** goes to `/app/work-order`. Empty state: "No production to measure yet".

## How it is computed

**OEE is only partly measured.** Overall equipment effectiveness is availability x performance x quality. Only **performance** is computed: produced quantity / planned quantity, capped at 100%. Availability, quality and the composite `oee_score_pct` are empty, and the UI shows "Not measured yet". The code states: "Availability (workstation capacity) and quality (QC data) are not available on this site; only performance (production qty vs. plan) is measured."

> **Code mismatch:** the on-screen footnote still describes the full formula against an 85% benchmark (`OEE_BENCHMARK_PCT`) and a 90% overload limit (`OVERLOAD_PCT`). Both constants live in `manufacturingLogic.ts`, not in ERPNext. Do not read a headline OEE from this page.

| Measure | Rule |
|---|---|
| Capacity utilisation | Worked hours / available hours. Needs Workstation capacity configured; otherwise "Workstation capacity not configured" |
| Bottlenecks | Depends on a field the code does not yet source |
| Production forecast | Linear trend over the last six months: each of the next three months is the last month plus the monthly change times i, floored at 0. The monthly change is (last - first) / (n - 1). Needs at least three months, otherwise "Insufficient data for production forecasting". Confidence is "medium" when the absolute change is under 10% of the mean, else "low". Labelled "Linear trend over the last six months" |

> **Unverified:** the `forecast_reliability` field is always "medium" in code; the Quality and Bottlenecks tabs' exact inputs were not traced.

## Permissions

`authorize_dashboard("production")` requires read on Job Card and Work Order. The page message when access is missing is "Ask an administrator for Work Order and BOM read access."
