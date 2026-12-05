---
title: Sheria Settings
order: 240
---

**Sheria Settings** is a single record that holds every application-wide option. Open it from **Settings > Sheria Settings** in the sidebar. System Manager has full rights; Legal Admin can read and write. For a guided walk-through of the tabs, with screenshots, see [Sheria Settings](../getting-started/sheria-settings.md).

## Tabs

| Tab | Holds |
|---|---|
| General | Sections for Brand, Calendar, company, admin email, default currency, case number prefix, reminder days and archive period; plus **WhatsApp Notifications** (the switch and options for client reminders), **Voice Assistant** and **Daily Brief Settings**. See [Sheria Voice](../workflows/sheria-voice-whatsapp.md). |
| AI Review | AI provider, model, fallback models and limits. See [AI Case Reviewer](../workflows/ai-case-reviewer.md). |
| Document Management | Document and Drive options. See [Document intelligence](../workflows/document-intelligence-and-drive.md). |
| Billing | Auto-submit Sales Invoices and the Default Billing Item. |
| Activity Timeline | Options for the case activity timeline. |

## Where related behaviour is configured

| Field | Configure it here |
|---|---|
| `case_number_prefix` | Case IDs follow `CASE-.YYYY.-.#####`. |
| `hearing_reminder_days` | The **Days Before** value on the Hearing Reminder notification. See [Notifications](../administration/notifications.md). |
| `auto_create_case_timeline` | The Status History table on the case. |
| `enable_client_portal`, `enable_online_booking` | Portal access is granted per client; see [Client portal](../workflows/client-portal-and-external-counsel.md). |
| `default_billing_type` | **Billing Type** on each case. |

