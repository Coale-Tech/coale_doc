---
title: Nakhoda Intelligence Settings
order: 50
---

Nakhoda Intelligence Settings is a single record that configures the intelligence dashboards, executive reports and machine-learning views that Nakhoda took over from the previous Coale Insights fork. It holds the AI provider those features call, the finance parameters (tax rate, ROCE target, fixed and variable cost centers), the cost-structure benchmarks and keywords, the executive report recipients and the query engine. It is separate from [Nakhoda Settings](settings.md), which holds Ask's limits and quota.

Open it in the Desk at `/app/nakhoda-intelligence-settings`. **System Manager** and **Nakhoda Admin** can read and write it, and can share, email and print it. Nobody can create or delete it, because it is a single record.

The settings dialog in the web app edits a subset of this record: the executive report **Recipients**, the finance parameters and cost benchmarks (the **Finance and reports** tab), and the query engine fields (the **General** tab). Everything else is edited in the Desk.

> **Note:** The values of an installed site are copied from the fork's `Insights Settings` on install, but only into fields that are empty or still at their default. See [Installation](installation.md#moving-from-the-coale-insights-fork).

## AI Analytics

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Enable AI Analytics** | `enable_ai_analytics` | Check | Off | The switch for the intelligence AI features. The provider clients report themselves disabled unless this is on, whatever keys are stored. |
| **AI Provider** | `ai_provider` | Select | `openrouter` | Which provider the intelligence AI features call. Options: `openrouter`, `openai`, `nvidia`, `ollama`, `ollama_cloud`, `moonshot`. Shown when **Enable AI Analytics** is on. |

The provider sections below show only for the selected provider. API keys are Password fields.

### OpenRouter

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **OpenRouter API Key** | `openrouter_api_key` | Password | none | Key from openrouter.ai/keys. |
| **Primary AI Model** | `ai_model` | Select | `nvidia/nemotron-3-super-120b-a12b:free` | The model tried first. The list includes several free models and paid models such as `openai/gpt-5.6-terra`, `anthropic/claude-sonnet-5`, `anthropic/claude-haiku-4.5`, `google/gemini-3.5-flash`, `moonshotai/kimi-k3` and `deepseek/deepseek-v4-pro`. |
| **Fallback AI Model** | `ai_model_fallback` | Select | `nvidia/nemotron-3-ultra-550b-a55b:free` | The model used if the primary fails. Same list. |

### OpenAI

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **OpenAI API Key** | `openai_api_key` | Password | none | Key from platform.openai.com. |
| **OpenAI Base URL** | `openai_base_url` | Data | `https://api.openai.com/v1` | An OpenAI-compatible endpoint. Point it at a gateway to drive a ChatGPT subscription through that gateway. |
| **OpenAI Authentication** | `openai_auth_mode` | Select | **API Key** | **API Key** bills a metered key. **ChatGPT Subscription** signs in with a Plus or Pro account through a device login. |
| **OpenAI Model** | `openai_model` | Select | `gpt-5.6-terra` | Options: `gpt-5.6-terra`, `gpt-5.6-sol`, `gpt-5.6-luna`, `gpt-5.5`, `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.4-nano`, `gpt-4.1`, `gpt-4.1-mini`, `gpt-4o`, `gpt-4o-mini`. |
| **ChatGPT Account** | `openai_oauth_account_label` | Data | none | Read-only. The connected account. |
| **ChatGPT Account ID** | `openai_oauth_account_id` | Data | none | Read-only. |

Three more fields hold the device-login result and are hidden: `openai_oauth_access_token`, `openai_oauth_refresh_token` and `openai_oauth_expires_at`. They are written by the device login, and the tokens go to Frappe's encrypted password store. The sign-in belongs to the site: every user's AI call bills the same account.

### NVIDIA

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **NVIDIA API Key** | `nvidia_api_key` | Password | none | Key from build.nvidia.com. |
| **NVIDIA Model** | `nvidia_model` | Select | `nvidia/nemotron-3-super-120b-a12b` | A NIM model. The list includes `nvidia/nemotron-3-ultra-550b-a55b`, `nvidia/nemotron-3-nano-30b-a3b`, `meta/llama-3.3-70b-instruct`, `deepseek-ai/deepseek-v4-pro`, `moonshotai/kimi-k2.6`, `openai/gpt-oss-120b` and `mistralai/mistral-nemotron`. |

