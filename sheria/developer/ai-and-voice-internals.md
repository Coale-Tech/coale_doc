---
title: AI and voice internals
order: 50
---

This page is for developers who need to change or extend Sheria's AI reviewers, the voice assistant, document OCR or cloud sync. It maps each feature to its code, hooks, queues and failure behaviour. Behaviour was read from the source; nothing here was exercised against live providers. For the user-facing view see [AI case reviewer](../workflows/ai-case-reviewer.md), [Sheria Voice and WhatsApp](../workflows/sheria-voice-whatsapp.md), [Document intelligence and Drive](../workflows/document-intelligence-and-drive.md) and [Cloud sync](../workflows/cloud-sync.md). Hook registration in general is in [Hooks and configuration](hooks-and-configuration.md), and how to add your own code in [Extending](extending.md).

## Package map

| Package (under `sheria/`) | Purpose |
|---|---|
| `ai/` | Ollama client, provider factory, per-DocType reviewers, auto-review triggers, email assistant, whitelisted test endpoints. |
| `voice_assistant/` | WhatsApp webhook handler, Gemini agent and tool declarations, text-to-speech, daily brief, the four voice DocTypes. |
| `document_intelligence/` | OCR engine, Drive File hook, search API, Document OCR Index DocType. |
| `cloud_sync/` | OAuth flow, sync engine, whitelisted API, Cloud Storage Connection DocType. |
| `legal_practice/drive_integration.py` | Firm Drive team, case folders and access grants. |
| `legal_practice/whatsapp_hooks.py` | `send_whatsapp_to_lawyer` and the hearing reminder senders. |

## Hooks that drive the features

| Event | Handler | Notes |
|---|---|---|
| `Legal Case` `after_insert` | `sheria.ai.auto_review.on_legal_case_insert`; Drive folder provisioning | Both enqueue after commit. Case review is skipped when `frappe.flags.in_import` is set. |
| `Legal Case` `on_update` | Drive access sync (`sync_case_access`) | Re-grants and revokes when the lawyer or client changes. |
| `Case Hearing` `on_update` | `sheria.ai.auto_review.on_case_hearing_update` | Fires on every save while `status == "Completed"`; skipped with `in_import`. |
| `Contract` and `Contract Version` `after_insert` | `enqueue_contract_review` | Checks that AI is enabled, does not check `in_import`. |
| `WhatsApp Message` `after_insert` | `sheria.voice_assistant.webhook.on_whatsapp_message` | Incoming messages only. |
| `Drive File` `after_insert` | `sheria.document_intelligence.hooks_impl.on_drive_file_created` | Does nothing if the DocType does not exist in your Drive release. |
| Scheduler `hourly` | `sheria.voice_assistant.daily_brief.scheduled_daily_brief` | Gated by the voice settings. |
| Scheduler `daily` | `StaffInstruction` overdue marking (`mark_overdue_instructions`) | Direct DB update, no document events. |
| Realtime | `sheria_ai_review_done` | Published to the enqueuing user when a review ends; the Desk forms reload on it. |

`sync_all_enabled_connections` in `cloud_sync/sync_engine.py` syncs every enabled connection. Add a Scheduled Job Type that points at it to run it automatically.

## AI layer

### Gating and providers

- `review.require_ai_enabled()` raises `frappe.ValidationError("AI Review is disabled in Sheria Settings")` unless `Sheria Settings.ai_enabled`.
- `AIProviderFactory.get_client()` maps both `ollama_cloud` and `ollama` to `OllamaClient`; an unknown value falls back to `ollama_cloud`. `OllamaClient.is_enabled` is false when AI is disabled, the provider is unknown or Cloud has no key.
- Base URL: Sheria Settings value, then env `OLLAMA_BASE_URL`, then `https://ollama.com` (cloud) or `http://localhost:11434` (local). API key: the `ollama_api_key` password, then env `OLLAMA_API_KEY`.

### Calling the model

