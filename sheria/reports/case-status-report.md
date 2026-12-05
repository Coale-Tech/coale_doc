---
title: Case Status Report
order: 10
---

The **Case Status Report** lists cases with their status, dates and lawyer, so a partner can see where every matter stands. Open it from **Reports > Case Status Report** in the Legal Practice sidebar, or search for it.

![Case Status Report filtered to one lawyer](../images/case-status-report-01-report.png)

## Columns

| Column | Source |
|---|---|
| Case | The Legal Case ID (link). |
| Type | Case Type. |
| Client | Client. |
| Lawyer | Assigned Lawyer. |
| Status | Case status. |
| Filed | Filing Date. |
| Deadline | Deadline Date. |
| Practice Area | Practice Area. |

## Filters

| Filter | Notes |
|---|---|
| Status | Any of the eight case statuses. |
| Assigned Lawyer | An Employee. |
| Practice Area | A [Practice Area](../reference/practice-area.md). |
| From Date, To Date | Both apply to the case's **Filing Date**. |

Leave a filter empty to ignore it. Results are newest-modified first and capped at 100 rows, so narrow the filters for a long list. Use **Actions > Export** or **Menu > Pick Columns** like any Frappe report to download or rearrange it.

## Who sees what

The report reads cases through the same access rules as the case list, so a Lawyer sees only the cases where they are the Assigned Lawyer; Legal Admin and System Manager see every case. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Related pages

- [Legal Case](../reference/legal-case.md)
- [Matter lifecycle](../workflows/matter-lifecycle.md)