### Ollama

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Ollama Base URL** | `ollama_base_url` | Data | `http://localhost:11434` | Where Ollama runs. For Ollama Cloud use `https://ollama.com`. |
| **Ollama Cloud API Key** | `ollama_api_key` | Password | none | Required for Ollama Cloud only. |
| **Ollama Model** | `ollama_model` | Data | `qwen3.6` | The default model. Any model name your Ollama serves, for example `llama3.1`. |

### Moonshot

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Moonshot API Key** | `moonshot_api_key` | Password | none | Key from the Moonshot Open Platform. |
| **Kimi Authentication** | `moonshot_auth_mode` | Select | **API Key** | **API Key** bills a metered Moonshot key. **Kimi Subscription** signs in to a Kimi Code plan through a device login. |
| **Moonshot Model** | `moonshot_model` | Select | `kimi-k3` | Options: `kimi-k3`, `kimi-k2.7-code`, `kimi-k2.7-code-highspeed`, `kimi-k2.6`. |
| **Kimi Account** | `kimi_oauth_account_label` | Data | none | Read-only. The connected account. |

Four more fields are hidden: `kimi_oauth_access_token`, `kimi_oauth_refresh_token`, `kimi_oauth_expires_at` and `kimi_device_id`.

## AI Refresh Schedule and quota

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Auto Refresh Schedule** | `refresh_schedule` | Select | **Daily** | **Disabled**, **Daily**, **Weekly** or **Monthly**. |
| **Last AI Refresh** | `last_ai_refresh` | Datetime | none | Read-only. |
| **Daily AI Request Quota** | `daily_ai_quota` | Int | 100 | Intelligence AI requests allowed per day. |
| **Quota Used Today** | `ai_quota_used` | Int | 0 | Read-only. A daily job resets it to 0. |

> **Unverified:** `refresh_schedule` and `last_ai_refresh` are read only by the AI status endpoint (`nakhoda/api/ai_settings.py`), which reports them. No scheduled job in `hooks.py` uses them to refresh anything, so this page cannot say what **Auto Refresh Schedule** changes.

The quota check treats a stored value of `0` as 100, not as "no cap". This differs from **Request Quota** on [Nakhoda Settings](settings.md), where `0` means no cap. The two records keep separate counters: Ask counts against Nakhoda Settings, and the intelligence AI features count against this record.

## Territory Mapping

| Field | Fieldname | Type | What it does |
|---|---|---|---|
| **Territory Geo Mapping** | `territory_geo_mapping` | Table (`Insights Territory Geo Map`) | Overrides the automatic match between ERPNext Territory names and map shapes on the geographic views. |

## Break-Even Settings

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Fixed Cost Centers** | `fixed_cost_centers` | Small Text | none | Cost center names to treat as fixed costs, one per line. |
| **Variable Cost Centers** | `variable_cost_centers` | Small Text | none | Cost center names to treat as variable costs, one per line. |
| **Corporate Tax Rate** | `corporate_tax_rate` | Percent | 25 | Used in the ROCE calculation. |

A cost center cannot be both fixed and variable, and the break-even view needs at least one of the two lists to be filled. Each name must match an existing **Cost Center** exactly when you save from the settings dialog.

> **Note:** The Desk description of these two fields says "comma-separated". The break-even engine and the dialog both split on new lines only, so a comma-separated list is read as one long name. Enter one cost center per line.

## ROCE Settings

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **ROCE Target** | `roce_target` | Percent | 15 | The benchmark the return-on-capital figure is compared with when it is rated red, amber or green. |

## Cost Structure Benchmarks

These pairs grade the cost-structure ratios as good, moderate or risky. The figures are applied to the year-to-date values of the current fiscal year. For the profit-over-salary ratios, a higher value is better: the ratio is good at or above **Ideal** and risky below **Risky**. For the cost ratios, a lower value is better: good at or below **Ideal** and risky above **Risky**.

| Ratio | Ideal field | Default | Risky field | Default |
|---|---|---|---|---|
| Gross profit / salary (x) | `gp_salary_ideal` | 3 | `gp_salary_risky` | 1.5 |
| Net profit / salary (x) | `np_salary_ideal` | 1 | `np_salary_risky` | 0.3 |
| Fixed cost / net profit (x) | `fixed_cost_np_ideal` | 0.5 | `fixed_cost_np_risky` | 1.5 |
| Fixed cost / gross profit (x) | `fixed_cost_gp_ideal` | 0.4 | `fixed_cost_gp_risky` | 0.8 |
| Marketing cost, % of revenue | `marketing_pct_ideal` | 8 | `marketing_pct_risky` | 15 |
| Training and development, % of revenue | `training_pct_ideal` | 3 | `training_pct_risky` | 6 |
| Incentives, increments and appraisals, % of revenue | `incentive_pct_ideal` | 5 | `incentive_pct_risky` | 10 |
| Rent, % of revenue | `rent_pct_ideal` | 8 | `rent_pct_risky` | 15 |
| Electricity, % of revenue | `electricity_pct_ideal` | 3 | `electricity_pct_risky` | 6 |

