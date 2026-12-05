---
title: Mkaguzi Settings
order: 40
---

`Mkaguzi Settings` is a single DocType (module Mkaguzi) that holds the app's configuration: the system switch, the AI review connection and prompt, default values for the Financial, Risk and Compliance agents, notification recipients, audit trail switches, cache and rate-limit defaults, and the record limits used by the scheduled agent run. Only a user with the System Manager role (read, write, create, delete) or the Audit Administrator role (read, write) can open it. Open it from the **Quick Access** shortcut or the **Settings** card of the Internal Audit workspace, or at `/desk/mkaguzi-settings`.

![Mkaguzi Settings form, General tab](../images/mkaguzi-settings-02-form.png)

The form has five tabs: **General**, **AI Review**, **Agents**, **Notifications & Audit Trail** and **System**. A headline at the top reads **Mkaguzi System Active** (green) when **Enable Mkaguzi System** is ticked and **Mkaguzi System Disabled** (red) when it is not. An indicator shows **AI Review: Enabled (<provider>)** or **AI Review: Disabled**.

## Buttons

| Button | What it does |
|--------|--------------|
| **Test AI Connection** | Calls `mkaguzi.api.ai.test_ollama_connection`. Shows **Connection Successful** (with the list of models when the provider returns one) or **Connection Failed** with the provider's error. Always visible, so you can test before you enable AI Review. Needs read permission on Mkaguzi Settings |
| **Maintenance > Clear All Caches** | Calls `frappe.client.delete_cache` and shows the alert `All caches cleared` |

## What happens on save

- The form is validated (messages at the end of this page).
- On every save the app deletes the cache keys that start with `mkaguzi:` and the `mkaguzi_settings` key, then reloads the agent registry from the database so new defaults reach the agents.
- The DocType keeps a change history (`track_changes` is on), so earlier values are visible in the document's version log.

## Tab: General

| Section | Label | Fieldname | Type | Default | Effect |
|---------|-------|-----------|------|---------|--------|
| General | Enable Mkaguzi System | `system_enabled` | Check | 1 | Drives the form headline only. |
| General | Default Company | `company` | Link (Company) | | Company used by agent runs. When empty the global default company is used, then the first Company |
| General | Default Log Level | `default_log_level` | Select: DEBUG, INFO, WARNING, ERROR | INFO | Returned by the helper that builds the agent defaults. |

**Notes.** **Enable Mkaguzi System** drives the form headline only. The scheduled jobs, the audit trail and the agents run whatever its value. **Default Log Level** is returned in the agent defaults as reference information.

## Tab: AI Review

![Mkaguzi Settings, AI Review tab](../images/mkaguzi-settings-03-tab-ai-review.png)

The AI fields are shown only when **Enable AI Review** is ticked, except for the switch itself.

### Section: AI Provider

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Enable AI Review | `ai_enabled` | Check | 0 | Master switch. When off, the AI reviewer, the Ollama client and the AI finding assistant report themselves as disabled, and no review is queued |
| AI Provider | `ai_provider` | Select: `ollama_cloud`, `ollama` | `ollama_cloud` | `ollama_cloud` uses ollama.com and requires an API key; `ollama` uses a server you run and needs no key. Any other stored value is treated as `ollama_cloud` |
| Ollama Base URL | `ollama_base_url` | Data | `https://ollama.com` | Cloud: `https://ollama.com`. Local: `http://localhost:11434`. Must start with `http://` or `https://`. When the field is empty the environment variable `OLLAMA_BASE_URL` is used; an environment value without a scheme falls back to `https://ollama.com` |
| Ollama API Key | `ollama_api_key` | Password | | Shown and mandatory only when AI Review is enabled and the provider is `ollama_cloud`. Sent as the bearer token to Ollama Cloud. When empty the environment variable `OLLAMA_API_KEY` is used |
| Ollama Model | `ollama_model` | Link ([Ollama Model](../reference/ollama-model.md)) | `kimi-k2` after install | The primary model. When empty the client uses `kimi-k2`. Required when AI Review is enabled |
| Ollama Fallback Models | `ollama_fallback_models` | Table MultiSelect (Mkaguzi Ollama Fallback) | | Models tried in the order listed when the previous model fails. On a local provider the models found by the server's `/api/tags` listing are appended |