- Endpoint: `POST {base}/v1/chat/completions`, `stream: false`, 180 second timeout. If the content is empty it retries on the native `/api/chat`.
- Model chain: primary `ollama_model`, then `ollama_fallback_models` rows in order, de-duplicated. Local servers also merge models from `/api/tags` (5 second timeout); cloud returns the configured models only.
- `chat_completion` tries each model until one returns non-empty content. Otherwise it returns a string starting with `[AI_ERROR] ` carrying the last error, and `review.complete` raises on that prefix.
- Error texts: `Model '<m>' not found at <url>.` (404), `Ollama error (HTTP n): ...`, `Cannot connect to Ollama at <url>.`, `Ollama timeout for model <m>.`, `Ollama is not enabled. Configure it in Sheria Settings.`, `No AI models are configured.`.
- Defaults: temperature 0, `max_tokens` 1024 when blank.

### Reviewers

Every reviewer follows the same shape: `run_*` (whitelisted; checks write permission, sets status `Pending`, enqueues to the `short` queue) then `review_*_bg` (builds the prompt, calls `review.complete`, parses, writes, publishes realtime). All of them prepend `REVIEW_DISCLAIMER` to the system prompt.

| DocType | Module | Whitelisted entry | Fields written |
|---|---|---|---|
| Legal Case | `case_reviewer` | `run_case_review` | `ai_summary`, `ai_risk_flags`, `ai_suggested_next_steps`, `ai_missing_info` |
| Case Hearing | `hearing_reviewer` | `run_hearing_review` | `ai_summary`, `ai_client_update`, `ai_next_steps` |
| Consultation | `consultation_reviewer` | run function in the module | `ai_summary`, `ai_key_issues`, `ai_action_items`, `ai_suggested_followup` |
| Client Feedback | `feedback_reviewer` | run function in the module | `ai_sentiment`, `ai_themes`, `ai_summary`, `ai_suggested_response` |
| Legal Document Template | `document_reviewer` | run function in the module | `ai_summary`, `ai_risk_flags`, `ai_missing_clauses`, `ai_suggested_improvements` |
| Contract | `contract_reviewer` | `run_contract_review` | `ai_summary`, `ai_key_terms`, `ai_risk_flags`, `ai_missing_clauses`, `ai_redline_suggestions` |

Common behaviour:

- Common fields: `ai_review_status`, `ai_review_notes` (raw reply, up to 100,000 characters), `ai_reviewed_on`, `ai_model_used` (the configured primary model, not necessarily the one that answered).
- `parse_ai_json` accepts code fences and surrounding prose. If parsing fails the status is still `Reviewed` and only the notes are filled.
- `strip_html` clips input text (4,000 characters by default; the reviewers use smaller per-field limits, for example case description 3,000, template 5,000, email draft 6,000). Structured output fields are clipped to 4,000 characters (2,000 for feedback themes and summary).
- Writes use `doc.db_set(..., update_modified=False)`: no `modified` change, no document events, no versioning.
- `mark_failed` writes status `Failed` and `AI Review failed: <error>` into the notes. A disabled AI setting therefore shows as `Failed` for case and hearing jobs.

### Email assistant

`sheria.ai.email_assistant.enhance_email(draft, case, subject)`, with the SPA wrapper `sheria.api.enhance_email`: requires read permission on the case (or write on Legal Case when no case is given), rejects an empty draft with `Write a draft first, then enhance it with AI.`, returns the text and never sends. The Desk composer wiring is `add_ai_enhance` in `public/js/legal_case.js`; it uses `dialog.add_custom_action`.

### Adding a reviewer

1. Add the `ai_*` fields to the DocType (see [Custom fields](../reference/custom-fields.md) if they live on a core DocType).
2. Create `ai/<name>_reviewer.py` with a whitelisted `run_*` and a `review_*_bg` that calls `require_ai_enabled`, `complete`, `parse_ai_json` and `mark_failed`, and writes only through `db_set(..., update_modified=False)`.
3. Register a trigger in `hooks.py` if it should be automatic, and add the AI button group in the DocType's client script.

## Voice assistant

### Message flow

`on_whatsapp_message(doc, method)`:

