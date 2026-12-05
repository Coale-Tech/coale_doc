---
title: Sheria Settings
order: 30
---

**Sheria Settings** is a single record (a Frappe *Single* DocType) that holds every site-wide switch for the app. Open it from the search bar (`Sheria Settings`) or from the settings screen of the [single-page app](frontend-access.md). Read access belongs to System Manager and Legal Admin; only System Manager can create or delete it, and Legal Admin can read and write it.

![Sheria Settings, General tab](../images/sheria-settings-01-general.png)

The form has five tabs: **General** (with sections for Brand, Calendar, WhatsApp Notifications, Voice Assistant and Daily Brief Settings), **AI Review**, **Document Management**, **Billing** and **Activity Timeline**.

## General tab

| Field | Fieldname | What it does |
|---|---|---|
| Company | `company` | The Company used for Sales Orders, Sales Invoices and Purchase Invoices. If empty, billing falls back to the global default company. With neither, billing stops with `No company is configured. Set a company in Sheria Settings to bill clients.` |
| Admin Email | `admin_email` | Receives the message sent from the public contact form (`sheria.api.submit_contact`). |
| Default Currency | `default_currency` | Default `KES`. Supplies the currency symbol shown by the single-page app's dashboard. |
| Archive After Years | `archive_after_years` | The monthly archive job moves cases that are Closed, have a Closed Date and were closed more than this many years ago to Archived. Default `2`. See [Scheduled jobs](../administration/scheduled-jobs.md). |
| Case Number Prefix | `case_number_prefix` | Default `CASE`. Case IDs follow the naming series `CASE-.YYYY.-.#####`. |
| Hearing Reminder Days | `hearing_reminder_days` | Default `7`. The lead time of the hearing reminder email is the *Days Before* value on the **Hearing Reminder** notification. |
| Auto Create Case Timeline | `auto_create_case_timeline` | Default on. Status history is recorded on every case. |
| Enable Client Portal | `enable_client_portal` | Default on. Client access is controlled by roles. See [Roles and permissions](roles-and-permissions.md). |
| Enable Online Booking | `enable_online_booking` | Default on. Records whether online booking is offered. |
| Default Billing Type | `default_billing_type` | Default `Hourly`. The Billing Type of each Legal Case is set on the case. |

### Brand

| Field | Fieldname | What it does |
|---|---|---|
| Brand Name | `brand_name` | Replaces the workspace name in the sidebar of the single-page app. Blank keeps the default. |
| Brand Logo | `brand_logo` | Shown above the brand name. 32 x 32 px PNG or SVG recommended. |
| Favicon | `favicon` | Browser tab icon. 32 x 32 px PNG or ICO recommended. |

### Calendar

`event_notifications` and `all_day_event_notifications` are JSON arrays of reminder rules (`type`, `before`, `interval`, and `time` for all-day events). The single-page app applies them to new calendar events.

### WhatsApp Notifications

| Field | Fieldname | What it does |
|---|---|---|
| Enable WhatsApp Notifications | `enable_whatsapp_notifications` | Master switch. The daily hearing reminder, weekly client updates, fee reminders and the case-update hook only send when this is ticked. Default off. |
| WhatsApp Provider | `whatsapp_provider` | `frappe_whatsapp`, `Twilio` or `Meta Cloud API`. Shown when the switch is on. |

See [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md).

### Voice Assistant and Daily Brief

These fields appear when **Enable Voice Assistant** is ticked: `gemini_api_key`, `google_tts_api_key`, `principal_phone`, `whatsapp_app_secret`, `tts_voice` (`en-KE`, `sw-KE`, `en-US`), `brief_time` (default 07:00), `conversation_timeout_minutes` (default 30), `gemini_flash_model` and `gemini_pro_model`. They are described in [Sheria Voice (WhatsApp)](../workflows/sheria-voice-whatsapp.md) and [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md).

## AI Review tab

| Field | Fieldname | What it does |
|---|---|---|
| Enable AI Review | `ai_enabled` | Turns on advisory AI reviews of cases, hearings, consultations, feedback and templates. Output is a draft for a lawyer to check. Default off. |
| AI Provider | `ai_provider` | `ollama_cloud` (default; needs an API key) or `ollama` (a local server). |
| Ollama Base URL | `ollama_base_url` | Default `https://ollama.com`. For a local server use its address, for example `http://localhost:11434`. |
| Ollama API Key | `ollama_api_key` | Required for Ollama Cloud. |
| Ollama Model | `ollama_model` | Primary model. Link to the [Ollama Model](../reference/ollama-model.md) list; default `kimi-k2.6`. |
| Ollama Fallback Models | `ollama_fallback_models` | Models tried in order when the primary is unavailable. |
| Temperature | `ai_temperature` | `0` is deterministic and recommended. |
| Max Tokens | `ai_max_tokens` | Default `1024`. |

See [AI providers and models](../administration/ai-providers-and-models.md) and the [AI case reviewer](../workflows/ai-case-reviewer.md).

## Document Management tab

| Field | Fieldname | What it does |
|---|---|---|
| Drive Team | `drive_team` | The Frappe Drive team that holds case folders. Leave blank to let Sheria create it. See [Document intelligence and Drive](../workflows/document-intelligence-and-drive.md). |

## Billing tab

![Sheria Settings, Billing tab](../images/sheria-settings-02-billing.png)

| Field | Fieldname | What it does |
|---|---|---|
| Auto-submit Sales Invoices | `auto_submit_invoices` | When ticked, invoices generated from legal fees, consultations, service requests and timesheets are submitted immediately. Leave off to create drafts that someone reviews. Default off. |
| Default Billing Item | `default_service_item` | The Item used on generated invoice lines. If blank, Sheria creates a non-stock item with code `LEGAL-SERVICES` (name "Legal Services") the first time it bills. |

## Activity Timeline and Other Preferences

`timeline_preferences` and `preferences` hold JSON written by the single-page app (which activity types are shown, and generic preferences). Do not edit them by hand.

## Related pages

- [First run checklist](first-run-checklist.md)
- [Sheria Settings reference](../reference/sheria-settings.md)
- [Billing and invoicing](../workflows/billing-and-invoicing.md)