### Section: AI Model Settings

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Max Tokens | `max_tokens` | Int | 1024 | Reply length cap per request. When the value is empty the reviewer falls back to 2048. Must be greater than 0 |
| Temperature | `temperature` | Float | 0.3 | Sampling temperature. Must be between 0 and 2 |
| Max Findings per Agent Run | `max_findings_per_run` | Int | 20 | Maximum number of findings one AI review job examines. Must be greater than 0 |
| Minimum Severity for Review | `min_severity_for_review` | Select: All, Critical, High, Medium | All | Findings below the level are not reviewed. The level is compared with the finding's Risk Rating: Medium reviews Medium, High and Critical; High reviews High and Critical; Critical reviews Critical only |

### Section: AI Prompt Template

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Review Prompt Template | `review_prompt_template` | Code | A prompt that asks the model to act as an expert internal auditor and return only JSON | Prompt sent for each finding. Placeholders: `{finding_title}`, `{finding_type}`, `{severity}`, `{condition}`, `{criteria}`, `{cause}`, `{consequence}`, `{recommendation}`, `{financial_impact}`. The reply must be JSON with the keys `severity_assessment` (an object with `rating` and `justification`), `root_cause_analysis`, `recommendation_refinement` and `risk_narrative` |

### Section: AI Notification Settings

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Notify on Severity Mismatch | `severity_mismatch_notify` | Check | 1 | When the AI's suggested severity differs from the finding's Risk Rating, every enabled user holding a role in the list below receives an email with the subject `⚠️ AI Severity Mismatch: {finding_id}` |
| Notification Roles (comma-separated) | `mismatch_notification_roles` | Small Text | `Audit Manager,System Manager` | Role names that receive the mismatch email. Visible when AI Review and the mismatch switch are on |

### How AI review works

After an agent run creates findings, a background job (queue `long`, 600 second timeout) reviews at most **Max Findings per Agent Run** findings at or above **Minimum Severity for Review**. The model's answer is written to the finding: the suggested severity in its own field, plus the root cause, refined recommendation and risk narrative. The finding's own Risk Rating is not changed. See [Agents and Ollama](../workflows/agents-and-ollama.md) and [AI finding assistant](../workflows/ai-finding-assistant.md).

## Tab: Agents

![Mkaguzi Settings, Agents tab](../images/mkaguzi-settings-04-tab-agents.png)

These values are merged into each agent run's configuration. A per-agent value overrides the global default when it is set and non-zero. The merge happens when the agent registry loads, which the save triggers, or after a restart.

### Section: Agent Defaults

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Default Max Batch Size | `default_max_batch_size` | Int | 1000 | Maximum records per agent batch |
| Default Agent Timeout (seconds) | `default_agent_timeout` | Int | 300 | Default timeout of an agent run |
| Default Retry Count | `default_retry_count` | Int | 3 | Default number of retries |
| Default Scan Interval (hours) | `default_scan_interval_hours` | Int | 24 | Default interval between scans |
| Default Aggregation Window (minutes) | `default_aggregation_window` | Int | 15 | Default aggregation window |
| Default Max Digest Size | `default_max_digest_size` | Int | 50 | Default maximum digest size |

