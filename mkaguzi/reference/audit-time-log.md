---
title: Audit Time Log
order: 170
---

An Audit Time Log records hours an auditor spent on an engagement on a given day and phase. The totals feed the engagement's actual hours and budget variance, and the Time Tracking Summary, Auditor Utilization and Engagement Hours Variance reports. Each auditor logs their own time; managers review it.

**Module:** Audit. **Kind:** tracks changes.

## Naming

Naming series (`naming_series` field), default `IIA-TL-.YYYY.-.######`.

Search fields: `engagement_reference,auditor,phase`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Series** | `naming_series` | Select | v | `IIA-TL-.YYYY.-.######` | `IIA-TL-.YYYY.-.######` |  |
| **Engagement Reference** | `engagement_reference` | Link | v |  | -> [Audit Engagement](audit-engagement.md) | Required; changing it recalculates the Actual Hours of the engagement. List view. List filter. |
| **Auditor** | `auditor` | Link | v | `__user` | -> `User` | Defaults to the logged-in user. List view. List filter. |
| **Log Date** | `log_date` | Date | v | `Today` |  | List view. List filter. |
| **Phase** | `phase` | Select | v |  | `Planning`, `Fieldwork`, `Reporting`, `Review`, `Follow-up`, `Admin` | Planning, Fieldwork, Reporting, Review, Follow-up or Admin; reports group hours by this value. List view. List filter. |
| **Activity Description** | `activity_description` | Small Text | v |  |  |  |
| **Hours** | `hours` | Float | v |  |  | Hours spent (use decimal — 1.5 = 1h 30min) Between 0 (exclusive) and 24 per entry. List view. |
| **Billable** | `billable` | Check |  | `1` |  | Ticked by default; separates billable from non-billable hours in the utilization reports. |
| **Working Paper Reference** | `working_paper_reference` | Link |  |  | -> [Working Paper](working-paper.md) | Optional link for context; not used in calculations. |
| **Audit Finding Reference** | `audit_finding_reference` | Link |  |  | -> [Audit Finding](audit-finding.md) | Optional link for context; not used in calculations. |
| **Notes** | `notes` | Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Chief Audit Executive | v | v | v | v | v | v | v |
| Audit Manager | v | v | v | v | v | v | v |
| Auditor | v | v | v |  |  |  |  |
| Quality Reviewer | v |  |  |  |  |  |  |

## Linked DocTypes

- [Audit Engagement](audit-engagement.md): via `engagement_reference`
- `User` (stock Frappe/ERPNext DocType): via `auditor`
- [Working Paper](working-paper.md): via `working_paper_reference`
- [Audit Finding](audit-finding.md): via `audit_finding_reference`

## Behaviour

- Hours must be above zero (`Hours must be greater than zero`) and not above 24 for one entry (`Hours cannot exceed 24 in a single log entry`).
- After a log is inserted, or when its Hours or Engagement Reference changes, or when it is deleted, the controller sums Hours of all logs of the engagement whose document status is not Cancelled and writes the total to the engagement's Actual Hours without changing its modified date.
- In the same step, when the engagement has Budgeted Hours above zero, Budget Variance is set to total minus budget and Budget Variance % to variance / budget x 100, both rounded to two decimals.
- The deletion recalculation runs from the on-trash event, before the row is removed.
- If the roll-up fails the error is written to the Error Log and the time log itself is still saved.
- Whitelisted `get_engagement_time_summary(engagement_reference)` returns total, billable and non-billable hours, hours by phase, hours by auditor and the log count; it raises `Engagement Reference is required` when called without a value.
- Audit Time Log is not submittable. Auditor defaults to the current user and Log Date to today.

## Related pages

- [Reference index](README.md)
