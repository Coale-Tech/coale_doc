---
title: Insights AI Query
order: 190
---

An **Insights AI Query** is an audit row for one question a user asked a dashboard AI assistant, with the answer, the model, timing and the dashboard it came from. It is the trail you read to see who asked what, and which model answered. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing history survives the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `AIQ-.YYYY.-.#####`. |
| Query | `query` | Small Text | Yes | The question. Shown in the list. |
| User | `user` | Link (User) | Yes | Who asked. Defaults to the session user on insert. Shown in the list and a standard filter. |
| Complexity | `complexity` | Select | | `simple`, `medium` or `complex` (blank allowed). Standard filter. |
| Model Used | `model_used` | Data | | The model that answered. Shown in the list. |
| Response | `response` | Long Text | | The answer text. |
| Processing Time (s) | `processing_time` | Float | | Precision 3. |
| Cached | `cached` | Check | | Default `0`. Set when the answer came from the cache. |
| Conversation | `conversation` | Link (Dashboard Chat Session) | | The session the question belongs to. |
| Tokens Used | `tokens_used` | Int | | Token count, when the provider reports it. |
| Source Module | `source_module` | Data | | The field help says "ERPNext module that was queried". The chat endpoint stores the dashboard type here (for example `Sales`). |

The form groups the fields as the question block, a **Response** section and a **Metadata** section.

## Naming and type

- DocType: `Insights AI Query`, module Nakhoda, standard.
- Naming: by naming series, `AIQ-.YYYY.-.#####`.
- Track changes: no.
- Linked DocTypes: `User`, and [Dashboard Chat Session](dashboard-chat-session.md) through `conversation`.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes | Yes | Yes | | |
| Insights User | Yes | Yes | Yes | | |
| Insights Viewer | Yes | | Yes | | |
| System Manager | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |

No row has an owner restriction, so a holder of a read role sees every user's questions and answers in the Desk list. `Insights Viewer` is not a role stock Insights defines; Frappe creates it from this permission row when the DocType is imported. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

`before_insert` sets `user` to the session user when empty. There is no validation.

Two static helpers:

| Helper | Behaviour |
|---|---|
| `log_query(query, response, model_used, complexity, processing_time, cached, conversation, tokens_used, source_module)` | Inserts a row as the session user with permissions ignored and commits. Cuts `query` to 2000 characters and `response` to 60,000. Returns the new name, or `None` after writing an Error Log entry titled `AI Query Log Error` if anything fails. |
| `get_recent_queries(user, limit=10)` | The user's latest rows (name, query, model, complexity, processing time, cached, creation, source module), newest first, through `frappe.get_list`. The app has no caller for it. |

## Who creates the records

Only `send_message` in `nakhoda/api/intelligence/dashboard_chat.py`, after the dashboard agent answers. It passes the question, the first 10,000 characters of the answer, model, timing, cached flag, session name, token count and the dashboard type. The write is wrapped so that a failure to log never breaks the answer. A question the agent could not answer is also logged, with an empty response.

The `get_ai_insights` endpoint (`nakhoda/api/intelligence/ai_insights.py`) requires **create** permission on this DocType before it answers, but it does not write a row; only the chat endpoint does.

## Related pages

- [Dashboard Chat Session](dashboard-chat-session.md)
- [AI Usage Log](ai-usage-log.md)
- [Dashboard AI Agent Config](dashboard-ai-agent-config.md)
- [Reference overview](README.md)
