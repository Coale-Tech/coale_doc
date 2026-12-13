---
title: Nakhoda Intelligence Settings
order: 15
---

**Nakhoda Intelligence Settings** is the Single DocType that configures the intelligence dashboards inherited from the previous Coale Insights fork: the AI analytics provider they call, the break-even, ROCE and cost-structure thresholds the finance dashboards grade against, the recipients of the scheduled executive report, and the query engine (MariaDB or DuckDB) the dashboards read from. It is the successor of the fork's `Insights Settings`; the one-time patch `patches/v1_1/copy_insights_settings.py` copies the old values across.

It is separate from [Nakhoda Settings](nakhoda-settings.md), which governs the question-answering agent (row cap, AI switch, quota, provider for questions). The two records have overlapping provider fields because they serve different features: this page's AI fields drive the dashboard AI agents (`intelligence/ai/*`, `intelligence/agents/*`); Nakhoda Settings drives the Ask and converse paths. For the guided setup see [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md).

## Fields

No field is required. The Desk form is laid out in sections in the order below. The **Settings** page in the app writes the business-threshold, cost-keyword and recipient fields with extra validation (see Controller behaviour).

### AI analytics

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Enable AI Analytics | `enable_ai_analytics` | Check | No | Default `0`. Master switch for the dashboard AI features. Each provider client reports itself disabled while this is off. |
| AI Provider | `ai_provider` | Select | No | Options: `openrouter`, `openai`, `nvidia`, `ollama`, `ollama_cloud`, `moonshot`. Default `openrouter`. Shown when `enable_ai_analytics` is on. |

### OpenRouter

Shown when `ai_provider` is `openrouter`.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| OpenRouter API Key | `openrouter_api_key` | Password | No | From openrouter.ai/keys. |
| Primary AI Model | `ai_model` | Select | No | Default `nvidia/nemotron-3-super-120b-a12b:free`. Options are listed below. |
| Fallback AI Model | `ai_model_fallback` | Select | No | Default `nvidia/nemotron-3-ultra-550b-a55b:free`. Same options. Used when the primary fails. |

Options for both: ten free-tier models, plus `openai/gpt-5.6-terra`, `openai/gpt-5.6-luna`, `openai/gpt-5.6-sol`, `anthropic/claude-sonnet-5`, `anthropic/claude-haiku-4.5`, `google/gemini-3.5-flash`, `moonshotai/kimi-k3`, `deepseek/deepseek-v4-pro`. The free-tier ids are in the DocType's option list.

### OpenAI

Shown when `ai_provider` is `openai`.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Authentication | `openai_auth_mode` | Select | No | Options: `API Key`, `ChatGPT Subscription`. |
| OpenAI API Key | `openai_api_key` | Password | No | Used in `API Key` mode. |
| Base URL | `openai_base_url` | Data | No | Default `https://api.openai.com/v1`. |
| Model | `openai_model` | Select | No | Default `gpt-5.6-terra`. Options: `gpt-5.6-terra`, `gpt-5.6-sol`, `gpt-5.6-luna`, `gpt-5.5`, `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.4-nano`, `gpt-4.1`, `gpt-4.1-mini`, `gpt-4o`, `gpt-4o-mini`. |
| Connected ChatGPT Account | `openai_oauth_account_label` | Data | No | Read-only. Set by Connect / Disconnect. |
| (no label) | `openai_oauth_account_id` | Data | No | Read-only. Written by the ChatGPT sign-in. |
| (no label) | `openai_oauth_access_token`, `openai_oauth_refresh_token` | Password | No | Hidden, not copied with the document. Written by the sign-in flow. |
| (no label) | `openai_oauth_expires_at` | Int | No | Hidden. Token expiry. |

### NVIDIA NIM

Shown when `ai_provider` is `nvidia`.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| NVIDIA API Key | `nvidia_api_key` | Password | No | From build.nvidia.com. |
| Model | `nvidia_model` | Select | No | Default `nvidia/nemotron-3-super-120b-a12b`. Options: `nvidia/nemotron-3-super-120b-a12b`, `nvidia/nemotron-3-ultra-550b-a55b`, `nvidia/nemotron-3-nano-30b-a3b`, `nvidia/llama-3.3-nemotron-super-49b-v1.5`, `meta/llama-3.3-70b-instruct`, `deepseek-ai/deepseek-v4-pro`, `minimaxai/minimax-m3`, `moonshotai/kimi-k2.6`, `openai/gpt-oss-120b`, `mistralai/mistral-nemotron`. |

### Ollama

Shown for `ollama` and `ollama_cloud`.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Ollama Base URL | `ollama_base_url` | Data | No | Default `http://localhost:11434`. |
| Ollama API Key | `ollama_api_key` | Password | No | Shown only for `ollama_cloud`. |
| Model | `ollama_model` | Data | No | Default `qwen3.6`. (Nakhoda Settings defaults to `llama3.1` for the same provider.) |

