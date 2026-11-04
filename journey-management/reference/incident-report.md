---
title: Incident Report
order: 130
---

An **Incident Report** records a security, medical, natural-disaster, accident, cyber or other event on a Journey Plan, who was affected, who responded, how it was resolved and which corrective actions follow. SOS alerts from a traveller create one automatically with severity `SEV 1 (Critical)`. The report is submittable and is governed by the **Incident Management** workflow.

## Screenshots

![Incident Report form](../images/incident-report-01-form.png)

In this sandbox record the status badge beside the title reads **Open** (the `workflow_state` set by the Incident Management workflow) while the **Status** field reads **Resolved**; the two fields are independent, see Controller behaviour below.

![Incident Report form part 2](../images/incident-report-02-form-part-2.png)

![Incident Report list](../images/incident-report-03-list.png)

## Field reference

### Incident Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Journey Plan | `journey_plan` | Link | Yes | Link to Journey Plan. |
| Incident Date | `incident_date` | Datetime | Yes |  |
| Incident Type | `incident_type` | Select | Yes | Options: Security, Medical, Natural Disaster, Accident, Cyber, Other. |
| Severity | `severity` | Select | Yes | Options: SEV 1 (Critical), SEV 2 (Major), SEV 3 (Moderate), SEV 4 (Minor), SEV 5 (Low). |
| Incident Location | `incident_location` | Geolocation | No | GeoJSON; set by the SOS API from the traveller's coordinates. |
| Status | `status` | Select | No | Options: Open, In Progress, Resolved, Closed; the first (empty) option is blank. Default: `Open`. |

### Description

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Description | `description` | Text Editor | Yes |  |
| Immediate Actions Taken | `immediate_actions_taken` | Text Editor | No |  |

### Affected Parties

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Affected Travelers | `affected_travelers` | Table | No | Table of [Affected Traveler](./affected-traveler.md). |
| Affected Team Members | `affected_team_members` | Table | No | Table of [Affected Team Member](./affected-team-member.md). |

### Response

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Response Team | `response_team` | Table | No | Table of [Response Team Member](./response-team-member.md). |

### Resolution

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Resolution Details | `resolution_details` | Text Editor | No |  |
| Lessons Learned | `lessons_learned` | Text Editor | No |  |
| Corrective Actions | `corrective_actions` | Table | No | Table of [Corrective Action Item](./corrective-action-item.md). |
| Post Incident Review Date | `post_incident_review_date` | Date | No |  |

## Naming and document type

Naming series `JG-IR-.YYYY.-.#####`. Submittable. Track changes is on. The Incident Management workflow adds a `workflow_state` custom field on the live site (it is not in the DocType JSON).

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | - | Yes | Yes | Yes | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | Yes | Yes | - | Yes | - | - | Yes | Yes | Yes | - | - |
| Security Officer | 0 | Yes | Yes | Yes | - | Yes | - | - | Yes | - | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Executive | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey HR Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Resolution required.** `validate`: when `status` is `Resolved` or `Closed`, `resolution_details` must be filled, otherwise `Resolution Details are required when status is <status>.`
- **Submit rule.** `on_submit` throws `Incident Report can only be submitted when status is Resolved or Closed.` unless `status` is `Resolved` or `Closed`.
- **Cancel.** `on_cancel` sets `status` back to `Open` with `db_set`.
- **Automatic creation.** The `sos_alert` API inserts a draft report (type `Security`, severity `SEV 1 (Critical)`, status `Open`, location as a GeoJSON point). See [Overdue check-in escalation and SOS](../workflows/overdue-check-in-escalation-and-sos.md).
- **Corrective actions on completion.** When the linked journey completes, every *submitted* incident of the journey receives a `Review incident:` Corrective Action Item due in 14 days.
- **Two status fields.** `status` (Open / In Progress / Resolved / Closed) is a normal field; the **Incident Management** workflow keeps its own `workflow_state`. They are not synchronised by code.

## Related pages

- [Reference index](./README.md)
- [Incident management and post-journey review](../workflows/incident-management-and-post-journey-review.md)
- [Incident Analysis](../reports/incident-analysis.md)
