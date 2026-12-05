---
title: AI providers and models
order: 50
---

Sheria's AI features (case, hearing, consultation, feedback, template and contract review, and email enhancement) all talk to one place: an Ollama endpoint chosen on the **AI Review** tab of [Sheria Settings](../reference/sheria-settings.md). Ollama can be the hosted service at ollama.com (**Ollama Cloud**) or a server you run yourself (**Ollama local**). This page explains each setting, how the model chain works, how to test the connection and what leaves your system. How users run reviews is in [AI case reviewer](../workflows/ai-case-reviewer.md).

**Who does it:** a System Manager. Reading the settings and using the test buttons needs read permission on Sheria Settings.

## Choose a provider

| | Ollama Cloud (`ollama_cloud`) | Ollama local (`ollama`) |
|---|---|---|
| Runs on | ollama.com | A server you operate, default `http://localhost:11434` |
| Needs | An API key from ollama.com | A reachable Ollama server with the models pulled |
| Data leaves your network | Yes, prompts go to ollama.com | No, if the server is yours |
| Model list | Exactly the models you configure | Configured models plus the models the server reports at `/api/tags` |

If the provider value is not one of the two, Sheria falls back to Ollama Cloud.

## Settings

Open `/desk/sheria-settings` and the **AI Review** tab.

![Sheria Settings, AI Review tab](../images/ai-providers-and-models-01-settings-ai-tab.png)

| Field label | Fieldname | Default | Description |
|---|---|---|---|
| Enable AI Review | `ai_enabled` | Off | Master switch. Advisory output only. The other fields appear when it is on. |
| AI Provider | `ai_provider` | `ollama_cloud` | `ollama_cloud` or `ollama`. |
| Ollama Base URL | `ollama_base_url` | `https://ollama.com` | Cloud: `https://ollama.com`. Local: `http://localhost:11434`. Must start with `http://` or `https://`. If blank, the environment variable `OLLAMA_BASE_URL` is used, then the default for the provider. |
| Ollama API Key | `ollama_api_key` | None | Shown for Ollama Cloud only. Stored encrypted. If blank, the environment variable `OLLAMA_API_KEY` is used. |
| Ollama Model | `ollama_model` | `kimi-k2.6` | The primary model, chosen from [Ollama Model](../reference/ollama-model.md) records. |
| Ollama Fallback Models | `ollama_fallback_models` | None | Models tried in order if the primary fails or returns nothing. |
| Temperature | `ai_temperature` | 0 | 0 gives repeatable output and is recommended. Allowed range 0 to 2. |
| Max Tokens | `ai_max_tokens` | 1024 | Upper limit of the reply length. A blank or zero value uses 1024. |

Saving with **Enable AI Review** on is validated:

| Message | Rule |
|---|---|
| `Ollama API Key is required when AI Review is enabled with Ollama Cloud` | Cloud needs a key (here or in the environment variable). |
| `Ollama Model is required when AI Review is enabled` | The primary model is mandatory. |
| `Temperature must be between 0 and 2` | Range check. |
| `Ollama Base URL must start with http:// or https:// (e.g. https://ollama.com)` | URL format. |

## Add and order models

1. Open the **Ollama Model** list (`/desk/ollama-model`) and click **Add Ollama Model**.
2. Enter the exact tag from ollama.com or `ollama list` in **Model Name**, keep **Cloud Model** ticked for ollama.com models, and save.
3. In Sheria Settings choose the primary in **Ollama Model** and add alternatives in **Ollama Fallback Models**.

![Ollama Model list](../images/ollama-model-01-list.png)

For every AI call Sheria builds the chain: the primary model, then each fallback in order, without duplicates. It sends the request to the first model, and moves to the next if the call errors or the answer is empty. It stops at the first non-empty answer. If every model fails, the review is recorded as failed with the last error text. The model name stored with a review (**Model Used**) is the configured primary model even when a fallback answered, so check the Error Log for fallbacks.

Cloud and local both use the same OpenAI-compatible endpoint, `POST <base URL>/v1/chat/completions` (not streamed, 180 second timeout). When it returns no text Sheria retries the same model through Ollama's native `/api/chat` endpoint.

## Test the connection

1. Save the form after any change. The test refuses to run on unsaved changes.
2. Click **AI** > **Test AI Connection**. Sheria sends a one-word test message (`ping`, 8 tokens) to the first model in the chain and reports `Ollama connected at <url> (model: <model>)` or the error. This is a real provider call and can count against a cloud plan.
3. Click **AI** > **Fetch Available Models** to list the models Sheria will use.

![AI menu on Sheria Settings](../images/ai-providers-and-models-02-settings-ai-menu.png)

Both buttons appear only while **Enable AI Review** is ticked. Without read permission on Sheria Settings they fail with `Not enough permissions to test connection` or `Not enough permissions to fetch models`.

## What is sent and what is stored

- **Sent:** a fixed system prompt (advisory, Kenyan context, no invented citations, reply in JSON) and the text of the record being reviewed, with HTML removed and long text clipped (case description 3,000 characters, template 5,000, email drafts 6,000). Clients' and judges' names are included where the prompt needs them, for example in hearing reviews.
- **Stored:** only the `ai_*` fields on the reviewed record, plus the raw reply (up to 100,000 characters) in the review notes field. Nothing is stored at the provider by Sheria; check the provider's retention terms.
- **Not done:** the AI is never given the authority to change case status, send messages or create records.

## Operating notes

- The reviewers run on the `short` queue; make sure that worker is running.
- A review that cannot reach a model fails after trying the whole chain, and each model can take up to 180 seconds, so a total outage can keep a job busy for several minutes.
- Turning **Enable AI Review** off does not stop the automatic triggers from queuing jobs for new cases and completed hearings; those jobs mark the record `Failed` with `AI Review is disabled in Sheria Settings`. Contract reviews are skipped silently.
- Provider errors are written to the Error Log as `Sheria Ollama API Error`; test and model-list failures as `Sheria Ollama Connection Test` and `Sheria Ollama Models Fetch`.

## Common errors

| Message | Fix |
|---|---|
| `Ollama is not enabled. Configure it in Sheria Settings.` | Enable AI Review; for Cloud add the API key. |
| `No AI models are configured.` | Set **Ollama Model** and save. |
| `Cannot connect to Ollama at <url>.` | Check the base URL, firewall and that the local server is running. |
| `Ollama timeout for model <model>.` | The model took over 180 seconds; use a faster one or add fallbacks. |
| `Model '<model>' not found at <url>.` | The tag does not exist there; correct it or `ollama pull` it on a local server. |
| `Ollama error (HTTP <code>): ...` | The provider refused the request; check key, quota and plan. |

> **Requires external service configuration:** a reachable Ollama server or an Ollama Cloud key, set in the AI Review tab.

## Related pages

- [AI case reviewer](../workflows/ai-case-reviewer.md)
- [Ollama Model](../reference/ollama-model.md)
- [Sheria Settings](../reference/sheria-settings.md)
- [AI and voice internals](../developer/ai-and-voice-internals.md)
- [Error messages](error-messages.md), [Troubleshooting](troubleshooting.md)