### Section: Financial Agent

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Max Batch Size | `financial_max_batch_size` | Int | blank | Overrides Default Max Batch Size for the Financial agent. Leave blank to use the default. The Financial agent reads this value |
| Timeout (seconds) | `financial_timeout` | Int | blank | Overrides the default timeout. Leave blank to use the default |
| Retry Count | `financial_retry_count` | Int | blank | Overrides the default retry count. Leave blank to use the default |
| Benford Deviation Threshold | `benford_deviation_threshold` | Float | 0.05 | Threshold for flagging digit distribution anomalies (0.0 to 1.0) |
| Duplicate Similarity Threshold | `duplicate_similarity_threshold` | Float | 0.9 | Similarity score above which entries are flagged (0.0 to 1.0) |
| Large Transaction Multiplier | `large_transaction_multiplier` | Float | 3.0 | Multiplier of the average amount above which a transaction is flagged as large |

### Section: Risk Agent

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Prediction Horizon (days) | `risk_prediction_horizon_days` | Int | 30 | Read by the Risk agent |
| Threshold Sensitivity | `risk_threshold_sensitivity` | Float | 0.5 | Sensitivity for risk threshold adjustment (0.0 to 1.0). Read by the Risk agent |
| Minimum Data Points | `risk_min_data_points` | Int | 100 | Read by the Risk agent |
| High Risk Threshold | `risk_high_threshold` | Float | 0.8 | Score above which risk is classified as High (0.0 to 1.0) |
| Medium Risk Threshold | `risk_medium_threshold` | Float | 0.5 | Score above which risk is classified as Medium |
| Low Risk Threshold | `risk_low_threshold` | Float | 0.2 | Score above which risk is classified as Low |

### Section: Compliance Agent

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Auto-Update Compliance Checks | `compliance_auto_update_checks` | Check | 1 | Stored in the Compliance agent's configuration |
| Severity Threshold | `compliance_severity_threshold` | Select: Low, Medium, High, Critical | Medium | Stored in the Compliance agent's configuration |
| Compliance Gap Weight | `compliance_gap_weight` | Float | 1.0 | Weight factor for gap severity scoring |
| Overdue Escalation (days) | `compliance_overdue_escalation_days` | Int | 14 | Days after which overdue items are escalated |

**Notes.** Of the agent values above, the Financial agent reads **Max Batch Size** and the Risk agent reads **Prediction Horizon**, **Threshold Sensitivity** and **Minimum Data Points**. The remaining values are placed in the merged agent configuration as reference parameters. Parameters edited on an [Agent Configuration](../reference/agent-configuration.md) record are separate from these settings.

## Tab: Notifications & Audit Trail

### Section: Notification Recipients

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Default Notification Recipients | `default_notification_recipients` | Small Text | | Comma-separated emails or users notified by default. Read by the Advanced Security Framework notifier |
| Sync Alert Recipients | `sync_alert_recipients` | Small Text | | Reference setting; no automatic action depends on it |
| Integrity Alert Recipients | `integrity_alert_recipients` | Small Text | | Reference setting; no automatic action depends on it |

### Section: Audit Trail & Sync

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Enable Audit Trail | `enable_audit_trail` | Check | 1 | Reference setting; no automatic action depends on it |
| Enable Auto Sync | `enable_auto_sync` | Check | 0 | Reference setting; no automatic action depends on it |
| Sync Interval (Hours) | `sync_interval_hours` | Int | 24 | Reference setting; no automatic action depends on it |

**Notes.** Audit trail entries are written by the document events registered in the app; **Enable Audit Trail** is a reference setting that no automatic action depends on. See [Audit trail and integrity](../workflows/audit-trail-and-integrity.md).

## Tab: System

![Mkaguzi Settings, System tab](../images/mkaguzi-settings-06-tab-system.png)

### Section: Cache Settings

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Default Cache TTL (seconds) | `cache_default_ttl` | Int | 300 | Time-to-live for cached data, read by the cache manager. Cannot be negative |
| Cache Key Prefix | `cache_prefix` | Data, read-only | `mkaguzi:` | Prefix of every Mkaguzi cache key. Clear All Caches and every save delete keys with this prefix |

