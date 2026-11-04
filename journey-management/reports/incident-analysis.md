---
title: Incident Analysis
order: 40
---

The **Incident Analysis** report lists [Incident Reports](../reference/incident-report.md) with type, severity, status, date, location and the number of people affected. It supports trend review and the post-incident review meeting.

![Incident Analysis report](../images/incident-analysis-01-report.png)

## Who uses it

**TRM Manager**, **Journey Security Officer** and **System Manager** (the report's role list). For the process that creates and closes incidents see [Incident management and post-journey review](../workflows/incident-management-and-post-journey-review.md).

## Filters

| Filter | Type | Options | Effect |
|---|---|---|---|
| **Incident Type** | Select | Security, Medical, Natural Disaster, Accident, Cyber, Other | `ir.incident_type = <value>`. |
| **Severity** | Select | SEV 1 (Critical), SEV 2 (Major), SEV 3 (Moderate), SEV 4 (Minor), SEV 5 (Low) | `ir.severity = <value>`. |
| **Status** | Select | Open, In Progress, Resolved, Closed | `ir.status = <value>`. |
| **From Date** | Date | | `ir.incident_date >= <value>`. |
| **To Date** | Date | | `ir.incident_date <= <value>` (datetime compared with a date, see [common behaviour](./README.md#common-behaviour)). |

All optional. The Status filter reads the Incident Report `status` field (Open, In Progress, Resolved, Closed). The Incident Management workflow keeps its own state, including **Escalated**, in the separate `workflow_state` field, so an escalated incident is not found by filtering on *Status = Escalated*; that option does not exist. See [Incident Report](../reference/incident-report.md).

## Columns

| Column | Fieldname | Type | Source |
|---|---|---|---|
| **Incident** | `incident` | Link → Incident Report | `ir.name`. |
| **Journey Plan** | `journey_plan` | Link → Journey Plan | `ir.journey_plan`. |
| **Incident Type** | `incident_type` | Data | `ir.incident_type`. |
| **Severity** | `severity` | Data | `ir.severity`. |
| **Status** | `status` | Data | `ir.status`. |
| **Incident Date** | `incident_date` | Date | `DATE(ir.incident_date)`. |
| **Location** | `location` | Data | `city, country` of the **first** Journey Destination row of the linked Journey Plan (lowest `idx`). Empty if the incident has no journey or the journey no destinations. It is **not** the incident's own `incident_location`. |
| **Affected Count** | `affected_count` | Int | Rows in the incident's **Affected Traveler** table plus rows in its **Affected Team Member** table. |
| **Resolution Date** | `resolution_date` | Date | `ir.post_incident_review_date`. |

## How the numbers are calculated

- Main query: `tabIncident Report` with `docstatus < 2` (drafts and submitted; cancelled excluded), newest `incident_date` first.
- Affected Count: two grouped counts over `tabAffected Traveler` and `tabAffected Team Member`, added in Python.
- Location: one query over `tabJourney Destination` for all linked plans; the first row per plan wins.
- **Total row.** `add_total_row` is on: the **Affected Count** column is totalled (12 in the screenshot). That total is meaningful.

### Things to know

- **Resolution Date is not a resolution date.** The column is filled from `post_incident_review_date`, the date of the planned post-incident review, not from when the incident was resolved. Incidents with no review date show an empty cell (rows 1 and 3 to 7 in the screenshot, including Resolved and Closed incidents).
- Incidents created by the SOS button start as **Open**, severity **SEV 1 (Critical)**, type **Security** (see [Portal API](../administration/portal-api.md#sos_alert)). Incidents with `docstatus = 0` are included; there is no submitted-only filter.
- The count mixes travellers and team members; it does not de-duplicate a person who appears in both tables.

## Export and scheduling

Standard Actions menu and **Auto Email Report** (see [Reports](./README.md#common-behaviour)).
