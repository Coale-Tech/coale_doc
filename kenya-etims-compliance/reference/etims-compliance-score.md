---
title: eTIMS Compliance Score
order: 100
---

# eTIMS Compliance Score

eTIMS Compliance Score stores one monthly compliance grade per period and branch. The monthly scheduler job computes it, so you do not create these records by hand. The method is described on [Compliance score](../administration/compliance-score.md).

![eTIMS Compliance Score list](../images/etims-compliance-score-01-list.png)

The site has six scores (2026-03 to 2026-09, without 2026-05). All are grade A, and none has a branch, so the names end in a trailing dash (for example `2026-09-`).

## At a glance

| Property | Value |
|---|---|
| Naming | `format:{period}-{branch}`. Without a branch the name is `<period>-`. |
| Default sort | `period` descending |
| Submittable | No |
| Controller | `eTIMSComplianceScore(Document)`, empty |
| Desk URL | `/app/etims-compliance-score` |

Because the name is `{period}-{branch}`, there can be only one score per period and branch.

## Fields

| Label | Fieldname | Type | Read only | In list view | Notes |
|---|---|---|---|---|---|
| Period | `period` | Data | No (required) | Yes | `YYYY-MM` |
| Branch | `branch` | Link (Tax Branch Office) | No | Yes | Empty for company-wide scores |
| Generated On | `generated_on` | Datetime | Yes | No | |
| Grade | `grade` | Select: A, B, C, D | Yes | Yes | A ≥ 90, B ≥ 75, C ≥ 60, else D |
| Overall Score | `overall_score` | Percent | Yes | Yes | Weighted sum of the five components |
| **Score Breakdown** section | | | | | |
| Transmission (35%) | `transmission_score` | Percent | Yes | No | |
| Reconciliation (25%) | `reconciliation_score` | Percent | Yes | No | |
| Filing Timeliness (15%) | `filing_timeliness_score` | Percent | Yes | No | |
| Supplier Health (15%) | `supplier_health_score` | Percent | Yes | No | |
| Error Rate (10%) | `error_rate_score` | Percent | Yes | No | |
| **Summary** section | | | | | |
| Description | `description` | Small Text | Yes | No | Text summary written by the job |

## Permissions

| Role | Create | Read | Write | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | No | No | No | No |
| eTIMS Auditor | No | Yes | No | No | Yes | Yes | Yes |

## Behaviour

- The controller has no logic. All values come from the monthly compliance-score job. See [Scheduled jobs](../administration/scheduled-jobs.md).
- **Filing Timeliness** is a stub: 100 when the job runs on or before day 20, otherwise 70. It is not based on actual filing data.

> **Unverified:** not run in this documentation pass. The scheduler is disabled on the site, and no job was triggered.

## Related pages

- [Compliance score](../administration/compliance-score.md)
- [eTIMS Reconciliation Log](etims-reconciliation-log.md)
- [Supplier compliance report](../reports/etims-supplier-compliance.md)