1. Ignore unless `doc.type == "Incoming"` and `voice_assistant_enabled`.
2. `_signature_valid`: compare `X-Hub-Signature-256` (HMAC-SHA256 of the raw request body, key `whatsapp_app_secret`) with `hmac.compare_digest`. It fails closed: no secret, no request or no header all return false, log `Sheria voice: WhatsApp signature check failed`, and the message is dropped.
3. Sender equal to `principal_phone` goes to `_handle_principal_message` (queue `short`); an Active Employee whose `cell_number` equals the sender goes to `_handle_staff_reply`; others are ignored.

`_handle_principal_message`:

1. `get_or_create_conversation` closes idle Active conversations, reuses the most recent Active one or creates one. The lookup does not filter by phone.
2. A `GeminiAgent` is created with `gemini_api_key` and `gemini_flash_model`. Voice notes (`content_type == "audio"` with an attachment) are sent inline as `audio/ogg`; text goes as text. The stored history is replayed as the contents.
3. The user turn saved in history is `doc.message or "[voice note]"`, then the assistant reply. History is capped at 20 entries.
4. A Voice Command Log is inserted (`detected_intent` is the first tool name or `general_query`; `entities` is `{}`; `transcription` holds the first 500 characters of the reply).
5. `_send_voice_response` synthesises speech, saves a private File on the log, uploads it to the Meta media API with the first active WhatsApp Account's token and sends an audio message. Any failure is logged as `Voice Assistant Error` and falls back to a text message through `send_whatsapp_to_lawyer`.
6. Any exception: `frappe.log_error(title="Sheria: principal voice command failed")` and the text `Sorry, I ran into an error processing that request. Please try again or contact IT support.`

### Agent and tools

- `GeminiAgent` (`gemini_agent.py`) uses the `google-genai` client with the system prompt from `build_system_prompt()` and `get_tool_declarations()`. It loops at most 5 times: execute every function call in the response, append the results, call the model again. A tool exception is logged (`Sheria voice tool '<name>' failed`) and returned to the model as `{"error": ...}`.
- The system prompt contains the company name, the Active staff (name, designation), up to 100 cases that are not Closed or Archived (name, client), the persona and boundaries (no payment approvals, no deletion or cancellation, no client contact, confirm before rescheduling or money actions).
- Tools are declared in `gemini_tools.py` and run with `frappe.get_all` and direct inserts; access control is the principal phone check. Write tools:

| Tool | Effect |
|---|---|
| `send_staff_instruction` | Inserts a Staff Instruction (`Sent`, text clipped to 500) and sends a WhatsApp text. Refuses ambiguous or phone-less employees. |
| `create_time_entry` | Hours must be 0 to 24 (`Hours must be between 0 and 24`). Uses an existing Activity Type or creates `Legal Work`. Inserts a billable Timesheet for the case's assigned lawyer. |
| `create_case_activity` | Adds an `Info` comment, clipped to 2,000 characters. |
| `reschedule_hearing` | Rejects past dates and unknown hearings; `frappe.db.set_value("Case Hearing", ..., "hearing_date", ...)` then commit, so no controller or hook runs. |

Read tools: `get_todays_hearings`, `get_case_summary` (and alias `get_case_status`), `get_pending_tasks`, `get_financial_summary`, `get_client_balance`, `get_recent_documents`, `get_staff_updates`, `get_case_list`.

### Staff replies