### Moonshot (Kimi)

Shown when `ai_provider` is `moonshot`.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Authentication | `moonshot_auth_mode` | Select | No | Options: `API Key`, `Kimi Subscription`. |
| Moonshot API Key | `moonshot_api_key` | Password | No | Used in `API Key` mode. |
| Model | `moonshot_model` | Select | No | Default `kimi-k3`. Options: `kimi-k3`, `kimi-k2.7-code`, `kimi-k2.7-code-highspeed`, `kimi-k2.6`. |
| Connected Kimi Account | `kimi_oauth_account_label` | Data | No | Read-only. |
| (no label) | `kimi_oauth_*` tokens, `kimi_device_id` | Password / Data | No | Hidden. Written by the Kimi sign-in flow. |

### AI refresh schedule and quota

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Refresh Schedule | `refresh_schedule` | Select | No | Options: `Disabled`, `Daily`, `Weekly`, `Monthly`. Default `Daily`. See the note below the table. |
| Last AI Refresh | `last_ai_refresh` | Datetime | No | Read-only. See the note below the table. |
| Daily AI Quota | `daily_ai_quota` | Int | No | Default `100`. Dashboard AI calls allowed per day. A value of `0` is treated as `100`, not as unlimited. |
| AI Quota Used | `ai_quota_used` | Int | No | Default `0`. Read-only. Reset to `0` by the daily scheduler event `nakhoda.intelligence.analytics.ml_engine.reset_ai_quota`. |

> **Unverified:** `refresh_schedule` and `last_ai_refresh` are only read by the AI settings status endpoint (`api/ai_settings.py`). I found no scheduler entry in `hooks.py` or code under `intelligence/` that honours `refresh_schedule` or writes `last_ai_refresh`, so choosing Weekly or Monthly does not change when the quota resets (it resets daily regardless).

### Territory mapping

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Territory Geo Mapping | `territory_geo_mapping` | Table (Insights Territory Geo Map) | No | Maps ERPNext territories to map locations for the geographic dashboards. Row layout: [Insights Territory Geo Map](insights-territory-geo-map.md). |

### Break-even and ROCE

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Fixed Cost Centers | `fixed_cost_centers` | Small Text | No | Cost centers treated as fixed in the break-even analysis. **One per line**: the DocType description says "comma-separated" but the break-even code and the Settings page split on newlines. |
| Variable Cost Centers | `variable_cost_centers` | Small Text | No | As above, treated as variable. A cost center cannot be in both lists. |
| Corporate Tax Rate (%) | `corporate_tax_rate` | Percent | No | Default `25`. Used in ROCE calculations. |
| ROCE Target (%) | `roce_target` | Percent | No | Default `15`. The target the ROCE dashboard compares against. |

### Cost structure benchmarks

Each ratio has an **ideal** and a **risky** threshold; a value between them is neither. Float fields have precision 2; Percent fields are shown in percent.

| Ratio | Ideal field (default) | Risky field (default) | Direction |
|---|---|---|---|
| Gross profit / salary | `gp_salary_ideal` (3) | `gp_salary_risky` (1.5) | Ideal at least, risky below |
| Net profit / salary | `np_salary_ideal` (1) | `np_salary_risky` (0.3) | Ideal at least, risky below |
| Fixed cost / net profit | `fixed_cost_np_ideal` (0.5) | `fixed_cost_np_risky` (1.5) | Ideal at most, risky above |
| Fixed cost / gross profit | `fixed_cost_gp_ideal` (0.4) | `fixed_cost_gp_risky` (0.8) | Ideal at most, risky above |
| Marketing % (Percent) | `marketing_pct_ideal` (8) | `marketing_pct_risky` (15) | Ideal at most, risky above |
| Training & development % (Percent) | `training_pct_ideal` (3) | `training_pct_risky` (6) | Ideal at most, risky above |
| Incentives, increment, appraisal % (Percent) | `incentive_pct_ideal` (5) | `incentive_pct_risky` (10) | Ideal at most, risky above |
| Rent % (Percent) | `rent_pct_ideal` (8) | `rent_pct_risky` (15) | Ideal at most, risky above |
| Electricity % (Percent) | `electricity_pct_ideal` (3) | `electricity_pct_risky` (6) | Ideal at most, risky above |

### Cost category keywords

Small Text, one keyword per line, matched case-insensitively against expense account names to classify spend into a category. They exist so a chart of accounts that names its accounts differently can still be graded.

