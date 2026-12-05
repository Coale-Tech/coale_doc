---
title: Sheria Voice and WhatsApp
order: 90
---

The voice assistant lets the managing partner run the practice from WhatsApp: ask about today's hearings, a case or the firm's receivables by voice note or text, tell staff to do something, and receive a spoken briefing every morning. The assistant answers with a voice note, and staff replies are tracked automatically. This page covers the daily use and what the system does behind the scenes. Installation and credentials are in [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md).

**Goal:** operate matters by WhatsApp voice, give staff instructions and track their replies.

**Who uses it:** one person, the **principal**, whose WhatsApp number is set in [Sheria Settings](../reference/sheria-settings.md). Staff only reply to messages they receive. Setup and the records it creates are System Manager only.

> Anything the principal says is processed by Google Gemini and answered with Google Cloud Text-to-Speech. The prompt includes the firm name, the active staff list (names and designations) and up to 100 open cases (case number and client), and the tools return live case, hearing, task, document and financial data. Confirm that this is acceptable under your client confidentiality obligations before enabling it.

## Before you start

- [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md) is complete: voice assistant enabled, Gemini and Google TTS keys, principal phone, WhatsApp app secret, and an active WhatsApp Account in the `frappe_whatsapp` app that receives Meta's webhooks.
- Each staff member you will instruct has an Active Employee record with the **Cell Number** (`cell_number`) in the same international digit form WhatsApp reports (for example `254700000000`, no `+`).

## What the principal can ask

The assistant has 13 tools. It decides which to use from what you say.

| You say (example) | Tool | What it does |
|---|---|---|
| "What hearings do I have today?" / "...this week?" | `get_todays_hearings` | Lists `Scheduled` hearings from today up to the number of days ahead you asked. |
| "Summarise the Example Holdings matter." | `get_case_summary` (alias `get_case_status`) | Finds the case by exact name, then by partial match on open cases, then by client; returns client, status, type, assigned lawyer, deadline and court. If several match it lists them and asks which. |
| "What is pending on tasks?" | `get_pending_tasks` | Up to 20 Tasks that are Open, Working or Pending Review. |
| "How are we doing on receivables?" | `get_financial_summary` | Outstanding and overdue Sales Invoice totals and counts, and the total client trust balance. |
| "What does Example Client owe?" | `get_client_balance` | Outstanding amount and trust balance for one client. |
| "Any new documents this week?" | `get_recent_documents` | Up to 20 recent case documents (default 7 days). |
| "Tell Sam to collect the ruling by Friday." | `send_staff_instruction` | Creates a [Staff Instruction](../reference/staff-instruction.md) and WhatsApps the staff member. |
| "What has the team replied?" | `get_staff_updates` | Pending, recently completed and overdue instructions, for one person or everyone. |
| "List open cases." | `get_case_list` | Up to 30 cases; by default all that are not Closed or Archived. |
| "Log two hours on case 345 for drafting." | `create_time_entry` | Adds a billable Timesheet row for the case's assigned lawyer. Hours must be between 0 and 24. |
| "Note on case 345: client called." | `create_case_activity` | Adds an Info comment to the case timeline (up to 2,000 characters). |
| "Move the hearing to 20 March." | `reschedule_hearing` | Changes the hearing date. Refuses past dates and unknown hearings. |

Limits stated in the assistant's instructions: it cannot approve payments, delete or cancel anything or contact clients, and it asks you to confirm before rescheduling or any money-related action. Treat rescheduling and time entries as real changes.

The assistant makes at most 5 tool-calling rounds per message. If a tool fails, the error is passed back to the model, which tells you in its reply.

## Steps

### 1. Send a command

1. From the principal's WhatsApp number, send a voice note or text to the firm's WhatsApp business number.
2. The assistant replies with a voice note once the model and speech synthesis have finished. If speech synthesis or the upload fails, the same answer arrives as a text message.

Behind the scenes (the whole chain runs as background work):

1. Meta delivers the message to the `frappe_whatsapp` webhook, which stores an Incoming **WhatsApp Message**. Sheria listens to that event.
2. Sheria checks the webhook signature (`X-Hub-Signature-256`, an HMAC of the request body with the **WhatsApp App Secret**). If the secret is missing or the signature is wrong the message is dropped and the Error Log shows `Sheria voice: WhatsApp signature check failed`.
3. The sender is matched: the exact **Principal Phone** goes to the assistant; an Active Employee whose `cell_number` equals the sender goes to staff reply handling; any other sender is ignored.
4. For the principal, a [Voice Conversation](../reference/voice-conversation.md) is found or opened (idle conversations are closed after the configured timeout, 30 minutes by default), the model runs with the recent history, and a [Voice Command Log](../reference/voice-command-log.md) is written.
5. The reply is turned into an OGG voice note in the configured voice (`en-KE`, `sw-KE` or `en-US`) and sent through the WhatsApp Cloud API.

