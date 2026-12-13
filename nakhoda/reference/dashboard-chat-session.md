---
title: Dashboard Chat Session
order: 170
---

A **Dashboard Chat Session** is one conversation between one user and the AI assistant of one dashboard type. It stores the messages, the dashboard data the assistant was given, and when the conversation was last active. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing conversations survive the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `CHAT-.YYYY.-.#####`. |
| Dashboard Type | `dashboard_type` | Select | Yes | Same sixteen values as [Dashboard AI Agent Config](dashboard-ai-agent-config.md): Sales, Risk, Inventory, Procurement, Financial, Customer, General, HR, Executive, Tax, Marketing, Manufacturing, ESG, Pricing, ML, Budget Variance. Shown in the list and a standard filter. |
| User | `user` | Link (User) | Yes | The owner. Defaults to the session user on insert. Shown in the list and a standard filter. |
| Session Title | `session_title` | Data | | Optional display title. The app never sets it; the session list endpoint returns it when someone has typed one. |
| Last Activity | `last_activity` | Datetime | | Updated on every message. Defaults to the insert time. It is the sort field of the list. |
| Is Active | `is_active` | Check | | Default `1`. Only one session per user and dashboard type is meant to be active. |
| Messages | `messages` | JSON | | Array of `{id, role, content, timestamp, metadata}`; role is `user` or `assistant`. |
| Context Snapshot | `context_snapshot` | JSON | | The dashboard data the assistant was given (the field help says "at session start"). A new session starts with `{}`; `update_session_context` replaces it. Over-size data is replaced by a placeholder, described below. |
| Compressed Context | `compressed_context` | JSON | | A smaller version of the context used in prompts. |

## Naming and type

- DocType: `Dashboard Chat Session`, module Nakhoda, standard.
- Naming: by naming series, `CHAT-.YYYY.-.#####`.
- Track changes: no. The list is sorted by `last_activity`, newest first.
- Linked DocTypes: `User`. [Insights AI Query](insights-ai-query.md) has a `conversation` link to this DocType.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes | Yes | Yes | Yes | |
| Insights User | Yes | Yes | Yes | Yes | |
| Insights Viewer | Yes | Yes | Yes | | |
| System Manager | Yes | Yes | Yes | Yes | Email, Export, Print, Report, Share |

None of these rows has an owner restriction, so by DocType permission alone a holder of one of these roles can read every user's sessions in the Desk. The chat endpoints add their own rule: a session is returned only to its owner (or Administrator). For anyone else, and for an id that does not exist, the endpoint answers with the same error, `Session not found`, so ids cannot be probed. The endpoints also require the **Nakhoda Intelligence** role. `Insights Viewer` is not a role stock Insights defines; Frappe creates it from this permission row when the DocType is imported. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

**`before_insert`** sets `user` to the session user, `last_activity` to now, and `messages` to an empty list when they are empty.

**`validate`** raises `Invalid dashboard type` when `dashboard_type` is blank or not one of the sixteen values.

**Methods used by the chat endpoints:**

| Method | Behaviour |
|---|---|
| `add_message(role, content)` | Cuts `content` to 5000 characters plus `...`, numbers the message, stores empty `metadata` to save space, keeps only the last 20 messages, updates `last_activity` and saves with permissions ignored. |
| `set_context(context, compressed)` | Stores the context as JSON. If the serialised context is over 60,000 characters it stores `{"truncated": true, "reason": "Context too large"}` instead. A compressed context over the same limit is trimmed first: lists to 10 items, strings to 1000 characters plus `...`, nested objects to their first 20 keys. |
| `build_conversation_history(max_tokens)` | Walks the messages from newest to oldest and keeps those that fit, estimating one token per four characters. |
| `get_user_recent_session(dashboard_type, user)` | The user's most recent active session for that dashboard type. |
| `get_user_sessions(dashboard_type, user, limit)` | Name, last activity and active flag of the user's sessions, newest first. |

## Who creates the records

All through `nakhoda/api/intelligence/dashboard_chat.py`, which first checks the **Nakhoda Intelligence** role and the DocType permission (and read access to the data behind the dashboard):

- `start_new_session` (POST) sets every active session of the same user and dashboard type to inactive, then inserts a new active session with empty messages and context.
- `get_recent_session` loads the user's latest active session. If its last activity is more than 24 hours old (`SESSION_TIMEOUT_HOURS`) it marks the session inactive and reports no session.
- `send_message` (POST) cuts the question to 2000 characters, appends the question and the answer through `add_message`, and writes an [Insights AI Query](insights-ai-query.md) audit row. If the agent returns an error, only the question is stored.
- `update_session_context` (POST) lets the page send fresh dashboard data: it compresses it with the dashboard's agent and calls `set_context`. `get_session` and `list_sessions` only read (`list_sessions` also returns a message count and a 100-character preview of the last message). Each endpoint that takes a session id loads it through the owner check above.

A System Manager can also create or edit sessions in the Desk.

## Related pages

- [Dashboard AI Agent Config](dashboard-ai-agent-config.md)
- [Insights AI Query](insights-ai-query.md)
- [AI Insight Feedback](ai-insight-feedback.md)
- [AI Insight Share](ai-insight-share.md)
- [Reference overview](README.md)