The ratio fields are Float; the percentage fields are Percent. When you save from the settings dialog, Nakhoda checks that every number is present and not negative, that percentages are between 0 and 100, and that each pair is the right way round (for the profit ratios **Ideal** is not below **Risky**; for the cost ratios **Ideal** is not above **Risky**). If anything fails, nothing is saved.

## Cost Category Keywords

Each field names the expense accounts that count toward a cost category. An expense account is included when its name contains any keyword on the list, ignoring case. Put one keyword per line.

| Field | Fieldname | Default keywords |
|---|---|---|
| **Salary / Payroll Account Keywords** | `salary_cost_keywords` | Salary, Payroll, Wages |
| **Marketing Account Keywords** | `marketing_cost_keywords` | Marketing, Advert, Promotion, Branding |
| **Training & Development Account Keywords** | `training_cost_keywords` | Training, Development, Learning |
| **Incentives / Appraisal Account Keywords** | `incentive_cost_keywords` | Incentive, Bonus, Commission, Appraisal, Increment |
| **Rent Account Keywords** | `rent_cost_keywords` | Rent, Lease |
| **Electricity / Utilities Account Keywords** | `electricity_cost_keywords` | Electricity, Power, Utilities, Utility |

Match the keywords to your chart of accounts. A keyword that is too short, such as "Power" or "Rent", also matches unrelated accounts that contain it. If you empty a list, the dashboards fall back to the built-in words above.

## Executive Reports

| Field | Fieldname | Type | What it does |
|---|---|---|---|
| **Executive Report Recipients** | `executive_report_recipients` | Small Text | Email addresses that receive the emailed executive report, separated by commas or one per line. Nothing is sent when it is empty. The dialog checks that each entry is a valid email address. |

## Query Engine

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Query Engine** | `query_engine` | Select | **MariaDB** | **MariaDB** reads your live database. **DuckDB** runs the intelligence dashboards on a copy of your data, which is faster but only as fresh as the last rebuild. MariaDB is the fallback whenever the copy is missing, stale or cannot be opened. |
| **Warehouse Max Age (hours)** | `warehouse_max_age_hours` | Int | 26 | A DuckDB copy older than this is not used, and the dashboards read MariaDB until the next rebuild. The dialog requires at least 1. |
| **Warehouse Last Synced** | `warehouse_synced_at` | Datetime | none | Read-only. When the copy was last rebuilt. |

Two hidden read-only fields, `warehouse_file` and `warehouse_fingerprint`, record where the copy lives and which version of the code built it.

Choosing DuckDB in the dialog starts a rebuild straight away when no usable copy exists. **Rebuild now** queues a rebuild on demand and is refused until DuckDB is selected. A scheduled rebuild runs at midnight server time.

> **Note:** The Desk description of **Query Engine** says the copy is "rebuilt every few hours". The scheduler in `hooks.py` runs the rebuild once a day, at midnight. The default **Warehouse Max Age** of 26 hours matches the daily schedule.

Permissions still apply on DuckDB: the dashboards' permission queries are translated from MySQL to DuckDB syntax and applied to the copy, so a user sees the same rows on either engine.

## Fields that stay on stock Insights Settings

The fork's `Insights Settings` held more fields than Nakhoda kept. These stay on stock Insights' own settings record and are not copied: `setup_complete`, `onboarding_complete`, `enable_permissions`, `apply_user_permissions`, `auto_execute_query`, `allow_subquery`, `query_result_expiry`, `query_result_limit`, `allowed_origins`, `max_records_to_sync`, `max_memory_usage`, `max_execution_time`, `enable_data_store`, `fiscal_year_start`, `week_starts_on` and `telegram_api_token`. Two fields were unread in the fork and dropped: `active_customer_cutoff_months` and `breakeven_period`.

## Related pages

- [Nakhoda Intelligence Settings reference](../reference/nakhoda-intelligence-settings.md)
- [Nakhoda Settings](settings.md)
- [Roles and permissions](roles-and-permissions.md)
- [Administration](../administration/README.md)