| Fieldname | Default |
|---|---|
| `salary_cost_keywords` | `Salary`, `Payroll`, `Wages` |
| `marketing_cost_keywords` | `Marketing`, `Advert`, `Promotion`, `Branding` |
| `training_cost_keywords` | `Training`, `Development`, `Learning` |
| `incentive_cost_keywords` | `Incentive`, `Bonus`, `Commission`, `Appraisal`, `Increment` |
| `rent_cost_keywords` | `Rent`, `Lease` |
| `electricity_cost_keywords` | `Electricity`, `Power`, `Utilities`, `Utility` |

### Executive reports

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Executive Report Recipients | `executive_report_recipients` | Small Text | No | Email addresses for the scheduled executive report. Nothing is sent when empty. The Settings page accepts commas or newlines. See [Executive Report](executive-report.md). |

### Query engine

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Query Engine | `query_engine` | Select | No | Options: `MariaDB`, `DuckDB`. Default `MariaDB`. DuckDB reads a nightly copy of the data for faster dashboards. |
| Maximum Copy Age (Hours) | `warehouse_max_age_hours` | Int | No | Default `26`. A copy older than this is not used. |
| Last Synced | `warehouse_synced_at` | Datetime | No | Read-only. |
| (no label) | `warehouse_file` | Data | No | Hidden, read-only. Name of the current copy. |
| (no label) | `warehouse_fingerprint` | Data | No | Hidden, read-only. Fingerprint of the dashboard code the copy was built from. |

## Naming and type

- DocType: `Nakhoda Intelligence Settings` (module Nakhoda), **Single**. Track changes is on.
- Not submittable; one child table (`territory_geo_mapping`).
- Linked DocTypes: `Insights Territory Geo Map` (child table); cost center names are matched against `Cost Center` by the Settings page.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | n/a (Single) |  | n/a (Single) |
| Nakhoda Admin | Yes | Yes | n/a (Single) |  | n/a (Single) |

Both roles also have email, print and share (no export or report). `Nakhoda User` has no permission. The warehouse endpoints in `api/warehouse.py` require read or write permission on this Single. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller has no `validate` or event hooks. Behaviour lives elsewhere:

- **Quota** (`intelligence/ai/base_provider.py`): a call is allowed while `ai_quota_used` is below `daily_ai_quota` (a value of `0` counts as `100`); each call increments `ai_quota_used`. The daily scheduler event resets it. When blocked, the dashboard agents raise `AI Analytics is not enabled. Please configure your API key in Nakhoda Intelligence Settings.` or `Daily AI quota exceeded. Please try again tomorrow or increase your quota in Nakhoda Intelligence Settings.`
- **Warehouse** (`intelligence/warehouse.py`). With `query_engine` set to `DuckDB`, a scheduled job (cron `0 0 * * *`, `nakhoda.intelligence.warehouse.refresh`) enqueues a full rebuild on the long queue (timeout 1200 seconds plus a 300-second margin). The dashboards read the copy only while it is younger than `warehouse_max_age_hours` and was built from the code that is deployed now; otherwise they read MariaDB. After a deploy the copy is therefore ignored until the next sync. Selecting DuckDB with no usable copy enqueues a sync.
- **Other schedules** (`hooks.py`): cron `0 6,13 * * *` runs `nakhoda.intelligence.utils.refresh_dashboard_caches`; the `daily_long` event runs `nakhoda.semantic.profile.refresh`.
- **Settings page validation** (`api/business_settings.py:save_settings`), which applies only to saves from the app's Settings page, not to the Desk form:

| Message | When |
|---|---|
| `{0} needs a number.` | A numeric field is blank or not a number. |
| `{0} must be {1}.` | Out of range: `between 0 and 100` for percents, `0 or more` for the other numbers. |
| `{0} must not be below {1}.` | A higher-is-better ideal is below its risky value. |
| `{0} must not be above {1}.` | A lower-is-better ideal is above its risky value. |
| `Not an email address: {0}` | A recipient is not a valid address. |
| `A cost center cannot be both fixed and variable: {0}` | Same cost center in both lists. |
| `No such cost center (one per line): {0}` | A line does not match a `Cost Center`. |
| `These fields cannot be saved here: {0}` | The payload names a field the page does not manage. |
| `Settings must be an object of field values.` | Malformed request. |
| `Settings were not saved.` | Raised after any of the above, with the problems listed. |

- **Warehouse endpoints** (`api/warehouse.py`): `Query engine must be MariaDB or DuckDB.`, `Maximum copy age must be at least 1 hour.`, `Select DuckDB as the query engine before rebuilding.`

## Related pages

[Nakhoda Intelligence Settings (setup)](../getting-started/intelligence-settings.md), [Nakhoda Settings](nakhoda-settings.md), [Nakhoda Intelligence Template](nakhoda-intelligence-template.md), [Executive Report](executive-report.md), [Insights Territory Geo Map](insights-territory-geo-map.md), [Reference](README.md).
