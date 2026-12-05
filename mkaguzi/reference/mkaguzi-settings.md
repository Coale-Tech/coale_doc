---
title: Mkaguzi Settings
order: 480
---

Mkaguzi Settings is the single configuration record for the whole app. It holds the system switch, the AI review (Ollama) connection and prompt, default values for the Financial, Risk and Compliance agents, thresholds, scheduling limits, audit trail switches and cache and rate-limit defaults. Only a System Manager (full access) or an Audit Administrator (read and write) can open it. Open it from the Internal Audit workspace, under Settings.

**Module:** Mkaguzi. **Kind:** single, tracks changes.

## Naming

Single DocType: one settings record, no list view and no naming.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General - General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Mkaguzi System** | `system_enabled` | Check |  | `1` |  | Default is on; it drives the form headline only. |
| **Default Company** | `company` | Link |  |  | -> `Company` |  |
| **Default Log Level** | `default_log_level` | Select |  | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR` |  |

### AI Review - AI Provider

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable AI Review** | `ai_enabled` | Check |  | `0` |  | Default is off; when off the AI reviewer, the Ollama client and the finding assistant all report as disabled. |
| **AI Provider** | `ai_provider` | Select |  | `ollama_cloud` | `ollama_cloud`, `ollama` | ollama_cloud uses ollama.com (API key required); ollama uses a local server Options are ollama_cloud (default) and ollama. Shown when `ai_enabled`. |
| **Ollama Base URL** | `ollama_base_url` | Data |  | `https://ollama.com` |  | Cloud: https://ollama.com  \|  Local: http://localhost:11434 Default https://ollama.com; must start with http:// or https://. Shown when `ai_enabled`. |
| **Ollama API Key** | `ollama_api_key` | Password |  |  |  | Required for Ollama Cloud. Get it from https://ollama.com Password field; only used as the bearer token for Ollama Cloud. Shown when `doc.ai_enabled && doc.ai_provider=='ollama_cloud'`. Required when `doc.ai_enabled && doc.ai_provider=='ollama_cloud'`. |
| **Ollama Model** | `ollama_model` | Link |  |  | -> [Ollama Model](ollama-model.md) | Primary model. Pick from the list or add a new Ollama Model record. Link to Ollama Model; the install seeds ten models and sets the first, kimi-k2, here when the field is empty. Shown when `ai_enabled`. |
| **Ollama Fallback Models** | `ollama_fallback_models` | Table MultiSelect |  |  | -> `Mkaguzi Ollama Fallback` (child table) | Models tried in order if the primary is unavailable. Child table of Mkaguzi Ollama Fallback rows, tried in order after the default model. Shown when `ai_enabled`. |

### AI Review - AI Model Settings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Max Tokens** | `max_tokens` | Int |  | `1024` |  | Default 1024 on the form; the AI reviewer falls back to 2048 when the value is empty. Shown when `ai_enabled`. |
| **Temperature** | `temperature` | Float |  | `0.3` |  | Default 0.3; validated between 0 and 2 when AI review is enabled. Shown when `ai_enabled`. |
| **Max Findings per Agent Run** | `max_findings_per_run` | Int |  | `20` |  | Default 20; caps how many findings one AI review job examines. Shown when `ai_enabled`. |
| **Minimum Severity for Review** | `min_severity_for_review` | Select |  | `All` | `All`, `Critical`, `High`, `Medium` | Options All, Critical, High, Medium; default All. Shown when `ai_enabled`. |

### AI Review - AI Prompt Template

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Review Prompt Template** | `review_prompt_template` | Code |  | `You are an expert internal auditor. Analyze this audit finding and return ONLY valid JSON with these keys: `severity_assessment` (object: `rating` one of Critical/High/Medium/Low, `justification` string), `root_cause_analysis` (string — deeper analysis beyond what's stated), `recommendation_refinement` (string — improved recommendations), `risk_narrative` (string — 2-3 sentence executive summary). Finding: Title: {finding_title}, Type: {finding_type}, Severity: {severity}, Condition: {condition}, Criteria: {criteria}, Cause: {cause}, Consequence: {consequence}, Recommendation: {recommendation}, Financial Impact: {financial_impact}.` | Jinja | Pre-filled with a default prompt that asks the model to return the four JSON keys listed above. Shown when `ai_enabled`. |

### AI Review - AI Notification Settings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Notify on Severity Mismatch** | `severity_mismatch_notify` | Check |  | `1` |  | Shown when `ai_enabled`. |
| **Notification Roles (comma-separated)** | `mismatch_notification_roles` | Small Text |  | `Audit Manager,System Manager` |  | Comma-separated role names; default `Audit Manager,System Manager`. Shown when `doc.ai_enabled && doc.severity_mismatch_notify`. |

