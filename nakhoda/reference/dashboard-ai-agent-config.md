---
title: Dashboard AI Agent Config
order: 160
---

A **Dashboard AI Agent Config** holds the settings of the AI chat assistant for one dashboard type: its prompt, quick-action buttons, routing keywords, model and temperature, an optional [AI Knowledge Base](ai-knowledge-base.md), and the free-text **Guidance** that the Settings, Agents screen edits. There is at most one record per dashboard type, and the record name is the dashboard type. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing data survives the move, and only its module changed to Nakhoda. One field is new in Nakhoda: `guidance` (with its **Flow Agent** section).

## Two agent paths, two sets of fields

Nakhoda has two ways to answer a dashboard question, and they read different fields of this DocType:

| Path | Code | Fields it reads |
|---|---|---|
| Dashboard chat (`nakhoda.api.intelligence.dashboard_chat`, agents in `nakhoda/intelligence/agents/`) | Loads the config through `get_config` when an agent is created. | `system_prompt`, `quick_actions`, `routing_keywords`, `knowledge_base`, `model_preference`, `temperature`, `include_conversation_history` |
| Flow dashboard agents (`nakhoda/ai/domains.py`, edited from Settings, Agents through `nakhoda.api.agents`) | Builds the instructions from code, then appends the guidance. | `guidance` only |

A search of `nakhoda/` finds no code that reads `is_enabled`, `max_context_tokens`, `max_response_tokens` or `context_fields`; the method `get_context_fields` exists but has no caller. Changing those four fields has no effect today.

> **Unverified:** which of the two paths a given screen of the SPA uses. The chat endpoints and the Flow agents both exist in the code; a search of `frontend/src/` finds no direct call to the chat endpoints. The project's task list notes that for the Flow agents the old `system_prompt` and knowledge base are ignored in favour of guidance.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Dashboard Type | `dashboard_type` | Select | Yes | Unique, and the record name. Options (blank first): Sales, Risk, Inventory, Procurement, Financial, Customer, General, HR, Executive, Tax, Marketing, Manufacturing, ESG, Pricing, ML, Budget Variance. |
| Is Enabled | `is_enabled` | Check | | Default `1`. Not read by any code (see above). |
| Model Preference | `model_preference` | Select | | Default `auto`. Other options are fixed model ids: `nvidia/nemotron-3-super-120b-a12b:free`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `nvidia/nemotron-3-nano-30b-a3b:free`, `google/gemma-4-31b-it:free`, `openai/gpt-oss-20b:free`, `openai/gpt-5.6-terra`, `openai/gpt-5.6-luna`, `anthropic/claude-haiku-4.5`, `google/gemini-3.5-flash`. The field help says: leave on `auto` to use the model configured in Insights Settings, and an explicit model must be valid for the active AI provider. "Insights Settings" is the fork's name; the settings now live in [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md). |
| Knowledge Base | `knowledge_base` | Link (AI Knowledge Base) | | Optional. When set, the chat agent adds the five closest readable chunks of that knowledge base to the prompt before answering. A missing or broken knowledge base is skipped silently and the error is logged as `Agent Grounding: <dashboard type>`. |
| Max Context Tokens | `max_context_tokens` | Int | | Default `2000`. Not read by any code. |
| System Prompt | `system_prompt` | Long Text | | The prompt for the chat agent. Placeholders `{context}` (dashboard data as compact JSON, or "No context available"), `{dashboard_type}` and `{quick_actions}` (one line per button label) are replaced when the prompt is built. Filled with a built-in default on insert for six types (below). |
| Quick Actions | `quick_actions` | JSON | | Array of buttons, `[{label, prompt_template, icon}]`. Filled with four built-in buttons on insert for six types. |
| Routing Keywords | `routing_keywords` | JSON | | Keywords that mark a question as belonging to this dashboard. Filled with a built-in list on insert for six types. |
| Context Fields | `context_fields` | JSON | | Which data keys to put in the context. Filled with built-in keys for six types. Not read by any code. |
| Temperature | `temperature` | Float | | Default `0.7`. `0.0` is deterministic, `1.0` creative. The chat agent uses `0.7` when the value is `0`. |
| Max Response Tokens | `max_response_tokens` | Int | | Default `1500`. Not read by any code. |
| Include Conversation History | `include_conversation_history` | Check | | Default `1`. When on, the last five messages of the session are sent with the question. |
| Guidance | `guidance` | Long Text | | In the **Flow Agent** section. Added after the built-in instructions of this dashboard's Flow agent: house rules, terms, targets, what to recommend. Saved from Settings, Agents. Whitespace at both ends is stripped on save from that screen. |

Section order on the form: Flow Agent (`guidance`), System Prompt Configuration, Quick Actions & Routing, Query Routing, Advanced Settings.

## Naming and type

- DocType: `Dashboard AI Agent Config`, module Nakhoda, standard.
- Naming: by the `dashboard_type` field.
- Track changes: yes.
- Linked DocTypes: [AI Knowledge Base](ai-knowledge-base.md) through `knowledge_base`.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes | | | | |
| Insights User | Yes | | | | |
| System Manager | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |

The Settings, Agents screen saves guidance with the permission of **Nakhoda Settings** write, not of this DocType, and then writes the config with permissions ignored. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

**`before_insert`** fills `system_prompt`, `quick_actions`, `routing_keywords` and `context_fields` from built-in defaults for the types Sales, Risk, Inventory, Procurement, Financial and Customer, but only for fields you left empty. For the other ten types the prompt is left empty and the three JSON fields are stored as an empty list `[]`, so the chat agent falls back to its own built-in prompt, buttons and keywords.

**`validate`** raises:

| Message | When |
|---|---|
| Invalid dashboard type | `dashboard_type` is blank or not one of the sixteen values above. |
| Temperature must be between 0 and 1 | `temperature` is non-zero and outside 0 to 1. |

**Static helper `get_config(dashboard_type)`** returns the record, creating it with `is_enabled` 1 (and the defaults above) with permissions ignored if it does not exist yet. Every chat agent calls it when it is created, so a record appears the first time a dashboard type is used. `update_agent` calls it when you save guidance.

**Reading values.** `get_system_prompt` uses the stored prompt, or the built-in default for the type, and fills the placeholders. `get_quick_actions`, `get_routing_keywords` and `get_context_fields` return the stored list, or the built-in default when the field is empty. In the chat call, a `model_preference` other than `auto` is tried first and the provider's other models are the fallback.

## Who creates the records

- The app creates a record on demand through `get_config` (see above).
- `nakhoda.api.agents.update_agent` writes `guidance` when you save the Agents tab of Settings. It needs write permission on **Nakhoda Settings**.
- A System Manager can edit any field in the Desk list.

## Related pages

- [AI Knowledge Base](ai-knowledge-base.md)
- [Dashboard Chat Session](dashboard-chat-session.md)
- [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md)
- [Reference overview](README.md)
