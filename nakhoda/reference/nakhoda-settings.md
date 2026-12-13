---
title: Nakhoda Settings
order: 10
---

**Nakhoda Settings** is the site-wide Single DocType for the question-answering half of Nakhoda: how many rows an answer may return, whether a model may be called at all, which AI provider and model answer questions, and how many model calls are allowed per period. It is read by the query engine (`engine/run.py`), the agent (`agent/manager.py`, `agent/thread.py`, `agent/providers.py`, `agent/tiers.py`, `agent/quota.py`) and the Ask endpoint (`ai/ask.py`).

The page is edited in two places: the **AI Provider** and general tabs of the Nakhoda Settings page in the app, and the Desk form at `/app/nakhoda-settings`. Both write the same fields. For a task-oriented walkthrough see [Settings](../getting-started/settings.md). The intelligence dashboards and the business thresholds live on a different record: [Nakhoda Intelligence Settings](nakhoda-intelligence-settings.md).

## How the AI fields are used

- **One provider is active at a time.** `ai_provider` selects which credential, base URL and model fields are read. The other providers' fields are kept as typed and ignored, so you can switch provider without retyping a working key.
- **Credentials are database first.** An API key typed here wins. If the field is blank, the provider's environment variable is used (`OPENROUTER_API_KEY`, `OPENAI_API_KEY`, `NVIDIA_API_KEY`, `OLLAMA_API_KEY`, `MOONSHOT_API_KEY`), then the legacy pair `NAKHODA_AGENT_API_KEY` / `NAKHODA_AGENT_BASE_URL`. A change made here takes effect without a redeploy.
- **Models map to tiers.** The agent tries tiers in the order `FAST`, `BALANCED`, `PREMIUM`. `FAST` uses the provider's primary model (`ai_model`, `openai_model`, `nvidia_model`, `ollama_model`, `moonshot_model`). `BALANCED` uses the fallback model; only OpenRouter has a separate fallback field (`ai_model_fallback`), so every other provider uses its single model on both rungs. `PREMIUM` has no field: it exists only when the environment variable `NAKHODA_AGENT_MODEL_PREMIUM` is set, and is reached only after a lower tier fails. An environment variable `NAKHODA_AGENT_MODEL_FAST` or `NAKHODA_AGENT_MODEL_BALANCED` (comma-separated list) is used only when the stored model field for that tier is blank.
- **Two question paths.** `agent/manager.py` and the multi-step loop in `agent/thread.py` (see [Nakhoda Thread Turn](nakhoda-thread-turn.md)) use the provider and model fields on this page. The Ask box (`api/agent.py:ask`, `ai/ask.py`) starts a Frappe Flow session instead, which runs on the first enabled **Flow Model** on the site; that path checks and spends the request quota on this page but does not read `enable_ai` or the provider fields.

## Fields

Layout: **Limits**, **Permissions**, **AI Provider** (master switch and provider choice), one collapsible section per provider, then **Schedule & Limits**. No field is required.

### Limits and permissions

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Max Rows Returned | `max_rows` | Int | No | Default `100000`. The row cap for a result, applied after permissions. It is used when the caller passes no limit; a `limit` passed to an API call replaces it (`engine/run.py:row_cap`). When the result reaches the cap the response carries `truncated: true`. If the field was never written, the code falls back to `100000`. |
| Result Cache TTL (Seconds) | `cache_ttl` | Int | No | Default `3600`. See the note below the table. |
| Fail On Unreadable Columns | `strict_columns` | Check | No | Default `0`. Off: a pipeline naming a column the viewer cannot read has that column dropped. On: it raises. Either way the column is never returned. There is deliberately no switch for user permissions: they are injected by the resolver that builds every pipeline. See the note below the table. |

> **Unverified:** I found no Python code in the app that reads `cache_ttl` or `strict_columns`; only the Nakhoda Settings page edits them. Confirm on a running site whether either changes behaviour before telling users to rely on it.

### AI provider

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Enable AI | `enable_ai` | Check | No | Default `1`. Off: no model is ever called. Verified queries, the query builder and dashboards still run, and the agent answers "AI is turned off" instead of guessing. A field that was never saved reads as **on**, not off (`setting_enabled`). |
| Provider | `ai_provider` | Select | No | Options: `openrouter`, `openai`, `nvidia`, `ollama`, `ollama_cloud`, `moonshot`. Default `openrouter`. Shown when `enable_ai` is on. An unset or unrecognised value behaves as `openrouter`. |