### Agents - Agent Defaults

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Default Max Batch Size** | `default_max_batch_size` | Int |  | `1000` |  | Maximum records per agent batch |
| **Default Agent Timeout (seconds)** | `default_agent_timeout` | Int |  | `300` |  |  |
| **Default Retry Count** | `default_retry_count` | Int |  | `3` |  |  |
| **Default Scan Interval (hours)** | `default_scan_interval_hours` | Int |  | `24` |  |  |
| **Default Aggregation Window (minutes)** | `default_aggregation_window` | Int |  | `15` |  |  |
| **Default Max Digest Size** | `default_max_digest_size` | Int |  | `50` |  |  |

### Agents - Financial Agent

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Max Batch Size** | `financial_max_batch_size` | Int |  |  |  | Leave blank to use default |
| **Timeout (seconds)** | `financial_timeout` | Int |  |  |  | Leave blank to use default |
| **Retry Count** | `financial_retry_count` | Int |  |  |  | Leave blank to use default |
| **Benford Deviation Threshold** | `benford_deviation_threshold` | Float |  | `0.05` |  | Threshold for flagging digit distribution anomalies (0.0 - 1.0) |
| **Duplicate Similarity Threshold** | `duplicate_similarity_threshold` | Float |  | `0.9` |  | Similarity score above which entries are flagged (0.0 - 1.0) |
| **Large Transaction Multiplier** | `large_transaction_multiplier` | Float |  | `3.0` |  | Multiplier of avg amount to flag as large transaction |

### Agents - Risk Agent

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Prediction Horizon (days)** | `risk_prediction_horizon_days` | Int |  | `30` |  |  |
| **Threshold Sensitivity** | `risk_threshold_sensitivity` | Float |  | `0.5` |  | Sensitivity for risk threshold adjustment (0.0 - 1.0) |
| **Minimum Data Points** | `risk_min_data_points` | Int |  | `100` |  |  |
| **High Risk Threshold** | `risk_high_threshold` | Float |  | `0.8` |  | Score above which risk is classified as High (0.0 - 1.0) |
| **Medium Risk Threshold** | `risk_medium_threshold` | Float |  | `0.5` |  | Score above which risk is classified as Medium (0.0 - 1.0) |
| **Low Risk Threshold** | `risk_low_threshold` | Float |  | `0.2` |  | Score above which risk is classified as Low (0.0 - 1.0) |

### Agents - Compliance Agent

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Auto-Update Compliance Checks** | `compliance_auto_update_checks` | Check |  | `1` |  |  |
| **Severity Threshold** | `compliance_severity_threshold` | Select |  | `Medium` | `Low`, `Medium`, `High`, `Critical` |  |
| **Compliance Gap Weight** | `compliance_gap_weight` | Float |  | `1.0` |  | Weight factor for gap severity scoring |
| **Overdue Escalation (days)** | `compliance_overdue_escalation_days` | Int |  | `14` |  | Days after which overdue items are escalated |

### Notifications & Audit Trail - Notification Recipients

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Default Notification Recipients** | `default_notification_recipients` | Small Text |  |  |  | Comma-separated emails/users notified by default. |
| **Sync Alert Recipients** | `sync_alert_recipients` | Small Text |  |  |  |  |
| **Integrity Alert Recipients** | `integrity_alert_recipients` | Small Text |  |  |  |  |

### Notifications & Audit Trail - Audit Trail & Sync

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Audit Trail** | `enable_audit_trail` | Check |  | `1` |  |  |
| **Enable Auto Sync** | `enable_auto_sync` | Check |  |  |  |  |
| **Sync Interval (Hours)** | `sync_interval_hours` | Int |  | `24` |  |  |

### System - Cache Settings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Default Cache TTL (seconds)** | `cache_default_ttl` | Int |  | `300` |  | Time-to-live for cached data Seconds; default 300; cannot be negative. |
| **Cache Key Prefix** | `cache_prefix` | Data |  | `mkaguzi:` |  | Read-only; value `mkaguzi:`. Read-only. |

### System - Rate Limiting

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Default Rate Limit (requests)** | `rate_limit_default_limit` | Int |  | `100` |  |  |
| **Default Rate Window (seconds)** | `rate_limit_default_window` | Int |  | `3600` |  |  |
| **Token Bucket Capacity** | `rate_limit_burst_capacity` | Int |  | `100` |  |  |
| **Token Refill Rate (per second)** | `rate_limit_refill_rate` | Int |  | `10` |  |  |

### System - Scheduling

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Financial Analysis Limit** | `financial_task_limit` | Int |  | `1000` |  | Max records for scheduled financial analysis |
| **Fraud Detection Limit** | `fraud_detection_limit` | Int |  | `500` |  | Max records for scheduled fraud detection |
| **Risk Assessment Limit** | `risk_assessment_limit` | Int |  | `100` |  | Max records for scheduled risk assessment |
| **Risk Prediction Days Ahead** | `risk_prediction_days` | Int |  | `30` |  |  |

## Child tables

### Mkaguzi Ollama Fallback

Child table in field `ollama_fallback_models` (**Ollama Fallback Models**).

Child table of Mkaguzi Settings (field Ollama Fallback Models). Each row names one Ollama Model to try when the default model fails.

#### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Model** | `model` | Link | v |  | -> [Ollama Model](ollama-model.md) | List view. |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |
| Audit Administrator | v | v |  |  | v | v | v |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Ollama Model](ollama-model.md): via `ollama_model`, `Mkaguzi Ollama Fallback.model`

## Behaviour

- Validation: `Ollama Base URL must start with http:// or https:// (e.g. https://ollama.com)` is raised when Ollama Base URL is set to a value without a scheme.
- When AI Review Enabled is on, saving requires `Ollama API Key is required when AI Review is enabled with Ollama Cloud` (cloud provider only), `Ollama Model is required when AI Review is enabled`, `Temperature must be between 0 and 2`, `Max Tokens must be greater than 0` and `Max Findings per Run must be greater than 0`.
- Threshold ranges: Benford Deviation Threshold and Duplicate Similarity Threshold must be between 0 and 1 when they are non-zero (`{label} must be between 0 and 1`). When all three of the risk thresholds are set the order must be High > Medium > Low (`Risk thresholds must be in order: High > Medium > Low`). `Risk Threshold Sensitivity must be between 0 and 1`.
- System limits: `Default Cache TTL cannot be negative`, `Default Rate Limit must be greater than 0`, `Default Rate Window must be greater than 0`, `Token Bucket Capacity must be greater than 0` and `Token Refill Rate must be greater than 0`.
- On every save the app deletes the cache keys that start with `mkaguzi:` and the `mkaguzi_settings` key, then reloads the agent registry from the database (`AgentRegistry.load_from_db()`). A second `on_update` hook in `hooks.py` also calls `mkaguzi.agents.agent_registry.reload_agent_registry`.
- The form shows a headline alert, 'Mkaguzi System Active' or 'Mkaguzi System Disabled', based on System Enabled, and an AI Review indicator.
- Button Test AI Connection calls `mkaguzi.api.ai.test_ollama_connection`, which needs read permission on Mkaguzi Settings and returns `{success, ...}` from the configured provider's `test_connection()`.
- Button Clear All Caches (Maintenance group) calls `frappe.client.delete_cache`.
- Provider selection: AI Provider accepts `ollama_cloud` or `ollama`. Any other stored value is treated as `ollama_cloud` by the provider factory. The base URL and API key can also come from the environment variables `OLLAMA_BASE_URL` and `OLLAMA_API_KEY`, which are used when the field is empty (a base URL without a scheme falls back to the default `https://ollama.com`). The API key is sent only as the bearer token for Ollama Cloud.
- Model selection: Ollama Model is the default model. When it is empty the client uses `kimi-k2`. Ollama Fallback Models are tried in the order listed; on a cloud provider they are used as written, on a local provider the models found by the `/api/tags` listing are appended.
- AI review of findings: after an agent run produces findings the executor queues `mkaguzi.agents.ai_reviewer.review_agent_findings` (long queue, 600 second timeout, after commit). It reviews at most Max Findings per Run findings whose severity is at or above Minimum Severity for AI Review, builds the prompt from Review Prompt Template (placeholders `{finding_title}`, `{finding_type}`, `{severity}`, `{condition}`, `{criteria}`, `{cause}`, `{consequence}`, `{recommendation}`, `{financial_impact}`) and expects JSON with `severity_assessment`, `root_cause_analysis`, `recommendation_refinement` and `risk_narrative`.
- Severity mismatch email: when Severity Mismatch Notification is on and the AI severity differs from the finding's severity, the reviewer emails every enabled user holding a role in Mismatch Notification Roles with the subject `⚠️ AI Severity Mismatch: {finding_id}`.
- Agent defaults (batch size, timeout, retries, scan interval, aggregation window, digest size, log level) and the Financial, Risk and Compliance parameters are read by `mkaguzi.utils.settings.get_agent_config_for_type` and merged into each agent run's configuration. This merge happens when the agent registry module is imported, so a change takes effect after the registry reload that the save triggers or after a restart. Of these values the Financial agent reads `max_batch_size`; the Risk agent reads `prediction_horizon_days`, `threshold_sensitivity` and `min_data_points`.
- Scheduling limits (Financial Task Limit, Fraud Detection Limit, Risk Assessment Limit, Risk Prediction Days) are read by the quarterly agent scheduler `mkaguzi.agents.scheduler.run_quarterly_agents`.
- Company is the default company for agent runs; when empty the global default company is used.
- Cache Default TTL is read by the cache manager. Default Notification Recipients is read by the Advanced Security Framework notifier.
- The following fields are reference settings that no automatic action depends on: System Enabled (apart from the form alert), Enable Audit Trail, Enable Auto Sync, Sync Interval Hours, Sync Alert Recipients, Integrity Alert Recipients, the four rate-limit fields, Default Log Level and Cache Prefix (both returned by helper functions), and the Benford, duplicate, large-transaction, risk-threshold and compliance fields, which act as values inside the merged agent configuration. Audit trail creation is controlled by the `doc_events` in `hooks.py`.

## Related pages

- [Reference index](README.md)
