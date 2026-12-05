---
title: Case Hearing
order: 20
---

A **Case Hearing** is one court appearance on a [Legal Case](legal-case.md). The workflow is in [Hearings and reminders](../workflows/hearings-and-reminders.md).

![Case Hearing form](../images/hearings-and-reminders-01-hearing-form.png)

## Behaviour

| Event | What Sheria does |
|---|---|
| Validate | A new hearing dated in the past is refused: `Hearing date cannot be in the past`. (Skipped while importing from the e-filing portal.) |
| After insert | Sets the case to **Hearing Scheduled**, unless it is already Ready for Review, Pending Judgement, Judgement Delivered, Closed or Archived. |
| On update | An outcome of **Adjourned** with a *Next Hearing Date* creates a follow-up Scheduled hearing and sets the case to Hearing Scheduled. **Granted** or **Denied** sets the case to Judgement Delivered and fills *Judgement Date* if empty. |
| AI | After a change, an AI-drafted summary, client update and next steps can be produced (fields starting `ai_`). They are drafts for a lawyer to review and never change the hearing. |

Hearing types: Mention, Full Hearing, Ruling, Directions, Settlement Conference. Statuses: Scheduled, Completed, Adjourned, Cancelled. Outcomes: Granted, Denied, Adjourned.

## Buttons

| Menu | Button | Shown when |
|---|---|---|
| Actions | Add Legal Fee | Hearing is saved. |
| Actions | File Fee Note & Report | Hearing is Completed or dated today or earlier. |
| Actions | Send Reminder | Status Scheduled and date today or later. |
| Actions | Mark Completed | Status Scheduled. |
| Print | Client Update Letter | Hearing is saved. |
| AI | Run AI Review / Re-run AI Review | Hearing is saved. |

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Case | `case` | Link | Yes | Links to `Legal Case`. |
| Court | `court` | Link |  | Links to `Court`. |
| Judge | `judge` | Link |  | Links to `Judge`. |
| Hearing Date | `hearing_date` | Date | Yes |  |
| Hearing Time | `hearing_time` | Time |  |  |
| Hearing Type | `hearing_type` | Select |  | Options: `Mention`, `Full Hearing`, `Ruling`, `Directions`, `Settlement Conference`. |
| Status | `status` | Select |  | Options: `Scheduled`, `Completed`, `Adjourned`, `Cancelled`. Default: `Scheduled`. |
| Outcome | `outcome` | Select |  | Options: `Granted`, `Denied`, `Adjourned`. Shown when `eval:doc.status!='Scheduled'`. |
| Next Hearing Date | `next_hearing_date` | Date |  | Shown when `eval:doc.outcome=='Adjourned'`. |
| Notes | `notes` | Text |  |  |
| Attendees | `attendees` | Small Text |  |  |
| E-Filing Key | `efiling_key` | Data |  | Read-only. Hidden. |
| AI Review Status | `ai_review_status` | Select |  | Options: `Pending`, `Reviewed`, `Failed`. Read-only. |
| AI Model Used | `ai_model_used` | Data |  | Read-only. |
| AI Reviewed On | `ai_reviewed_on` | Datetime |  | Read-only. |
| AI Summary | `ai_summary` | Small Text |  | Read-only. |
| AI Client Update (draft) | `ai_client_update` | Small Text |  | Read-only. |
| AI Next Steps | `ai_next_steps` | Small Text |  | Read-only. |
| AI Review Notes (raw) | `ai_review_notes` | Text Editor |  | Read-only. |

## Naming and type

- DocType: `Case Hearing` (module Legal Practice), standard.
- Naming: `CH-.#####`.
- Linked DocTypes: `Legal Case`, `Court`, `Judge`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |

## See also

[Legal Case](legal-case.md), [Attendance Fee Note](attendance-fee-note.md), [Notifications](../administration/notifications.md)
