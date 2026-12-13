---
title: AI providers and models
order: 40
---

Nakhoda talks to a language model through one of six providers. The provider, its credentials and its model names are set in **Nakhoda Settings** (see [Nakhoda Settings](../getting-started/settings.md) and the [field reference](../reference/nakhoda-settings.md)). This page explains how the provider is chosen, how a model is picked per question, and what happens when a model fails.

The app currently has two AI stacks and each has its own settings, provider list and quota:

| Stack | Used by | Settings document |
|---|---|---|
| Flow stack | **Ask** (`api/agent.py: ask`, `get_answer`), the domain agents, the executive report | Models come from Frappe Flow (**Flow Model** and its provider keys), not from the fields on this page. |
| Provider stack (older) | `agent/manager.py`, the thread loop (`api/agent.py: converse`), `api/ai.py`, `api/agents.py` | **Nakhoda Settings** (this page) |
| Intelligence stack | `intelligence/ai/*` (dashboard AI summaries) | **Nakhoda Intelligence Settings** (see [AI quota and usage](ai-quota-and-usage.md)) |

ADR 0002 records that the chat stack was replaced by Flow. The older stack, its endpoints and its settings screen remain in the code and are still whitelisted, so this page documents them.

## Providers

All providers except the ChatGPT subscription are called through the OpenAI SDK with `temperature=0`. The default provider is `openrouter`; an empty or unknown `ai_provider` falls back to it.

| `ai_provider` | Label | Default base URL | Key field | Environment variable | Model field (default) |
|---|---|---|---|---|---|
| `openrouter` | OpenRouter | `https://openrouter.ai/api/v1` | `openrouter_api_key` | `OPENROUTER_API_KEY` | `ai_model` (`nvidia/nemotron-3-super-120b-a12b:free`); fallback `ai_model_fallback` (`nvidia/nemotron-3-ultra-550b-a55b:free`) |
| `openai` | OpenAI | `https://api.openai.com/v1` | `openai_api_key` | `OPENAI_API_KEY` | `openai_model` (`gpt-5.6-terra`); base URL override `openai_base_url` or `OPENAI_BASE_URL` |
| `nvidia` | NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | `nvidia_api_key` | `NVIDIA_API_KEY` | `nvidia_model` (`nvidia/nemotron-3-super-120b-a12b`) |
| `ollama` | Ollama | `http://localhost:11434` | none | none | `ollama_model` (`llama3.1`); `ollama_base_url` or `OLLAMA_BASE_URL` |
| `ollama_cloud` | Ollama Cloud | `https://ollama.com` | `ollama_api_key` | `OLLAMA_API_KEY` | `ollama_model`. A loopback `ollama_base_url` is ignored for this provider. |
| `moonshot` | Kimi (Moonshot) | `https://api.moonshot.ai/v1` | `moonshot_api_key` | `MOONSHOT_API_KEY` | `moonshot_model` (`kimi-k3`); `MOONSHOT_BASE_URL` |

Notes:

- Ollama's URL has `/v1` appended. A local Ollama with no key is sent the placeholder key `ollama`.
- The key is resolved in this order: the field in **Nakhoda Settings**, then the provider's environment variable, then the legacy variable `NAKHODA_AGENT_API_KEY`. `NAKHODA_AGENT_BASE_URL` is the matching legacy base URL.
- Environment variables let an operator supply a key without storing it in the database. The password fields are stored encrypted by Frappe; this page does not describe how to obtain a key from any provider.

## Master switch

`enable_ai` turns the whole provider stack off. When it is off, generated answers are refused with `AI is turned off (Nakhoda Settings AI Provider tab).` Verified queries still answer (see below). An absent settings row counts as on, because the field default is 1.

## Subscription logins

Two providers can authenticate with a user's subscription instead of an API key.

| Provider | Switch | Behaviour |
|---|---|---|
| OpenAI | `openai_auth_mode` = `ChatGPT Subscription` | Requests go to `https://chatgpt.com/backend-api/codex` over the Responses API with server-sent events (180 second timeout). Models whose names start with `gpt-5`, `o1`, `o3` or `o4` are sent with low reasoning effort and `max_output_tokens=25000`. |
| Moonshot | `moonshot_auth_mode` = `Kimi Subscription` | Requests go to the Kimi coding endpoint with a fixed pair of subscription models. |