### OpenRouter

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| API Key | `openrouter_api_key` | Password | No | From openrouter.ai/keys. Falls back to `OPENROUTER_API_KEY` when blank. |
| Primary Model | `ai_model` | Data | No | Default `nvidia/nemotron-3-super-120b-a12b:free`. The `FAST` tier's model. |
| Fallback Model | `ai_model_fallback` | Data | No | Default `nvidia/nemotron-3-ultra-550b-a55b:free`. The `BALANCED` tier's model: what a validation failure escalates to, and where a multi-table question starts. |

Base URL used: `https://openrouter.ai/api/v1`.

### OpenAI

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Authentication | `openai_auth_mode` | Select | No | Options: `API Key`, `ChatGPT Subscription`. Default `API Key`. API Key bills a metered key against `api.openai.com` or the Base URL. ChatGPT Subscription bills a connected ChatGPT Plus or Pro account: traffic goes to `https://chatgpt.com/backend-api/codex` and the API Key is ignored while it is selected. No Claude-subscription option exists, because Anthropic publishes no consumer OAuth API for Claude.ai sessions. |
| API Key | `openai_api_key` | Password | No | Shown unless `openai_auth_mode` is `ChatGPT Subscription`. From platform.openai.com/api-keys, or the bearer token of your gateway. Falls back to `OPENAI_API_KEY` when blank. |
| Base URL | `openai_base_url` | Data | No | Default `https://api.openai.com/v1`. Shown unless `openai_auth_mode` is `ChatGPT Subscription`. Environment fallback `OPENAI_BASE_URL`. |
| Model | `openai_model` | Data | No | Default `gpt-5.6-terra`. |
| Connected ChatGPT Account | `chatgpt_oauth_account_label` | Data | No | Read-only. Shown when `openai_auth_mode` is `ChatGPT Subscription`. Set by **Connect** / **Disconnect** on the AI Provider tab, never typed. |
| (no label) | `chatgpt_oauth_account_id` | Data | No | Hidden, read-only. Written by the ChatGPT sign-in. |
| (no label) | `chatgpt_oauth_expires_at` | Int | No | Hidden, read-only. Token expiry. |
| (no label) | `chatgpt_oauth_access_token` | Password | No | Hidden. Written by the ChatGPT sign-in (`agent/chatgpt_subscription_auth.py`, the only writer). |
| (no label) | `chatgpt_oauth_refresh_token` | Password | No | Hidden. Same writer. |

### NVIDIA NIM

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| API Key | `nvidia_api_key` | Password | No | From build.nvidia.com. Falls back to `NVIDIA_API_KEY` when blank. |
| Model | `nvidia_model` | Data | No | Default `nvidia/nemotron-3-super-120b-a12b`. |

Base URL used: `https://integrate.api.nvidia.com/v1`.

### Ollama

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Base URL | `ollama_base_url` | Data | No | Default `http://localhost:11434`. Used for both `ollama` and `ollama_cloud`. When the provider is `ollama_cloud`, a loopback address (`localhost`, `127.0.0.1`, `0.0.0.0`, `::1`) is ignored and `https://ollama.com` is used. `/v1` is appended automatically. Environment fallback `OLLAMA_BASE_URL`. |
| API Key | `ollama_api_key` | Password | No | Ollama Cloud only; a local daemon needs no key (a placeholder is sent because the OpenAI client library refuses to start without one). Falls back to `OLLAMA_API_KEY` when blank. |
| Model | `ollama_model` | Data | No | Default `llama3.1`. |

### Kimi (Moonshot)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Authentication | `moonshot_auth_mode` | Select | No | Options: `API Key`, `Kimi Subscription`. Default `API Key`. These are two separate services: a Moonshot Open Platform key is rejected by the Kimi Code endpoint, and a Kimi Code subscription serves the `kimi-for-coding` models rather than the Open Platform catalogue. |
| API Key | `moonshot_api_key` | Password | No | Shown unless `moonshot_auth_mode` is `Kimi Subscription`. From platform.moonshot.ai. Falls back to `MOONSHOT_API_KEY` when blank. |
| Model | `moonshot_model` | Data | No | Default `kimi-k3`. Shown unless `moonshot_auth_mode` is `Kimi Subscription`. |
| Connected Kimi Account | `kimi_oauth_account_label` | Data | No | Read-only. Shown when `moonshot_auth_mode` is `Kimi Subscription`. Set by **Connect** / **Disconnect** on the AI Provider tab. |
| (no label) | `kimi_oauth_expires_at` | Int | No | Hidden, read-only. Token expiry. |
| (no label) | `kimi_oauth_access_token` | Password | No | Hidden. Written by `agent/kimi_subscription_auth.py`, the only writer. |
| (no label) | `kimi_oauth_refresh_token` | Password | No | Hidden. Same writer. |
| (no label) | `kimi_device_id` | Data | No | Hidden, read-only. Stable per-site device id the Kimi Code grant is tied to. |

