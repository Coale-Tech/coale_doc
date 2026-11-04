---
title: Training Compliance
order: 70
---

The **Training Compliance** report lists employees enrolled in training events whose name suggests travel, security or risk training, with their enrolment status and attendance. It links Journey Management to the HRMS **Training Event** DocType; the report's reference DocType is `Employee`.

![Training Compliance report](../images/training-compliance-01-report.png)

## Who uses it

**Journey HR Manager** (role name `Journey HR Manager`) and **TRM Manager** (the report's role list). Typical use: confirm that members of the security team have done the required travel-security training before they are assigned to a journey.

## Filters

| Filter | Type | Options | Effect |
|---|---|---|---|
| **Department** | Link → Department | | `tee.department = <value>`. |
| **Status** | Select | Open, Completed, Under Review | `IFNULL(tee.status, 'Open') = <value>`. |

There is no date filter and no event filter.

> **Note:** the Status options in the filter do not match the HRMS field. In `hrms` the **Training Event Employee** `status` field has the options Open, Invited, Completed, Feedback Submitted. The filter offers "Under Review", which no row can have, and does not offer Invited or Feedback Submitted. To see those rows leave the filter empty and use the column filter in the report grid.

## Columns

| Column | Fieldname | Type | Source |
|---|---|---|---|
| **Employee** | `employee` | Link → Employee | `tee.employee`. |
| **Employee Name** | `employee_name` | Data | `tee.employee_name`. |
| **Department** | `department` | Link → Department | `tee.department` (fetched from the Employee when the row was added; empty if the Employee had no department then). |
| **Training Event** | `training_event` | Data | `te.event_name`. |
| **Status** | `status` | Data | `IFNULL(tee.status, 'Open')`. |
| **Attendance** | `attendance` | Data | `IFNULL(tee.attendance, 'Absent')`: Present or Absent. |

## How the numbers are calculated

The report joins `tabTraining Event Employee` (`tee`) to `tabTraining Event` (`te`) and keeps rows where the event name contains `travel`, `security` or `risk` (`LIKE '%travel%' OR LIKE '%security%' OR LIKE '%risk%'`, case-insensitive with the default MariaDB collation). Rows are ordered by employee name, then event name. There is no aggregation, no "compliant" flag and no total.

### Worked example

In the sandbox, the training event `DOCS Travel Security Awareness` has three employees: `Demo BI` (Open, Absent), `Demo RW` (Open, Present), `Demo TZ` (Open, Present). The event name contains "Travel" and "Security", so it is included. Status and Attendance are independent fields: two employees are Present while their status is still Open.

## Things to know

- **Name matching is the only scoping rule.** A training event is included solely because its name contains one of the three words. A course called "Defensive Driving" is not included even if you require it; a course called "Risk Assessment for Finance" is. Name your travel-related events accordingly.
- "Compliance" is not computed. The report does not compare the list against the employees on a journey's security team; do that comparison manually (see [Journey Team Member](../reference/journey-team-member.md)).
- Needs the HRMS app (`required_apps` of Journey Management lists `frappe/hrms`).

## Export and scheduling

Standard Actions menu and **Auto Email Report** (see [Reports](./README.md#common-behaviour)).