`default_currency` supplies the currency symbol in the web app; money on desk forms uses the currency of the document.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Company | `company` | Link |  | Links to `Company`. |
| Admin Email | `admin_email` | Data |  | Format: Email. |
| Default Currency | `default_currency` | Link |  | Links to `Currency`. Default: `KES`. |
| Case Number Prefix | `case_number_prefix` | Data |  | Default: `CASE`. |
| Hearing Reminder Days | `hearing_reminder_days` | Int |  | Default: `7`. |
| Auto Create Case Timeline | `auto_create_case_timeline` | Check |  | Default: `1`. |
| Enable Client Portal | `enable_client_portal` | Check |  | Default: `1`. |
| Enable Online Booking | `enable_online_booking` | Check |  | Default: `1`. |
| Default Billing Type | `default_billing_type` | Select |  | Options: `Fixed`, `Hourly`, `Retainer`, `Contingency`, `Pro Bono`. Default: `Hourly`. |
| Archive After Years | `archive_after_years` | Int |  | Default: `2`. |
| Brand Name | `brand_name` | Data |  | Overrides the workspace name shown in the sidebar. Leave blank to keep the default. |
| Brand Logo | `brand_logo` | Attach Image |  | Shown in the sidebar above the brand name. Recommended 32x32 px PNG or SVG. |
| Favicon | `favicon` | Attach Image |  | Browser tab icon. Recommended 32x32 px PNG or ICO. |
| Event Notifications (JSON) | `event_notifications` | Code |  | Default reminder rules applied to new events. JSON array of {type, before, interval, time?} objects consumed by components/Calendar/EventNotifications.vue. Mirrors FCRM Settings.event_notifications. |
| All-Day Event Notifications (JSON) | `all_day_event_notifications` | Code |  | Default reminder rules applied to new all-day events. Same JSON shape as event_notifications; the time field is required for all-day rows. |
| Enable WhatsApp Notifications | `enable_whatsapp_notifications` | Check |  | Default: `0`. |
| WhatsApp Provider | `whatsapp_provider` | Select |  | Options: `frappe_whatsapp`, `Twilio`, `Meta Cloud API`. Shown when `enable_whatsapp_notifications`. |
| Enable Voice Assistant | `voice_assistant_enabled` | Check |  | Default: `0`. |
| Gemini API Key | `gemini_api_key` | Password |  | Shown when `voice_assistant_enabled`. |
| Google Cloud TTS API Key | `google_tts_api_key` | Password |  | Shown when `voice_assistant_enabled`. |
| Principal Phone | `principal_phone` | Data |  | International digits, no + prefix (e.g. 254712345678) Shown when `voice_assistant_enabled`. |
| WhatsApp App Secret | `whatsapp_app_secret` | Password |  | Meta App Secret. Inbound WhatsApp messages are ignored unless their X-Hub-Signature-256 matches. Shown when `voice_assistant_enabled`. |
| TTS Voice | `tts_voice` | Select |  | Options: `en-KE`, `sw-KE`, `en-US`. Default: `en-KE`. Shown when `voice_assistant_enabled`. |
| Daily Brief Time | `brief_time` | Time |  | In site system timezone (ensure EAT / Africa-Nairobi) Default: `07:00:00`. Shown when `voice_assistant_enabled`. |
| Conversation Timeout (minutes) | `conversation_timeout_minutes` | Int |  | Default: `30`. Shown when `voice_assistant_enabled`. |
| Gemini Flash Model | `gemini_flash_model` | Data |  | Default: `gemini-2.5-flash`. Shown when `voice_assistant_enabled`. |
| Gemini Pro Model | `gemini_pro_model` | Data |  | Default: `gemini-2.5-pro`. Shown when `voice_assistant_enabled`. |
| Enable AI Review | `ai_enabled` | Check |  | Advisory AI review/assistance via Ollama. Output is a draft for a lawyer to review — never autonomous legal advice. Default: `0`. |
| AI Provider | `ai_provider` | Select |  | ollama_cloud uses ollama.com (API key required); ollama uses a local server Options: `ollama_cloud`, `ollama`. Default: `ollama_cloud`. Shown when `ai_enabled`. |
| Ollama Base URL | `ollama_base_url` | Data |  | Cloud: https://ollama.com  \|  Local: http://localhost:11434 Default: `https://ollama.com`. Shown when `ai_enabled`. |
| Ollama API Key | `ollama_api_key` | Password |  | Required for Ollama Cloud. Get it from https://ollama.com Shown when `eval:doc.ai_enabled && doc.ai_provider=='ollama_cloud'`. |
| Ollama Model | `ollama_model` | Link |  | Primary model. Pick from the list or add a new Ollama Model record. Links to `Ollama Model`. Default: `kimi-k2.6`. Shown when `ai_enabled`. |
| Ollama Fallback Models | `ollama_fallback_models` | Table MultiSelect |  | Models tried in order if the primary is unavailable. Links to `Sheria Ollama Fallback`. Shown when `ai_enabled`. |
| Temperature | `ai_temperature` | Float |  | 0 = deterministic output (recommended). Default: `0.0`. Shown when `ai_enabled`. |
| Max Tokens | `ai_max_tokens` | Int |  | Default: `1024`. Shown when `ai_enabled`. |
| Drive Team | `drive_team` | Link |  | Frappe Drive team that stores case documents. Auto-provisioned on install; leave blank to auto-create. Links to `Drive Team`. |
| Auto-submit Sales Invoices | `auto_submit_invoices` | Check |  | When enabled, invoices generated from legal fees, consultations, service requests and timesheets are submitted automatically. Leave off to create drafts for review. Default: `0`. |
| Default Billing Item | `default_service_item` | Link |  | Item used on generated invoice lines. Auto-created (LEGAL-SERVICES) on first invoice if left blank. Links to `Item`. |
| Timeline Preferences (JSON) | `timeline_preferences` | Long Text |  | JSON shape consumed by useTimelinePreferences() in the frontend. Stores which activity types are shown/hidden and their display order. Mirrors the FCRM Settings crm_timeline_timestamp_format/crm_timeline_sort_order pattern, but as free-form JSON so the frontend can extend it without schema migrations. Global to the workspace (matches CRM's singleton model). |
| Preferences (JSON) | `preferences` | Long Text |  | Generic JSON for future per-record or global preferences that don't yet warrant a dedicated field. Keep small and document the shape in code; long-lived data should be promoted to typed fields. |

## Naming and type

- DocType: `Sheria Settings` (module Sheria), single (settings).
- Naming: `hash`.
- Linked DocTypes: `Company`, `Currency`, `Ollama Model`, `Drive Team`, `Item`.
- Track changes: no.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes |  |  |  |
