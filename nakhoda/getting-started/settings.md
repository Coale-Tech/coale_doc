---
title: Nakhoda Settings
order: 40
---

Nakhoda Settings is a single record (one row per site, module **Nakhoda**) that holds the row limit, the result cache time, the column-permission switch, the question quota and the fields of the earlier AI provider stack. You open it in the Desk at `/app/nakhoda-settings`, from the **Settings** shortcut on the **Nakhoda** workspace, or edit five of its fields from the settings dialog in the web app.

Only **System Manager** and **Nakhoda Admin** can read or write it. Both roles also have share, export, report, email and print on it.

> **Note:** Two other records hold related settings. [Nakhoda Intelligence Settings](intelligence-settings.md) configures the intelligence dashboards and their own AI provider. The model that answers **Ask** is not set here: it is a Frappe Flow Model, chosen on the **AI Model** tab of the settings dialog. See [First run](first-run.md).

## Where each field is edited

| Place | Fields |
|---|---|
| Settings dialog, **General** tab | **Max Rows Returned**, **Result Cache TTL (Seconds)** |
| Settings dialog, **AI Model** tab | **Quota Reset**, **Request Quota**; shows **Quota Used** and **Last AI Answer** read-only |
| Settings dialog, **Permissions** tab | **Fail On Unreadable Columns** |
| Desk form only | Everything else: **Enable AI**, the provider and every provider credential and model field |

The dialog sends only those five fields. It never writes the read-only quota fields back, because the server updates them and a stale copy would overwrite a newer value.

## Limits

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Max Rows Returned** | `max_rows` | Int | 100000 | A hard cap on the number of rows in any result, applied after permissions. The engine uses a call's own limit if it has one, then this value, then 100000 if the field was never written. |
| **Result Cache TTL (Seconds)** | `cache_ttl` | Int | 3600 | How long a cached result is kept. |

> **Unverified:** No code outside the DocType definition reads `cache_ttl` at HEAD. The value is stored and shown in the dialog, but this page could not confirm that the result cache uses it.

## Permissions

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Fail On Unreadable Columns** | `strict_columns` | Check | Off | Intended behaviour, from the field's description: with the switch off, a pipeline that names a column you cannot read has that column dropped; with it on, the pipeline raises an error. In both cases the column is never returned. |

