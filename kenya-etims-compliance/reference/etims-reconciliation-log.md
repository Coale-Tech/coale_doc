---
title: eTIMS Reconciliation Log
order: 290
---

# eTIMS Reconciliation Log

eTIMS Reconciliation Log is a summary record of one purchase-reconciliation run. Each run writes a new log with the counts and the match rate. See [Reconciliation](../administration/reconciliation.md) for the run itself.

![eTIMS Reconciliation Log list: one log per daily run](../images/etims-reconciliation-log-01-list.png)

The list shows 127 logs on the site. A new one is written every day for the same period (2026-08 is repeated daily), and all have 0 matched, because there are no eTIMS Purchase Register Entries.

## At a glance

| Property | Value |
|---|---|
| Naming | `format:RECON-{period}-{branch}-{####}`. Without a branch this gives a double dash, for example `RECON-2026-08--01...`. |
| Default sort | `run_date` descending |
| Submittable | No |
| Controller | `eTIMSReconciliationLog(Document)`, empty |
| Desk URL | `/app/etims-reconciliation-log` |

## Fields

All fields except Period and Branch are read only.

| Label | Fieldname | Type | Required | In list view |
|---|---|---|---|---|
| Period | `period` | Data | Yes | Yes |
| Branch | `branch` | Link (Tax Branch Office) | No | Yes |
| Run Date | `run_date` | Datetime | Yes | Yes |
| Run By | `run_by` | Link (User) | No | No |
| Total KRA Entries | `total_kra_entries` | Int | No | No |
| Match Rate | `match_rate` | Percent | No | Yes |
| Matched | `total_matched` | Int | No | Yes |
| Total Mismatched | `total_mismatched` | Int | No | No |
| Total Missing Locally | `total_missing_locally` | Int | No | No |
| Total Not in KRA | `total_not_in_kra` | Int | No | No |
| Total Variance | `total_variance` | Currency | No | No |

## Permissions

| Role | Create | Read | Write | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | No | No | No | No | No |
| eTIMS Auditor | No | Yes | No | No | No | No | No |

## Behaviour

- The controller is empty. Records are inserted by the reconciliation code, which runs from the daily scheduler and from the **Run Reconciliation** button on the Purchase Reconciliation report.
- The reconciliation code does not check for an existing log, so every run adds a log. The daily job adds one log per day for the same period.
- The compliance-score job reads reconciliation statuses from eTIMS Purchase Register Entries, not from these logs.

> **Known issue:** duplicate daily logs build up (127 on this site). Delete old logs manually if you do not need them.

## Related pages

- [Reconciliation](../administration/reconciliation.md)
- [Purchase reconciliation report](../reports/etims-purchase-reconciliation.md)
- [eTIMS Compliance Score](etims-compliance-score.md)