### Section: Rate Limiting

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Default Rate Limit (requests) | `rate_limit_default_limit` | Int | 100 | Must be greater than 0 |
| Default Rate Window (seconds) | `rate_limit_default_window` | Int | 3600 | Must be greater than 0 |
| Token Bucket Capacity | `rate_limit_burst_capacity` | Int | 100 | Must be greater than 0 |
| Token Refill Rate (per second) | `rate_limit_refill_rate` | Int | 10 | Must be greater than 0 |

**Notes.** The four rate-limit values are validated and stored as reference settings; no automatic action depends on them.

### Section: Scheduling

| Label | Fieldname | Type | Default | Effect |
|-------|-----------|------|---------|--------|
| Financial Analysis Limit | `financial_task_limit` | Int | 1000 | Maximum records for the scheduled financial analysis |
| Fraud Detection Limit | `fraud_detection_limit` | Int | 500 | Maximum records for the scheduled fraud detection |
| Risk Assessment Limit | `risk_assessment_limit` | Int | 100 | Maximum records for the scheduled risk assessment |
| Risk Prediction Days Ahead | `risk_prediction_days` | Int | 30 | Days ahead for the scheduled risk prediction |

These four values are read by the quarterly agent run (`mkaguzi.agents.scheduler.run_quarterly_agents`). See [Scheduled jobs](../administration/scheduled-jobs.md).

## Validation messages

| Message | Cause |
|---------|-------|
| `Ollama Base URL must start with http:// or https:// (e.g. https://ollama.com)` | The base URL has no scheme. Checked on every save, even with AI Review off |
| `Ollama API Key is required when AI Review is enabled with Ollama Cloud` | AI Review on, provider `ollama_cloud`, no key |
| `Ollama Model is required when AI Review is enabled` | AI Review on and Ollama Model empty |
| `Temperature must be between 0 and 2` | Temperature outside the range (AI Review on) |
| `Max Tokens must be greater than 0` | Max Tokens is negative (AI Review on) |
| `Max Findings per Run must be greater than 0` | Max Findings per Agent Run is negative (AI Review on) |
| `Benford Deviation Threshold must be between 0 and 1`, `Duplicate Similarity Threshold must be between 0 and 1` | Value outside 0 to 1 and not 0 |
| `Risk thresholds must be in order: High > Medium > Low` | The three risk thresholds are all set and not strictly decreasing |
| `Risk Threshold Sensitivity must be between 0 and 1` | Value outside 0 to 1 and not 0 |
| `Default Cache TTL cannot be negative` | Cache TTL below 0 |
| `Default Rate Limit must be greater than 0`, `Default Rate Window must be greater than 0`, `Token Bucket Capacity must be greater than 0`, `Token Refill Rate must be greater than 0` | The value is negative |

Examples as they appear on screen:

![Message dialog: Ollama Base URL must start with http:// or https://](../images/mkaguzi-settings-07-error-ollama-url.png)

![Missing Fields dialog: Ollama API Key is required](../images/mkaguzi-settings-08-error-api-key.png)

![Message dialog: Risk thresholds must be in order High > Medium > Low](../images/mkaguzi-settings-09-error-thresholds.png)

## Configure the AI review

1. Open **Mkaguzi Settings** and the tab **AI Review**.
2. Tick **Enable AI Review**.
3. Choose **AI Provider**. For Ollama Cloud keep `ollama_cloud` and paste the key into **Ollama API Key**. For a local server choose `ollama` and set **Ollama Base URL** to the server address, for example `http://localhost:11434`.
4. Choose **Ollama Model** and, optionally, **Ollama Fallback Models**.
5. Save, then click **Test AI Connection**. The message **Connection Successful** confirms that the server answers.

## Related pages

- [Agents and Ollama](../workflows/agents-and-ollama.md)
- [AI finding assistant](../workflows/ai-finding-assistant.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [Mkaguzi Settings reference](../reference/mkaguzi-settings.md)