`_handle_staff_reply` looks for a `Staff Instruction` in status `Sent`/`Delivered` whose `whatsapp_message_id` equals `reply_to_message_id`; failing that, the most recent one for the sender's `staff_phone`. It sets `Completed`, `staff_reply`, `completed_at` and `reply_attachment`. Replies containing `can't`, `cannot`, `problem`, `delayed`, `unable`, `issue` or `stuck` trigger a `STAFF ALERT` text to the principal.

### Daily brief

`scheduled_daily_brief` (hourly) runs `generate_and_send_brief` when voice is enabled, the hour equals the hour of `brief_time` and no brief for today is `Sent` or `Delivered`. `gather_brief_data` builds the eight sections (see [Daily Brief](../reference/daily-brief.md)); a `gemini_pro_model` call writes the summary; a Daily Brief is inserted with `delivery_status` `Generated`, then speech is synthesised, `daily_brief_<date>.ogg` saved and the record set to `Sent`. Any exception in the delivery step sets `Failed` and logs `Daily brief delivery failed`.

### Text-to-speech

`tts.py` calls Google Cloud Text-to-Speech with `google_tts_api_key` and OGG/Opus output. Voices: `en-KE` to `en-KE-Standard-A`, `sw-KE` to `sw-KE-Standard-A`, `en-US` to `en-US-Standard-C`.

## Document intelligence

- `ocr_engine.extract_text(path)`: PDFs through PyMuPDF text first and Tesseract at 200 dpi for pages with under 20 non-space characters; images (`png`, `jpg`, `jpeg`, `tif`, `tiff`, `bmp`, `webp`) through Tesseract; other types return an empty string. A 100 MB limit raises `File exceeds 100MB OCR size limit: ...`.
- `process_drive_file(drive_file_name)` runs on queue `long` (timeout 600) as Administrator, upserts one `Document OCR Index` per Drive File (`reference_doctype` is `Legal Case` when the file is under a case folder, else `Drive File`), sets `Processing`, then `Completed` (with the engine label `tesseract+pymupdf` for PDFs, `tesseract` otherwise) or `Failed`. A path that cannot be resolved or an unsupported type becomes `Not Applicable`. Completed rows go to global search through `update_global_search`.
- API: `search_documents(query, doctype_filter, limit)` (query builder `LIKE` on Completed rows, per-row read check on the referenced document, limit capped at 100) and `reindex_drive_file(drive_file_name)` (write on the index, read on the Drive File, runs with `now=True`).
- Compatibility: `drive_integration` uses Drive's `File` entity (`folder`, `team`), while `hooks_impl._resolve_legal_case` uses `parent_entity` and `sync_engine._iter_case_files` queries `Drive File` by `parent_folder`. On the documentation sandbox the DocType `Drive File` is not defined, so check which DocType your Drive release provides before relying on the event hook or the sync file iterator.

## Cloud sync

- OAuth (`oauth.py`): provider endpoints per `provider`; scopes `offline_access Files.ReadWrite.All` (Microsoft), `drive.file` with `access_type=offline` (Google), `token_access_type=offline` (Dropbox). The `state` is a single-use nonce cached for 600 seconds. `oauth_callback` is `allow_guest=True`. Access tokens refresh with a 120 second buffer; failures set status `Error`.
- Engine (`sync_engine.py`): `sync_case_files(legal_case_name, connection_name)` requires `sync_enabled` and status `Connected`, uploads the case's Drive folder files plus attached `File`s to `{root_folder_path}/{case}/` one at a time, then sets `last_synced` and `status_message` (`Synced N files; M failed`). `_join_path` removes `.` and `..` segments.
- Upload limits: Microsoft Graph `PUT :/content` at 4 MiB, Google Drive multipart at 5 MiB, Dropbox `mode: overwrite`.
- API (`api.py`): `connect_provider`, `trigger_sync` (queue `default`, timeout 900) and `sync_status`. `list_remote_changes` and `list_remote_files` are Google Drive only.

## Failure and debugging cheat sheet

| Where | What to read |
|---|---|
| Review stuck on `Pending` | `short` worker not running; check `bench doctor` and the worker logs. |
| Review `Failed` | The notes field holds `AI Review failed: <reason>`; Error Log title `Sheria Ollama API Error`. |
| No voice reply | Error Log titles `Sheria voice: WhatsApp signature check failed`, `Sheria: principal voice command failed`, `Voice Assistant Error`, `WhatsApp Error`. |
| Missing daily brief | Scheduler enabled, `short`/default workers, `brief_time` hour, Daily Brief list for a `Failed` row. |
| No OCR row | Does the `Drive File` DocType exist; `long` worker running; Error Log from `process_drive_file`. |
| Sync issues | `status_message` on the connection and Error Log entries for individual files. |

## Related pages

- [Hooks and configuration](hooks-and-configuration.md)
- [Extending](extending.md)
- [Architecture](architecture.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [API reference](../administration/api-reference.md)
- [AI providers and models](../administration/ai-providers-and-models.md)
- [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md)
