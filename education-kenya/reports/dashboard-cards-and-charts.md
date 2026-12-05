---
title: Dashboard cards and charts
order: 80
---

Education Kenya adds eight number cards, five charts, eight shortcuts and a set of link cards to the **Education** home page. They need no set-up: the app writes them into the Education workspace on install and again after every migration, replacing its own rows each time, so editing the workspace in the browser does not accumulate duplicates.

![Education home with school analytics](../images/quick-start-01-education-home.png)

## Who sees it

Anyone with access to the **Education** workspace. A card or chart shows data only to users who may read the DocType behind it, and counts only what that user may see.

## Number cards

The **School Analytics** section starts with eight cards. Each counts the records of one DocType.

| Card | DocType counted | Filter |
|---|---|---|
| Total Students | Student | None. |
| Instructors | Instructor | None. |
| Program Enrollments | Program Enrollment | Submitted only (`docstatus` = 1). |
| Student Applicants | Student Applicant | None. |
| CBC Transport Routes | Transport Route | None. |
| CBC Meal Programmes | Meal Programme | None. |
| MoE Return Submissions | MoE Return Submission | None. |
| Student Transitions | Student Transition | Submitted only. |

## Charts

| Chart | Type | Counts | Grouped by | Filter |
|---|---|---|---|---|
| Enrollments by Program | Donut | Program Enrollment | `program` | Submitted only. |
| Applicants by Status | Donut | Student Applicant | `application_status` | None. |
| CBC Students by Level | Donut | Student | `kenya_cbc_level` | None. |
| CBC Students by Boarder Status | Donut | Student | `kenya_boarder_status` | None. |
| CBC Assessment Performance Levels | Bar | Assessment Result | `cbc_performance_level` | None. |

A chart with no records shows **No data yet**, as **Applicants by Status** does on a school that has no applicants.

## Shortcuts and link cards

![Kenya Shortcuts and the Kenya link cards](../images/dashboard-cards-and-charts-01-charts-and-shortcuts.png)

**Kenya Shortcuts** has eight tiles. Each opens its list and shows a count.

| Shortcut | Opens |
|---|---|
| CBC Levels | CBC Level |
| Learning Areas | CBC Learning Area |
| Assessments | Assessment Plan |
| Results (CBC) | Assessment Result |
| Transitions | Student Transition |
| Transport Routes | Transport Route |
| Meals | Meal Programme |
| MoE Submissions | MoE Return Submission |

**Kenya Masters & Settings** groups the links by area.

| Card | Links |
|---|---|
| Kenya CBC Curriculum | CBC Level, CBC Learning Area, CBC Strand, CBC Sub Strand, CBC Learning Outcome |
| Kenya Assessment | CBC Assessment Plan, CBC Assessment Result |
| Kenya Student Lifecycle | Student Transition |
| Kenya Transport | Transport Route, Transport Vehicle, Transport Subscription |
| Kenya Meals & Feeding | Meal Programme, Daily Meal Record, Student Meal Subscription |
| Kenya MoE Compliance | MoE Return Template, MoE Return Submission |
| Kenya Geography | Kenya County, Kenya Sub County |
| Kenya Settings | Education Settings |

## Changing what is shown

Because the app rewrites its own rows when you migrate, do not edit the Kenya cards in place. To add your own, create a new number card or chart (**Number Card**, **Dashboard Chart**) and add it to the workspace with **Edit**. Your own rows are kept.

## Related

- [Quick start](../getting-started/quick-start.md)
- [Hooks and events](../developer/hooks-and-events.md)
- [CBC curriculum setup](../workflows/cbc-curriculum-setup.md)