![Voice Command Log list](../images/voice-command-log-01-list.png)

### 2. Instruct staff

1. Say or type, for example, "Tell Sam Example to file the response for case 345 by Friday."
2. The assistant finds the active employee by name. If two employees match, it asks which one you mean; if the employee has no cell number it says so.
3. A Staff Instruction is created with status `Sent` and the staff member receives a WhatsApp text with the firm name, your instruction, the case and due date if given, and `Reply to this message when done.`

![Staff Instruction list](../images/staff-instruction-01-list.png)

### 3. Track replies

1. When the staff member replies, the instruction becomes `Completed` and the reply text and any attachment are stored.
2. If the reply contains one of the words `can't`, `cannot`, `problem`, `delayed`, `unable`, `issue` or `stuck`, you receive an immediate `STAFF ALERT` text with the reply.
3. Instructions with a deadline that passes without a reply are marked `Overdue` by a daily job. A reply no longer matches an `Overdue` instruction, so close it by hand if the work was done late.
4. Ask "what has the team replied?" or read the next morning brief.

Replies are matched to the instruction by quoting the original message or, more commonly, by the staff phone number and the latest open instruction. A staff member with two open instructions should reply to the right one by quoting it, or the newest instruction is the one that closes.

### 4. Receive the daily brief

1. Make sure **Enable Voice Assistant** is on and **Daily Brief Time** is set (default 07:00 in the site's time zone).
2. Once an hour the scheduler checks whether the current hour equals the brief hour and no brief was sent today. If so it gathers hearings, deadlines in the next 3 days, staff updates, pending instructions older than 24 hours, new documents, case comments, financial totals and new leads.
3. Gemini Pro writes a spoken summary of about 600 to 800 words, which is converted to a voice note and sent to the principal. A [Daily Brief](../reference/daily-brief.md) records the text, the raw data and the audio.
4. The principal's reply to the brief continues in the active conversation (one is opened, marked as started by the brief, when none is active).

![Daily Brief list](../images/daily-brief-01-list.png)

## Verify

1. Send "What hearings do I have today?" from the principal's phone. A voice note arrives, and a Voice Command Log appears with `get_todays_hearings` as **Detected Intent**.
2. Instruct a test employee. A Staff Instruction with status `Sent` appears and the employee's phone receives the text.
3. Have the employee reply. The instruction shows `Completed` with the reply.
4. Next morning, a Daily Brief with status `Sent` and an audio file exists.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| No reaction at all | **Enable Voice Assistant** is off, the sender is not the principal or an active employee phone, or the signature check failed. | Check settings; compare the number digit by digit with the WhatsApp sender; look for `Sheria voice: WhatsApp signature check failed` in the Error Log. |
| Signature check failed | **WhatsApp App Secret** is empty or does not match the Meta app. | Copy the App Secret from the Meta app dashboard into Sheria Settings. |
| Reply is `Sorry, I ran into an error processing that request. Please try again or contact IT support.` | An exception in the model call or tools. | Open Error Log, entry `Sheria: principal voice command failed`. Typical causes: an invalid Gemini key or an exhausted quota. |
| Replies arrive as text, not voice | Google TTS key invalid, or the WhatsApp media upload failed. | Check the Error Log entry `Voice Assistant Error`. |
| Staff instruction not delivered | The employee has no `cell_number`, or WhatsApp is not configured. The error is logged as `WhatsApp Error`. | Fix the number format and the WhatsApp Account. |
| Staff reply ignored | The sender's number does not equal the employee's cell number, or the instruction is `Overdue`. | Correct the number or set the status manually. |
| No brief in the morning | Voice off, no principal phone, scheduler not running, or the brief hour already passed. | See [Scheduled jobs](../administration/scheduled-jobs.md). |

> **Requires external service configuration:** a WhatsApp Account, a Gemini key and Google Text-to-Speech credentials.

## Related pages

- [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md)
- [AI and voice internals](../developer/ai-and-voice-internals.md)
- [Staff Instruction](../reference/staff-instruction.md), [Voice Command Log](../reference/voice-command-log.md), [Voice Conversation](../reference/voice-conversation.md), [Daily Brief](../reference/daily-brief.md)
- [Hearings and reminders](hearings-and-reminders.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
