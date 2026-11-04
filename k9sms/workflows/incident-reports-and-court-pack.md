---
title: Incident reports and court pack
order: 40
---

A **K9 Incident Report** documents use of force, bites, injuries and similar events, goes through a two-stage review, and feeds the **K9 Court Pack Generator** report. References: [K9 Incident Report](../reference/k9-incident-report.md), [K9 Court Pack Generator](../reports/k9-court-pack-generator.md).

## 1. Raise the report

Open **K9 Operations** > **K9 Incident Report** > **New**. Naming series `INC-.YYYY.-.#####`; the title shown is the K9 profile.

Required: **K9 Profile**, **Incident Date** (default today), **Incident Type** (the list includes Use of Force, Bite Incident, K9 Injury and Handler Injury; see the reference page for the full list), **Location**, **Incident Time**, **Handler**, **Description**.

Optional: Weather Conditions, Immediate Actions, Police Report Number, Case Number, Evidence Collected, Notes and four tables.

| Table | Columns |
|-------|---------|
| Parties | Party Type (Suspect, Victim, Witness, Officer, Other), Name, Contact Info, Description |
| Injuries | Injured Party (Suspect, Handler, K9, Public, Other), Injury Type, Body Location, Severity (Minor, Moderate, Serious, Critical), Treatment Provided |
| Witnesses | Witness Name (required), Contact Phone, Contact Email, Relationship, Statement Obtained |
| Actions | Action Description, Assigned To (User), Due Date, Status (Pending, In Progress, Completed), Completion Date |

![Incident form, top](../images/incident-reports-and-court-pack-02-incident-form-top.png)

![Incident form, parties and tables](../images/incident-reports-and-court-pack-03-incident-form-parties.png)

![Incident list](../images/incident-reports-and-court-pack-01-incident-list.png)

The controller rejects a future Incident Date (`Incident Date cannot be in the future`). It is created with changes tracked.

## 2. Review workflow

The **K9 Incident Report Workflow** (state field `workflow_state`) is:

```mermaid
flowchart LR
    D[Draft] -->|Submit for Review: K9 Handler| C[Pending Commander Review]
    C -->|Approve: K9 Unit Commander, only Use of Force, Bite Incident, K9 Injury| L[Pending Legal Review]
    C -->|Approve and Close: K9 Unit Commander| X[Closed]
    C -->|Reject| R[Rejected]
    L -->|Approve and Close: K9 Legal| X
    L -->|Reject| R
    R -->|Resubmit: K9 Handler| C
```

State document status: Draft, Pending Commander Review, Pending Legal Review and Rejected are editable drafts (docstatus 0); **Closed** has docstatus 1, so the transition to Closed is the point at which the document is submitted. Self-approval is not allowed (`Self approval is not allowed` was returned on the sandbox when the creator tried to approve).

Notifications: the fixture notification **K9 Incident Report Submitted** (event New) addresses the roles K9 Unit Commander and K9 Legal. On submit the controller also calls `send_workflow_notifications`, which treats Use of Force, Bite Incident, K9 Injury and K9 Death as critical.

## 3. Court pack

Open the report **K9 Court Pack Generator** (`/desk/query-report/K9 Court Pack Generator`) and choose a **K9 Profile** (required; otherwise `Please select a K9 Profile to generate court pack`). The report lists, as Section / Detail rows:

- K9 Basic Information: call name, official name, breed, date of birth, age, sex, colour and markings, microchip ID, status
- Handler Information: current and backup handler
- Training and Certification: specializations and valid certifications with expiry dates
- Health Information: last vet visit, next vaccination due, dietary restrictions
- Recent Incident History (last 5) and Deployment Statistics (total and the last 3 deployments)

![Court Pack report](../images/incident-reports-and-court-pack-04-court-pack-report.png)

## Observed on the sandbox build

| Item | Observation |
|------|-------------|
| Creating a report through the API/UI | Saves as Draft |
| Workflow action Submit for Review | Failed with `TypeError: '>' not supported between instances of 'datetime.date' and 'str'`: the date-in-future check compares the stored date with `frappe.utils.today()`, a string |
| Submitting (closing) | Failed with `ModuleNotFoundError: No module named 'frappe.desk.doctype.notification'` from the notification step |
| Future incident date | The validation message path raises `NameError: name '_' is not defined` instead of the intended message |
| Print format `K9 Court Pack` | Failed with `Unknown column 'purpose' in 'SELECT'` |

These come from the controller and print format source, not from the documentation; they are listed so administrators can plan fixes before relying on the review workflow in production.

## Troubleshooting

| Symptom | Cause |
|---------|-------|
| Action buttons missing | The current user lacks the role for the transition (see [Roles and permissions](../getting-started/roles-and-permissions.md)) |
| Legal step skipped | Only Use of Force, Bite Incident and K9 Injury route to Pending Legal Review |