> **Unverified:** No code outside the DocType definition reads `strict_columns` at HEAD. At HEAD, a column or table you may not read raises a permission error from stock Insights regardless of this switch. See [Roles and permissions](roles-and-permissions.md#how-a-question-is-restricted).

There is deliberately no switch here for user permissions themselves. They apply to every question and cannot be turned off.

## AI Provider

These fields describe the provider stack that Nakhoda used before Ask moved onto Frappe Flow. They are still stored, still copied forward when a site is migrated from earlier settings, and still read by the older `converse` agent endpoint and `agent.manager.ask()`, but **Ask does not read them**. Ask uses the Flow Model you pick on the **AI Model** tab, and checks only that the agent is enabled, that quota remains and that you hold the Flow User role.

The repository's design record (ADR 0002) lists this older stack for deletion. Treat the provider fields as likely to be removed.

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Enable AI** | `enable_ai` | Check | On | The master switch for the older stack. Off: no model is called by that stack; verified queries and dashboards still run, and the older `agent.manager.ask()` answers that AI is turned off. A row that was never written counts as on. |
| **Provider** | `ai_provider` | Select | `openrouter` | Which endpoint the older stack calls, and so which credential and model fields below are read. The other providers' fields are ignored. Shown when **Enable AI** is on. Options: `openrouter`, `openai`, `nvidia`, `ollama`, `ollama_cloud`, `moonshot`. |

Every API key is a Password field. When one is blank, the stack falls back to the provider's environment variable named below. Setting the key here wins, so an administrator's change takes effect without a redeploy.

### OpenRouter

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **API Key** | `openrouter_api_key` | Password | none | Key from openrouter.ai/keys. Falls back to `OPENROUTER_API_KEY`. |
| **Primary Model** | `ai_model` | Data | `nvidia/nemotron-3-super-120b-a12b:free` | The model of the fast tier. |
| **Fallback Model** | `ai_model_fallback` | Data | `nvidia/nemotron-3-ultra-550b-a55b:free` | The model of the balanced tier: where a validation failure escalates to, and where a multi-table question starts. |

### OpenAI

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Authentication** | `openai_auth_mode` | Select | **API Key** | **API Key** is metered per token against api.openai.com or the Base URL. **ChatGPT Subscription** bills a connected ChatGPT Plus or Pro account instead: traffic goes to the ChatGPT backend and the API Key is ignored. The description notes there is no Claude-subscription equivalent, because Anthropic publishes no consumer sign-in API. |
| **API Key** | `openai_api_key` | Password | none | Key from platform.openai.com, or the bearer token of your gateway. Falls back to `OPENAI_API_KEY`. Hidden in Subscription mode. |
| **Base URL** | `openai_base_url` | Data | `https://api.openai.com/v1` | An OpenAI-compatible endpoint. Hidden in Subscription mode. |
| **Model** | `openai_model` | Data | `gpt-5.6-terra` | The model name sent to the provider. |
| **Connected ChatGPT Account** | `chatgpt_oauth_account_label` | Data | none | Shown only in Subscription mode. Set by **Connect** and **Disconnect**, not edited by hand. |

Four more fields hold the device-login result and are hidden: `chatgpt_oauth_account_id`, `chatgpt_oauth_expires_at`, `chatgpt_oauth_access_token` and `chatgpt_oauth_refresh_token`. The sign-in belongs to the site, not to a user: every question on the site bills the same account.

### NVIDIA NIM

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **API Key** | `nvidia_api_key` | Password | none | Key from build.nvidia.com. Falls back to `NVIDIA_API_KEY`. |
| **Model** | `nvidia_model` | Data | `nvidia/nemotron-3-super-120b-a12b` | The model name sent to the provider. |

### Ollama

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Base URL** | `ollama_base_url` | Data | `http://localhost:11434` | Where Ollama runs. A loopback address is ignored when the provider is `ollama_cloud`, which is served from `https://ollama.com`. |
| **API Key** | `ollama_api_key` | Password | none | Ollama Cloud only; a local daemon needs no key. Falls back to `OLLAMA_API_KEY`. |
| **Model** | `ollama_model` | Data | `llama3.1` | The model name sent to the provider. |

### Kimi (Moonshot)

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Authentication** | `moonshot_auth_mode` | Select | **API Key** | **API Key** or **Kimi Subscription**. These are two separate services. A Moonshot Open Platform key is rejected by the Kimi Code endpoint, and a Kimi Code subscription serves different models from the Open Platform catalogue. |
| **API Key** | `moonshot_api_key` | Password | none | Key from platform.moonshot.ai. Falls back to `MOONSHOT_API_KEY`. Hidden in Subscription mode. |
| **Model** | `moonshot_model` | Data | `kimi-k3` | The model name sent to the provider. Hidden in Subscription mode. |
| **Connected Kimi Account** | `kimi_oauth_account_label` | Data | none | Shown only in Subscription mode. Set by **Connect** and **Disconnect**. |

Four more fields are hidden: `kimi_oauth_expires_at`, `kimi_oauth_access_token`, `kimi_oauth_refresh_token`, and `kimi_device_id`, a stable per-site device id the Kimi Code sign-in is tied to.

## Schedule & Limits

These fields drive the question quota that **Ask** uses. They are the only AI fields on this record that Ask reads.

| Field | Fieldname | Type | Default | What it does |
|---|---|---|---|---|
| **Quota Reset** | `quota_reset_schedule` | Select | **Daily** | How often the quota resets: **Disabled**, **Daily**, **Weekly** or **Monthly**. **Disabled** means the counter never resets by itself and an administrator must clear it. |
| **Request Quota** | `daily_ai_quota` | Int | 100 | Questions allowed in one window. `0` means no cap. Despite the fieldname, the window is whatever **Quota Reset** says. |
| **Quota Used** | `ai_quota_used` | Int | none | Read-only. Questions counted in the current window. |
| **Last AI Answer** | `last_ai_answer` | Datetime | none | Read-only. When a question last reached the model. |

The record also stores a hidden, read-only `quota_window_start` that marks when the current window opened.

How the quota counts:

- It counts questions, not calls to a provider. A question the older stack retries across models counts once.
- The window is worked out when the quota is read. A scheduled daily job also resets it as a backstop, so a missed job does not leave a stale count.
- A verified query answers without a model and never counts.

## Related pages

- [Nakhoda Settings reference](../reference/nakhoda-settings.md)
- [Nakhoda Intelligence Settings](intelligence-settings.md)
- [First run](first-run.md)
- [Roles and permissions](roles-and-permissions.md)
