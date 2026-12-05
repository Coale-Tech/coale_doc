---
title: Staff Instruction
order: 280
---

A **Staff Instruction** tracks one task the managing partner sent to a staff member by WhatsApp through the voice assistant: who it went to, the text, an optional case and deadline, and the staff member's reply. It is the follow-up ledger for [Sheria Voice and WhatsApp](../workflows/sheria-voice-whatsapp.md).

**Module:** Voice Assistant. **Kind:** standard DocType, no workflow, no child tables.

![Staff Instruction list view](../images/staff-instruction-01-list.png)

![Staff Instruction form, completed with a staff reply](../images/staff-instruction-02-form-completed.png)

![Staff Instruction form, sent and waiting for a reply](../images/staff-instruction-03-form-sent.png)

The records shown are sandbox data. No WhatsApp message was sent.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Staff Member | `staff_member` | Link to `Employee` | No | The employee the instruction was sent to. Set by the voice tool from the active employee whose name matched. |
| Staff Phone | `staff_phone` | Data | No | The WhatsApp number the instruction was sent to (the employee's `cell_number` at the time). It is also the key used to match an incoming reply to this record, so it must be in the same international digit format WhatsApp reports. |
| Status | `status` | Select | No | `Sent`, `Delivered`, `Completed` or `Overdue`. Default `Sent`. See the lifecycle below. |
| Linked Case | `linked_case` | Link to [Legal Case](legal-case.md) | No | Set only when the case name given to the tool exists. |
| Deadline | `deadline` | Datetime | No | Optional. Used by the daily overdue job. The voice tool passes the date the principal gave (`YYYY-MM-DD`), which Frappe stores as midnight at the start of that day. |
| Source Command | `source_command` | Link to [Voice Command Log](voice-command-log.md) | No | Optional link back to the command that created the instruction. The voice tool does not fill it; it is available for manual linking. |
| Instruction | `instruction` | Long Text | No | What the staff member must do. The tool trims it to 500 characters. |
| Staff Reply | `staff_reply` | Long Text | No | The text of the staff member's WhatsApp reply. Written when the reply is received. |
| Reply Attachment | `reply_attachment` | Attach | No | Attachment (for example a photo or document) sent with the reply. |
| Sent At | `sent_at` | Datetime | No | Read-only. Set to the current time on first save if empty. |
| Completed At | `completed_at` | Datetime | No | Read-only. Set when a reply completes the instruction. |
| WhatsApp Message ID | `whatsapp_message_id` | Data | No | Read-only. Used to match a reply that quotes the original message. No Sheria code writes it, so replies are normally matched by phone number (see below). |

## Lifecycle

| Status | How a record gets there |
|---|---|
| `Sent` | Created by the voice assistant's `send_staff_instruction` tool in this status, or by hand (default). |
| `Delivered` | Optional. It is treated exactly like `Sent` everywhere a status is tested. |
| `Completed` | The staff member replies on WhatsApp. The first reply closes the instruction, whatever it says. |
| `Overdue` | The daily job `mark_overdue_instructions` finds a `Sent` or `Delivered` instruction whose **Deadline** is before now. |

How an incoming staff message is matched (function `_handle_staff_reply` in `sheria.voice_assistant.webhook`):

1. If the WhatsApp message quotes another message, the system looks for a `Sent`/`Delivered` instruction whose **WhatsApp Message ID** equals the quoted message id.
2. Otherwise it takes the most recent `Sent`/`Delivered` instruction for the sender's phone number, ordered by **Sent At**.
3. If nothing matches the message is ignored: nothing is created and nobody is notified.

When an instruction is matched, **Status** becomes `Completed`, **Staff Reply** and **Completed At** are filled and any attachment is copied to **Reply Attachment**. If the reply (lower-cased) contains any of `can't`, `cannot`, `problem`, `delayed`, `unable`, `issue` or `stuck`, the principal also receives an immediate WhatsApp text:

```
STAFF ALERT
<staff member> replied with a problem:
"<reply>"
Re: <first 100 characters of the instruction>
```

Because only `Sent` and `Delivered` records are matched, **a reply never closes an `Overdue` instruction**. Change its status by hand if the work was done late.

The instruction text that the staff member receives is:

```
From <Company from Sheria Settings, or "Managing Partner">
----------------------
<instruction>
Case: <linked case>          (only when a case is linked)
Due: <deadline>              (only when a deadline is given)
----------------------
Reply to this message when done.
```

## Naming and type

- Naming: `SI-.#####` (for example `SI-00001`).
- Linked DocTypes: `Employee`, `Legal Case`, `Voice Command Log`.
- Not submittable, track changes off. Cannot be created through Data Import.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |

See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- `before_insert` sets **Sent At** to now when it is empty. There are no other validations: a manually created record can have any status.
- `mark_overdue_instructions` is registered as a `daily` scheduler event. It updates the status with a direct database write (no document events fire) and commits.
- The voice tool refuses to create the record and returns an error to the model when no active employee matches the name ("No active staff member found matching ..."), when several match (it asks the principal to choose) or when the employee has no `cell_number`.
- Instructions in `Sent`, `Delivered` or `Overdue` older than 24 hours appear in the next [Daily Brief](daily-brief.md) under `pending_staff_tasks`; completed ones appear under `staff_updates`.

## Related pages

- [Sheria Voice and WhatsApp](../workflows/sheria-voice-whatsapp.md)
- [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md)
- [Daily Brief](daily-brief.md), [Voice Command Log](voice-command-log.md), [Voice Conversation](voice-conversation.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
