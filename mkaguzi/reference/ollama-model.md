---
title: Ollama Model
order: 470
---

Master list of model tags that can be chosen in Mkaguzi Settings for AI finding review. Each record is the exact model tag as published by Ollama Cloud or a local Ollama server. Audit managers add the models their organisation uses; Mkaguzi Settings links to it for the primary model and the fallback models.

**Module:** Mkaguzi. **Kind:** tracks changes.

![Ollama Model list view with a sample record](../images/ollama-model-01-list.png)

![Ollama Model form, Details tab with sample data](../images/ollama-model-02-form.png)

## Naming

Named by the value of the `model_name` field.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Model Name** | `model_name` | Data | v |  |  | Exact ollama.com / local Ollama model tag, e.g. kimi-k2 Exact tag sent to the provider (for example kimi-k2 or gpt-oss:20b); also the record name. Unique. List view. |
| **Cloud Model** | `is_cloud` | Check |  | `1` |  | Informational flag; defaults on. List view. |
| **Description** | `description` | Small Text |  |  |  |  |

## Permissions

Roles and rights from the DocType JSON.

| Role | Read | Write | Create | Delete | Report | Export | Print |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  | v |
| Audit Manager | v | v | v |  |  |  |  |

## Behaviour

- The record name is the `model_name` (naming By fieldname). There is no controller logic.
- Installation seeds ten tags, all with Cloud Model on: `kimi-k2`, `minimax-m3`, `glm-5.1`, `gpt-oss:120b`, `gpt-oss:20b`, `deepseek-v3.1`, `qwen3-coder:480b`, `qwen3:235b`, `llama3.1:70b` and `mistral`. When Mkaguzi Settings has no primary model, `kimi-k2` is set. A migration fills the fallback list with `minimax-m3` and `glm-5.1` on sites that had none.
- Mkaguzi Settings uses it in two places: `Ollama Model` (primary, a link) and `Ollama Fallback Models` (a multi-select table whose rows, `Mkaguzi Ollama Fallback`, link to this DocType). Fallbacks are tried in the order shown, after the primary.
- Cloud vs local is decided by the AI Provider setting, not by `is_cloud`; the flag is informational.
- Role permissions: System Manager read, write, create and delete; Audit Manager read, write and create.

## Related pages

- [Reference index](README.md)
