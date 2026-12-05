---
title: Ollama Model
order: 330
---

An **Ollama Model** is a named entry in the list of AI models that [Sheria Settings](sheria-settings.md) can choose from. Each record is the exact model tag used when the AI reviewers call Ollama (for example `kimi-k2.6`). The settings form picks one **primary** model and a list of **fallback** models from these records; the fallback list is stored in the child table **Sheria Ollama Fallback**. See [AI providers and models](../administration/ai-providers-and-models.md) for how to choose and configure them.

**Module:** Sheria. **Kind:** standard DocType; its child table is documented below.

![Ollama Model list view](../images/ollama-model-01-list.png)

![Ollama Model form](../images/ollama-model-02-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Model Name | `model_name` | Data | Yes | The exact model tag as published by ollama.com or as installed on your local Ollama server. Unique, and it is the record name. Anything that does not match a real tag fails at call time with `Model '<name>' not found at <url>.` |
| Cloud Model | `is_cloud` | Check | No | Default on. Cloud models run on ollama.com; local models run on this server. The flag is informational: the provider choice in Sheria Settings decides where calls go. |
| Description | `description` | Small Text | No | Free text for your own notes. |

## Child table: Sheria Ollama Fallback

Used by the **Ollama Fallback Models** field (`ollama_fallback_models`, a Table MultiSelect) in Sheria Settings. One row per fallback model, in the order they are tried.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Model | `model` | Link to Ollama Model | Yes | A fallback model. |

The child table has its own record names (random hashes) and no permissions of its own: it is edited only through Sheria Settings.

## Naming and type

- Naming: by field, `model_name`.
- Linked DocTypes: none for Ollama Model; the child table links to Ollama Model.
- Not submittable. Track changes on. Cannot be created through Data Import.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |

See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- The DocType has no controller code and no validation: any text is accepted as a **Model Name**.
- The **Fetch Available Models** action on Sheria Settings (`sheria.ai.api.fetch_available_models`) lists the models the provider layer would use. For a local Ollama server it also includes the models discovered on that server at `/api/tags`; for Ollama Cloud it returns the models you configured, without calling ollama.com.
- The order in which a request is tried is: the primary model, then each fallback in table order, with duplicates removed. The first model that returns a non-empty answer is used; if all fail the review is marked `Failed`.
- The example in the screenshots has five cloud models: `kimi-k2.6` (primary), `gemma4`, `minimax-m3`, `nemotron-3-ultra` and `qwen3.5`. A new site has only the models you create here.

## Related pages

- [AI providers and models](../administration/ai-providers-and-models.md)
- [AI case reviewer](../workflows/ai-case-reviewer.md)
- [AI and voice internals](../developer/ai-and-voice-internals.md)
- [Sheria Settings](sheria-settings.md)
