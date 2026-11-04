---
title: Incident Management and Post-journey Review
order: 50
---

This page covers what the control room does when something goes wrong on a journey (record, investigate, escalate, resolve, close) and what happens automatically when a journey ends (review task, corrective actions). It follows the Incident Report DocType, the **Incident Management** workflow and the post-journey automation.

## Goal

- Every incident on a journey is recorded in an [Incident Report](../reference/incident-report.md), investigated, resolved with a written resolution and submitted.
- Every completed journey produces a review task for the TRM Manager and, for each submitted incident, a corrective action to follow up.

## Prerequisites

- A Journey Plan to attach the incident to (the field is required).
- Roles with the right to create and write Incident Reports: **System Manager**, **TRM Manager** and **Security Officer** (Create, Write, Submit). Journey Manager, Journey Executive and Journey HR Manager can only read. **Journey Security Officer has no permission row on Incident Report at all**, although the workflow names it; see "Workflow".
- For the Incident Management workflow: it must be imported (it is a fixture file `incident_management_workflow.json`, loaded by `bench migrate` through the fixtures hook; INSTALL.md also lists a `.json.bak` copy to import by hand). See [Installation](../getting-started/installation.md#5-import-the-workflows).

## Steps

### 1. Record the incident

Incidents are created in two ways:

- **By the SOS API**, automatically (type Security, severity SEV 1 (Critical), status Open); see [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md).
- **By hand**: **Journey Management → Incident Report → Add Incident Report**, or `/app/incident-report/new`. Nothing else creates incidents; a geofence breach, for instance, does not.

![Incident Report form](../images/incident-report-01-form.png)

| Field | Notes |
|---|---|
| Journey Plan (required) | The journey the incident belongs to. |
| Incident Date (required) | Datetime. |
| Incident Type (required) | Security, Medical, Natural Disaster, Accident, Cyber, Other. |
| Severity (required) | SEV 1 (Critical) to SEV 5 (Low). |
| Incident Location | GeoJSON, set by the SOS API; usable by hand as a map point. |
| Status | Open, In Progress, Resolved, Closed (default Open). |
| Description (required) | What happened. |
| Immediate Actions Taken | Text. |
| Affected Travelers | Rows: Contact (required), injury status (Uninjured, Minor, Serious, Critical), medical attention required. |
| Affected Team Members | Rows: Employee (required), injury status. |
| Response Team | Rows: Employee (required), role in response. |

![Incident Report form, lower part](../images/incident-report-02-form-part-2.png)

The lower part holds **Resolution Details**, **Lessons Learned**, **Corrective Actions** (rows: Action Description, Assigned To, Due Date, Status) and **Post Incident Review Date**.

### 2. Investigate and escalate (workflow)

When the **Incident Management** workflow is active, the **Actions** menu on the form offers the next step. The workflow state is stored in its own field, `workflow_state`, which is separate from the **Status** field above.

| From | Action | To | Role allowed |
|---|---|---|---|
| Open | Start Investigation | In Progress | Journey Security Officer, TRM Manager |
| Open | Escalate | Escalated | Journey Security Officer, TRM Manager |
| In Progress | Resolve | Resolved | Journey Security Officer, TRM Manager |
| In Progress | Escalate | Escalated | Journey Security Officer, TRM Manager |
| Escalated | De-escalate | In Progress | TRM Manager, Journey Executive |
| Escalated | Resolve | Resolved | TRM Manager, Journey Executive |
| Resolved | Close | Closed | TRM Manager |
| Resolved | Reopen | In Progress | TRM Manager |

The states are Open and In Progress (edit: Journey Security Officer), Escalated, Resolved and Closed (edit: TRM Manager). All five have docstatus 0: the workflow never submits or cancels the document.

Two things limit it today:

- The workflow does **not** set the **Status** field. Moving to *In Progress* leaves `status` as it was. Every incident on the sandbox shows `workflow_state` *Open* whatever its `status` is (for example the closed incident `JG-IR-2026-00004` has `status` Closed and `workflow_state` Open). Reports and the Compliance Dashboard read `status`, not `workflow_state`. Set **Status** by hand as well.
- Saving a workflow action writes the document, which needs Write permission on Incident Report. **Journey Security Officer** and **Journey Executive** have no Write (Journey Security Officer has no row at all), so only TRM Manager, Security Officer and System Manager can actually drive the workflow. [INFERENCE: from the permission table and Frappe's `Document.save`; not exercised with those roles.]

### 3. Resolve

Set **Status** to *Resolved*, fill **Resolution Details** and save. If you save with Resolved or Closed and no resolution, the form refuses:

`Resolution Details are required when status is Resolved.` (or `Closed`)

### 4. Submit

Click **Submit**. The report can be submitted only when **Status** is Resolved or Closed; otherwise:

`Incident Report can only be submitted when status is Resolved or Closed.`

On **Cancel** the status is reset to Open.

![Incident Report list](../images/incident-report-03-list.png)

Only submitted incidents (docstatus 1) are picked up by the post-journey review in the next part.

### 5. Analyse

[Incident Analysis](../reports/incident-analysis.md) lists incidents by type, severity and status with the number of affected people. The Compliance Dashboard charts submitted incidents per month; its **Open Incidents** card counts only submitted incidents that are not Resolved or Closed, which cannot exist (submission requires one of those), so it stays at 0; see [TRM Command Center and Compliance Dashboard](./command-center-and-compliance-dashboard.md).

![Incident Analysis report](../images/incident-analysis-01-report.png)

## Post-journey review

### What triggers it

Two Journey Plan `on_update` handlers act when **Journey Status** changes to **Completed** (they compare with the document before the save; a journey that is already Completed does nothing):

| Handler | Result |
|---|---|
| `post_journey.on_journey_complete` | ToDo `Post-Journey Review: <title>. Review outcomes, incidents, and lessons learned.` (priority Medium, due in 3 days, assigned to the first user holding TRM Manager, or Administrator if none). Info Comment on the journey: `Journey completed. Post-journey review scheduled.` For every **submitted** Incident Report of the journey that has no row starting `Review incident:` yet, appends a Corrective Action Item. |
| `tracking.on_journey_plan_update` | Enqueues a background job (short queue) that creates a second ToDo `Post-journey review required for Journey Plan: <name>` for the same TRM Manager. |

The Corrective Action Item appended to each incident reads `Review incident: <type> (Severity: <severity>). <first 200 characters of the description>`, with **Due Date** in 14 days, status Open, assigned to the TRM Manager user.

Because the two handlers do not know about each other, a journey that completes normally ends up with **two** ToDos. [INFERENCE: from the code; the sandbox journey `JG-JP-2026-00019` completed and produced a post-journey ToDo, but the count was not compared.]

### How a journey becomes Completed

The trigger reads `journey_status`, not `status` or `approval_status`. The `journey_status` field is not *Allow on Submit*, so on a **submitted** journey the form does not let you change it: Frappe refuses with `<row> Not allowed to change Journey Status after submission from <old> to <new>` (message text from `frappe/model/base_document.py`). The sandbox's journey `JG-JP-2026-00019` was moved to Completed by a script, and its version history records the change of `journey_status` and `status` to Completed after submission. For real use you must either enable *Allow on Submit* for these fields (Customize Form, or in the DocType JSON), or complete the journey through an API or workflow that bypasses the check. See [Status Field Model](../developer/status-fields.md). `[INFERENCE]` for the form behaviour; the script behaviour was observed.

### Working through the review

1. **Desk → ToDo** (or the Awesome Bar: *ToDo*), shows the ToDo.
2. Open the Journey Plan from the ToDo. Check the Incident Reports on the journey (use **Incident Report** list, filter on the journey).
3. In each submitted Incident Report, work through the Corrective Action Items: set **Status** (Open, In Progress, Completed, Cancelled), and note lessons learned.

   The rows are appended by code that bypasses the after-submit check. Editing them afterwards on a submitted incident depends on the child field's *Allow on Submit* setting, which is not set in the DocType JSON; [INFERENCE] so you may need to amend the incident to change them.

4. Close the ToDo when the review is done.

## What happens in the background

- `IncidentReport.validate` enforces the resolution-details rule; `on_submit` enforces the Resolved/Closed rule; `on_cancel` sets status to Open (`db_set`).
- The Incident Management workflow is a standard Frappe workflow. It writes `workflow_state` and does not touch `status` or `docstatus`.
- The SOS API inserts the incident with `ignore_permissions` as a draft (docstatus 0).

## Verify

- Create a test incident; try to save it as Resolved without resolution: the error above appears. Add the resolution; save; submit.
- Mark a test journey Completed (by an administrator script): **ToDo** list shows the review task(s), the journey has the comment, and any submitted incident has a `Review incident:` corrective action.
- [Incident Analysis](../reports/incident-analysis.md) shows the incident.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| `Resolution Details are required when status is Resolved.` | Status set without the resolution text | Fill **Resolution Details** |
| `Incident Report can only be submitted when status is Resolved or Closed.` | Submit with another status | Set the status first |
| The workflow shows *Open* while the status is Closed | The workflow and status are independent fields | Update both; report from `status` |
| A Journey Security Officer cannot see Incident Reports | No permission row | Give the role *Security Officer* or add a Custom DocPerm |
| No review task after completing a journey | `journey_status` did not change to Completed (for example only `status` did), or the journey was already Completed | Change `journey_status` |
| Two review ToDos | Two handlers | Close one; see above |
| An SOS incident is missing | The SOS call failed; see [Overdue check-in escalation and SOS](./overdue-check-in-escalation-and-sos.md) | Create it by hand |

## Related pages

- [Reference index](../reference/README.md)
- [Incident Report](../reference/incident-report.md) · [Corrective Action Item](../reference/corrective-action-item.md)
- [Incident Analysis](../reports/incident-analysis.md)
- [Scheduled jobs](../administration/scheduled-jobs.md#journey-plan-document-events)