Base URL used: `https://api.moonshot.ai/v1` (override with `MOONSHOT_BASE_URL`); with a Kimi subscription the Kimi Code endpoint is used instead.

### Schedule and limits

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Quota Reset | `quota_reset_schedule` | Select | No | Options: `Disabled`, `Daily`, `Weekly`, `Monthly`. Default `Daily`. How long one quota window lasts (1 day, 7 days, 1 month). `Disabled`: the counter never resets on its own and has to be cleared by hand. |
| Last AI Answer | `last_ai_answer` | Datetime | No | Read-only. Set each time a question is answered. |
| Request Quota | `daily_ai_quota` | Int | No | Default `100`. Model calls allowed per reset window. `0` means no cap. Despite the fieldname, the window is the one chosen in **Quota Reset**, not always a day. |
| Quota Used | `ai_quota_used` | Int | No | Read-only. Questions answered in the current window. |
| (no label) | `quota_window_start` | Datetime | No | Hidden, read-only. When the current window opened. |

## Naming and type

- DocType: `Nakhoda Settings` (module Nakhoda), a **Single** DocType, so there is exactly one record and no naming series.
- Not submittable; no child tables.
- Linked DocTypes: none. Companion records: [Nakhoda Intelligence Settings](nakhoda-intelligence-settings.md) for dashboards, [Nakhoda Agent Run](nakhoda-agent-run.md) for the log of questions this page governs.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | n/a (Single) |  | n/a (Single) |
| Nakhoda Admin | Yes | Yes | n/a (Single) |  | n/a (Single) |

Both roles also have email, export, print, report and share. `Nakhoda User` has no permission on this DocType. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller class has no `validate` or event hooks; Frappe's field types are the only validation. What the module does provide:

- `setting_enabled(fieldname)`: reads a Check field so that a value that was never written counts as the field's shipped default, not as off. `enable_ai` is read this way. This is why a freshly installed site answers questions before anyone has saved the page.
- **Quota window** (`agent/quota.py`). On every quota read the window is evaluated: if `quota_window_start` is empty, or older than the window length set by `quota_reset_schedule`, `ai_quota_used` is set to `0` and `quota_window_start` to now. The daily scheduler event `nakhoda.agent.quota.reset_quota` does the same as a backstop, so a site with a paused scheduler is not locked out. A question is counted once it has been answered, not per provider call, so retries across models and tiers do not cost extra, and a question nobody answered is not counted.
- **Order of checks in `agent/manager.py:ask`**: an empty question; a matching **verified query** (answered without a model, so it works when AI is off or the quota is used up); then `enable_ai`; then the quota; then the data source and model tiers.

### Messages a user can see

| Message | When |
|---|---|
| `AI is turned off (Nakhoda Settings, AI Provider tab).` | `enable_ai` is off; the agent and the multi-step loop refuse before calling a model. |
| `The AI request quota for this period is used up (Nakhoda Settings, AI Provider tab).` | Quota reached. |
| `No AI model is configured (Nakhoda Settings, AI Provider tab).` | No tier holds a model id. |
| `No API key configured for <provider> (Nakhoda Settings AI Provider tab).` | The selected provider needs a key and none is stored or in the environment. |
| `ChatGPT Subscription selected but not connected (AI Provider settings tab).` | `openai_auth_mode` is `ChatGPT Subscription` with no valid token. |
| `Kimi Subscription selected but not connected (AI Provider settings tab).` | `moonshot_auth_mode` is `Kimi Subscription` with no valid token. |
| `AI is not set up. Add a model under Flow settings, then run migrate.` | The Ask box: no enabled Flow agent exists. |
| `The AI question limit for this period is used up.` | The Ask box: quota reached. |

## Related pages

[Settings](../getting-started/settings.md), [Nakhoda Intelligence Settings](nakhoda-intelligence-settings.md), [Nakhoda Agent Run](nakhoda-agent-run.md), [Nakhoda Thread Turn](nakhoda-thread-turn.md), [Nakhoda Space](nakhoda-space.md), [Reference](README.md).