The login state lives in the `chatgpt_oauth_*`, `kimi_oauth_*` and `kimi_device_id` fields. Only the auth modules write them (`agent/chatgpt_subscription_auth.py` and `agent/kimi_subscription_auth.py` for this stack; `intelligence/ai/openai_codex_auth.py` and `kimi_code_auth.py` for the intelligence stack); you should not edit them by hand. Subscription headers are sent only in these two modes. If you select a subscription mode and are not connected, the question fails with `ChatGPT Subscription selected but not connected (AI Provider settings tab).` or the Kimi equivalent; reconnect from the **AI Provider** tab.

> **Unverified:** the exact return shapes of the subscription login and status endpoints. The catalogue marks them as plain dicts. Do not rely on their keys.

## Model tiers, routing and fallback

Each generated question is run in a ladder of tiers (`agent/tiers.py`, `agent/router.py`, `agent/manager.py`).

| Tier | Models |
|---|---|
| `FAST` | The primary model (for OpenRouter, `ai_model`). |
| `BALANCED` | The fallback model (`ai_model_fallback`); if none is set, the primary again. |
| `PREMIUM` | Operations only: a comma-separated list in the environment variable `NAKHODA_AGENT_MODEL_PREMIUM`. There is no settings field. |

For any tier, `NAKHODA_AGENT_MODEL_<TIER>` (comma-separated) is used **only when the settings field is blank**. A variable set to an empty string means "no models for this tier".

**Starting tier.** `route(question, index)` looks at which tables the question maps to in the semantic index: no table matched, or exactly one table, starts at `FAST`; more than one table, or any child table, starts at `BALANCED`. A question never starts at `PREMIUM`.

**Escalation.** Each model is asked once, plus at most one repair attempt when its query is refused by the grammar or by validation. Only an `INVALID` outcome moves to the next tier. A model already tried on a lower tier is not asked again; a tier with no untried model is skipped. `escalate()` returns nothing at `PREMIUM`.

**Rate limits.** Three consecutive rate-limit responses (`RATE_LIMIT_CIRCUIT = 3`) stop the ladder and the question fails with `rate limited repeatedly: {detail}`.

**Verified queries first.** Before any model is called, the question is compared with every submitted **Nakhoda Verified Query**: normalised text equality, ignoring case, punctuation and whitespace. A match answers with no model call and no quota use, even when AI is off.

Every question, answered or not, writes a **Nakhoda Agent Run** row recording the tier, model, escalation and degradation reasons, the operations used and the outcome. See [AI quota and usage](ai-quota-and-usage.md).

## Intelligence model router

The dashboard AI features use a separate router (`intelligence/ai_reasoning/model_router.py`) with three hard-coded models:

| Level | Model | Share of the daily quota |
|---|---|---|
| `FAST` | `nvidia/nemotron-3-nano-30b-a3b:free` | 70% |
| `BALANCED` | `nvidia/nemotron-3-super-120b-a12b:free` | 25% |
| `PREMIUM` | `anthropic/claude-haiku-4.5` | 5% |

A request whose preferred level has used its share falls back to a cheaper level. The model names are constants in the file; changing them is a code change.

## Test a connection

`api.ai.test_connection` checks a provider from the settings screen. Its failure texts are `Could not reach {0}.`, `The connection timed out.` and `The endpoint rejected this credential (HTTP 401).`, plus a status message for an Ollama HTTP error.

## Messages you may see

| Message | Meaning |
|---|---|
| `AI is turned off (Nakhoda Settings AI Provider tab).` | `enable_ai` is off. |
| `No API key configured for {label} (Nakhoda Settings AI Provider tab).` | The chosen provider needs a key and none was found in the field or environment. |
| `No AI model is configured (Nakhoda Settings, AI Provider tab).` | The tier ladder produced no model. |
| `ChatGPT subscription rate limit reached.` | The subscription's own rate limit; retry later. |
| `ChatGPT subscription token was rejected. Reconnect from the AI Provider settings tab.` | Login expired. |
| `ChatGPT backend error (HTTP {status}): ...` | The first 300 characters of the backend's reply follow. |
| `every model in tier {tier} was unavailable: ...` | All models in the tier failed. |

The complete list is in [Logs and error codes](logs-and-error-codes.md).
