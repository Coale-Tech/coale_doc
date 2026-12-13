---
title: AI Insight Feedback
order: 110
---

An **AI Insight Feedback** record holds one thumbs-up or thumbs-down rating on an AI answer, with an optional comment and a copy of the question and the start of the answer. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing feedback survives the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `AIFB-.YYYY.-.#####`. |
| Session ID | `session_id` | Data | | Name of the chat session the answer belongs to. Plain text, not a Link, so it keeps its value if the session is deleted. Shown in the list and a standard filter. |
| Message ID | `message_id` | Data | | Identifier of the rated message inside the session. Shown in the list. |
| User | `user` | Link (User) | Yes | Who gave the rating. Shown in the list and a standard filter. |
| Rating | `rating` | Select | Yes | `Positive` or `Negative`. Title of the record (`title_field`). Standard filter. |
| Comment | `comment` | Small Text | | Free text from the user. |
| Query Text | `query_text` | Small Text | | Under the **Context** section. The question that was asked. |
| Response Snippet | `response_snippet` | Small Text | | Under the **Context** section. The beginning of the answer that was rated. |

## Naming and type

- DocType: `AI Insight Feedback`, module Nakhoda, standard.
- Naming: by naming series, `AIFB-.YYYY.-.#####`.
- Track changes: no.
- Linked DocTypes: `User` only. `session_id` is text; it corresponds to a [Dashboard Chat Session](dashboard-chat-session.md) name but is not enforced as a link.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes | | Yes | | |
| Insights User | Yes | | Yes | | |
| System Manager | Yes | Yes | Yes | Yes | Export, Report |

Nobody except a System Manager can edit or delete a record once it is saved. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller class `AIInsightFeedback` has no methods: no validation, no events and no automatic changes. In particular `user` is not defaulted to the session user, so whoever creates a record must supply it (the field is mandatory).

## Who creates the records

Nothing in the app writes this DocType, and the SPA does not call it. A search of `nakhoda/` and `frontend/src/` finds no reference. Records are created from the Desk list or by an API client that posts to the standard resource API with the create permission above.

## Related pages

- [Dashboard Chat Session](dashboard-chat-session.md)
- [Insights AI Query](insights-ai-query.md)
- [AI Insight Share](ai-insight-share.md)
- [Reference overview](README.md)
