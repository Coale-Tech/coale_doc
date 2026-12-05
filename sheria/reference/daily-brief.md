---
title: Daily Brief
order: 270
---

A **Daily Brief** is the record of one spoken morning briefing for the managing partner (the "principal"): the data that was gathered, the summary text the model wrote from it, the generated voice note and whether it reached WhatsApp. Records are created by the hourly scheduler job described in [Sheria Voice and WhatsApp](../workflows/sheria-voice-whatsapp.md); you rarely create one by hand.

**Module:** Voice Assistant. **Kind:** standard DocType, no workflow, no child tables.

![Daily Brief list view](../images/daily-brief-01-list.png)

![Daily Brief form](../images/daily-brief-02-form.png)

The records in the screenshots are sandbox data written for this documentation. No briefing was generated or sent.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Brief Date | `brief_date` | Date | No | The date the brief was generated for (set to the day the job ran). The scheduler uses it to avoid sending a second brief on the same day. |
| Delivery Status | `delivery_status` | Select | No | `Generated`, `Sent`, `Delivered` or `Failed`. Default `Generated`. See the status table below. |
| Sent At | `sent_at` | Datetime | No | Read-only. Set when the voice note has been produced and the record is saved as `Sent`. Also the reference point for "since the last brief" when the next brief gathers data. |
| Word Count | `word_count` | Int | No | Read-only. Number of words in **Summary Text**, counted by splitting on whitespace. |
| Est. Duration (seconds) | `estimated_duration_seconds` | Int | No | Read-only. Word count divided by 2.5 (about 150 spoken words a minute), rounded down. |
| Summary Text | `summary_text` | Long Text | No | The briefing the model wrote from the raw data. This exact text is what is converted to speech. |
| Audio File | `audio_file` | Attach | No | The generated OGG/Opus voice note, stored as a private file attached to this record (`daily_brief_<date>.ogg`). |
| Raw Data | `raw_data` | JSON | No | The data gathered for the brief, as JSON. It is also what was sent to the model, so it shows exactly what left the system. |
| Sections Included | `sections_included` | JSON | No | JSON list of the section keys that had content (see below). |

### Delivery Status

| Status | Meaning | Set by |
|---|---|---|
| `Generated` | Record created, summary written, voice note not yet produced. | `generate_and_send_brief` when the record is inserted. |
| `Sent` | The voice note was synthesised and saved, and the WhatsApp send was attempted. | The delivery step, before the WhatsApp upload is made. |
| `Delivered` | Optional. Set it by hand if you track delivery receipts yourself. The scheduler treats `Delivered` the same as `Sent`. | Manual only. |
| `Failed` | Text-to-speech, saving the file or the WhatsApp send raised an error. The error is written to the Error Log under **Voice Assistant Error**. | The delivery step's exception handler. |

### Sections in Raw Data

`gather_brief_data` collects eight sections. **Sections Included** lists the keys whose value is not empty. `financial_summary` is always present because it is a dictionary of totals.

| Key | Content | Selection |
|---|---|---|
| `todays_hearings` | Case Hearing name, case, court, judge, time, type | Hearing date is today and status is `Scheduled`, ordered by time. |
| `urgent_deadlines` | Legal Case name, client, deadline date, assigned lawyer | Case status not `Closed`/`Archived` and `deadline_date` within the next 3 days. |
| `staff_updates` | Staff member, instruction, reply, completion time | [Staff Instructions](staff-instruction.md) completed since the last brief. |
| `pending_staff_tasks` | Staff member, instruction, deadline, sent time, status | Staff Instructions in `Sent`, `Delivered` or `Overdue` that were sent more than 24 hours ago. |
| `new_documents` | Parent case, document name, type, creation | Rows in the case documents table created since the last brief (maximum 20). |
| `case_changes` | Case, comment text, creation | `Info` comments on Legal Cases since the last brief (maximum 20). |
| `financial_summary` | Outstanding and overdue receivables (count and total) and total client trust balance | Submitted Sales Invoices with an outstanding amount; `trust_balance` summed from Customers. |
| `new_inquiries` | Lead name, source fields that exist on Lead | Leads created since the last brief (maximum 10). |

"Since the last brief" means the `sent_at` of the most recent brief whose status is `Sent` or `Delivered`. If there is none, the start of yesterday is used.

## Naming and type

- Naming: `DB-.#####` (for example `DB-00001`).
- Module: Voice Assistant. No linked DocTypes, no child tables, not submittable.
- Track changes: off. Cannot be created through Data Import.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |

No other role has access. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The DocType has no validation of its own. Everything is done by `sheria.voice_assistant.daily_brief`:

- `scheduled_daily_brief` runs every hour (scheduler event `hourly`). It does nothing unless **Enable Voice Assistant** is on in [Sheria Settings](sheria-settings.md), the current hour equals the hour of **Daily Brief Time**, and no brief dated today is already `Sent` or `Delivered`. Only the hour is compared, so a time of `07:45:00` runs in the 07:00 hour.
- `generate_and_send_brief` returns without doing anything unless the voice assistant is enabled and a **Principal Phone** is set.
- The summary is written by the Gemini Pro model named in **Gemini Pro Model** (default `gemini-2.5-pro`). If that call fails, no Daily Brief record is created and the error is raised to the scheduler log.
- A brief with status `Failed` is not retried by the code. It would be attempted again only if the hourly job runs a second time inside the same hour, or on the next day.
- After a successful send, the job opens (or refreshes) a [Voice Conversation](voice-conversation.md) with **Triggered By** `Daily Brief`, so the principal's reply to the brief continues in the same conversation.

> **Requires external service configuration:** a WhatsApp Account, a Gemini key and Google Text-to-Speech credentials.

## Related pages

- [Sheria Voice and WhatsApp](../workflows/sheria-voice-whatsapp.md)
- [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md)
- [Voice Conversation](voice-conversation.md), [Voice Command Log](voice-command-log.md), [Staff Instruction](staff-instruction.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
