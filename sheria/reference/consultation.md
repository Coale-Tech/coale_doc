---
title: Consultation
order: 180
---

A **Consultation** records an appointment between a client and a lawyer, with an optional fee that can be invoiced. See [Client intake and services](../workflows/client-intake-and-services.md#3-consultations).

![Consultation form](../images/client-intake-and-services-04-consultation.png)

Statuses: Scheduled, In Progress, Completed, Cancelled, No Show. Types: Initial, Follow-up, Case Review, General Advice. **Create > Create Invoice** needs a positive *Consultation Fee* and refuses a second invoice (`This consultation is already invoiced ({0})`). **AI > Run AI Review** drafts a summary of the consultation.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Client | `client` | Link | Yes | Links to `Customer`. |
| Lawyer | `lawyer` | Link |  | Links to `Employee`. |
| Consultation Date | `consultation_date` | Datetime | Yes |  |
| Duration (Minutes) | `duration_minutes` | Int |  |  |
| Type | `type` | Select |  | Options: `Initial`, `Follow-up`, `Case Review`, `General Advice`. |
| Status | `status` | Select |  | Options: `Scheduled`, `In Progress`, `Completed`, `Cancelled`, `No Show`. Default: `Scheduled`. |
| Consultation Fee | `consultation_fee` | Currency |  |  |
| Paid | `paid` | Check |  | Read-only. |
| Invoice | `invoice_reference` | Link |  | Links to `Sales Invoice`. Read-only. |
| Notes | `notes` | Text |  |  |
| Outcome | `outcome` | Text |  |  |
| Legal Case | `legal_case` | Link |  | Links to `Legal Case`. |
| AI Review Status | `ai_review_status` | Select |  | Options: `Pending`, `Reviewed`, `Failed`. Read-only. |
| AI Model Used | `ai_model_used` | Data |  | Read-only. |
| AI Reviewed On | `ai_reviewed_on` | Datetime |  | Read-only. |
| AI Summary | `ai_summary` | Small Text |  | Read-only. |
| AI Key Issues | `ai_key_issues` | Small Text |  | Read-only. |
| AI Action Items | `ai_action_items` | Small Text |  | Read-only. |
| AI Suggested Followup | `ai_suggested_followup` | Small Text |  | Read-only. |
| AI Review Notes (raw) | `ai_review_notes` | Text Editor |  | Read-only. |

## Naming and type

- DocType: `Consultation` (module Client Services), standard.
- Naming: `hash`.
- Linked DocTypes: `Customer`, `Employee`, `Sales Invoice`, `Legal Case`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |
