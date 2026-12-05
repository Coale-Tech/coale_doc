---
title: Voice and WhatsApp setup
order: 60
---

This page switches on the voice assistant: the principal's WhatsApp number, the Google Gemini and Google Cloud Text-to-Speech credentials, the Meta app secret that authenticates incoming messages, and the Employee phone numbers that staff replies are matched against. Day-to-day use is in [Sheria Voice and WhatsApp](../workflows/sheria-voice-whatsapp.md).

**Who does it:** a System Manager. All voice DocTypes are System Manager only.

> The feature sends firm data to Google (Gemini and Text-to-Speech) and uses WhatsApp for delivery. Read the data note on the workflow page and decide whether it fits your confidentiality obligations before you enable it.

## What you need

| Item | Where you get it | Used for |
|---|---|---|
| `frappe_whatsapp` app, installed on the site, with an active **WhatsApp Account** (token, phone number ID) and Meta's webhook pointed at the site | The `frappe_whatsapp` app and the Meta developer dashboard | Receiving messages (Incoming WhatsApp Message) and sending texts and voice notes. |
| **WhatsApp App Secret** | Meta developer dashboard, app settings | Verifying that incoming webhook calls really come from Meta. |
| **Gemini API Key** | Google AI Studio | Understanding commands and writing replies and briefs. |
| **Google Cloud TTS API Key** | Google Cloud console, with the Cloud Text-to-Speech API enabled | Turning replies and briefs into voice notes. |
| The principal's WhatsApp number | The managing partner | The only number the assistant answers. |
| Employee **Cell Number** on each staff member | Employee records | Matching staff replies. |

The Python libraries `google-genai` and `google-cloud-texttospeech` are installed with the app.

## Steps

### 1. Open the Voice Assistant tab

1. Open `/desk/sheria-settings` and click the **Voice Assistant** tab. Until **Enable Voice Assistant** is ticked, only that checkbox is shown.

![Voice Assistant tab, disabled](../images/voice-and-whatsapp-setup-01-voice-tab-disabled.png)

### 2. Enable and fill in the credentials

1. Tick **Enable Voice Assistant**. The remaining fields appear.
2. Fill the fields below and save.

![Voice Assistant tab, enabled](../images/voice-and-whatsapp-setup-02-voice-tab-enabled.png)

The tabs of Sheria Settings also carry a few unrelated fields (for example Favicon, Brand Name and the calendar notification rules). Ignore them here; only the fields listed in the table below belong to the voice assistant. The screenshot shows the form with the checkbox ticked on screen only; nothing was saved, so the values are blank.

| Field label | Fieldname | Default | Notes |
|---|---|---|---|
| Enable Voice Assistant | `voice_assistant_enabled` | Off | Master switch. When off, incoming messages, the daily brief and every voice action are ignored. |
| Gemini API Key | `gemini_api_key` | None | Password field. |
| Google Cloud TTS API Key | `google_tts_api_key` | None | Password field. |
| Principal Phone | `principal_phone` | None | International digits, no `+` (for example `254712345678`). |
| WhatsApp App Secret | `whatsapp_app_secret` | None | Password field. Incoming messages are ignored unless their `X-Hub-Signature-256` header matches an HMAC of the body made with this secret. With no secret set, **every** incoming message is rejected. |
| TTS Voice | `tts_voice` | `en-KE` | `en-KE`, `sw-KE` or `en-US`; they use Google voices `en-KE-Standard-A`, `sw-KE-Standard-A` and `en-US-Standard-C`. |
| Daily Brief Time | `brief_time` | `07:00:00` | In the site's system time zone; make sure it is Africa/Nairobi. Only the hour is used. |
| Conversation Timeout (minutes) | `conversation_timeout_minutes` | 30 | Idle time after which a [Voice Conversation](../reference/voice-conversation.md) is closed. A blank or zero value means 30. |
| Gemini Flash Model | `gemini_flash_model` | `gemini-2.5-flash` | Model for commands. |
| Gemini Pro Model | `gemini_pro_model` | `gemini-2.5-pro` | Model for the daily brief. |

The principal phone is checked when you save:

| Message | Rule |
|---|---|
| `Principal Phone must be international digits without + prefix (e.g. 254712345678)` | Must be 10 to 15 digits, nothing else. |
| `Principal Phone must be international format, not local (e.g. 254712345678 not 0712345678)` | A leading `0` is rejected. |

Keys are stored encrypted. Anyone with write access to Sheria Settings can replace them; the voice records themselves can be read only by a System Manager.

### 3. The WhatsApp Notifications tab

The **WhatsApp Notifications** tab has **Enable WhatsApp Notifications** and **WhatsApp Provider** (`frappe_whatsapp`, `Twilio` or `Meta Cloud API`). These govern the hearing reminders and other notifications described in [Hearings and reminders](../workflows/hearings-and-reminders.md). The voice assistant does not read them: its WhatsApp texts are sent by inserting an Outgoing WhatsApp Message, which `frappe_whatsapp` delivers, whether or not **Enable WhatsApp Notifications** is on, and the assistant's voice notes are uploaded with the token of the first active WhatsApp Account.

![WhatsApp Notifications tab](../images/voice-and-whatsapp-setup-03-whatsapp-tab.png)

### 4. Set staff phone numbers

1. Open each Employee who will receive instructions and fill **Cell Number** with the same international digits that WhatsApp reports as the sender (no `+`, no spaces).
2. The employee's status must be Active; only Active employees appear in the assistant's staff list and are matched on reply.

### 5. Point Meta at the site

Configure the webhook in the `frappe_whatsapp` app and in Meta's dashboard as that app documents. Sheria needs nothing more: it reacts to the Incoming WhatsApp Message record that `frappe_whatsapp` creates and checks the signature itself.

### 6. Run the checks

1. Make sure the scheduler and the `short` worker are running ([Scheduled jobs](scheduled-jobs.md)).
2. From the principal's phone send "What hearings do I have today?". A voice reply should arrive.
3. If nothing arrives, follow the table below.

## Troubleshooting

| Symptom | Where to look |
|---|---|
| Error Log entry `Sheria voice: WhatsApp signature check failed` | The message arrived without a valid signature: **WhatsApp App Secret** is empty or is not the one for the Meta app that sends the webhook. Messages that were created inside Desk instead of through Meta's webhook have no signature and are rejected too. |
| No Error Log entry and no reply | **Enable Voice Assistant** is off, or the sender is not the principal number or an Active Employee's cell number (digits must match exactly). |
| Error Log entry `Sheria: principal voice command failed` | The traceback shows the failing step, typically an invalid Gemini key, a quota error or a missing library. The principal also receives `Sorry, I ran into an error processing that request. Please try again or contact IT support.` |
| Text reply instead of voice | Error Log entry `Voice Assistant Error`: the Text-to-Speech key, the WhatsApp Account token or the media upload failed. |
| Instructions are not delivered | Error Log entry `WhatsApp Error`: check the employee's number and the WhatsApp Account. |
| No daily brief | Voice assistant off or **Principal Phone** empty; scheduler not running; see [Daily Brief](../reference/daily-brief.md). |

More checks are in [Troubleshooting](troubleshooting.md) and the messages are listed in [Error messages](error-messages.md).

> **Requires external service configuration:** a WhatsApp Account, a Gemini key and Google Text-to-Speech credentials.

## Related pages

- [Sheria Voice and WhatsApp](../workflows/sheria-voice-whatsapp.md)
- [Staff Instruction](../reference/staff-instruction.md), [Voice Command Log](../reference/voice-command-log.md), [Daily Brief](../reference/daily-brief.md)
- [Sheria Settings](../reference/sheria-settings.md)
- [AI and voice internals](../developer/ai-and-voice-internals.md)
- [Scheduled jobs](scheduled-jobs.md)
