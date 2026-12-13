---
title: AI Insight Share
order: 120
---

An **AI Insight Share** record is a share link for a chat session: it stores a token, who created it, an optional expiry, whether it is still active, and how often it was viewed. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing records survive the move, and only its module changed to Nakhoda.

> **Unverified:** nothing in the Nakhoda app generates a `share_token`, serves a page for it, checks `expires_at` or `is_active`, or increments `view_count`. A search of `nakhoda/` and `frontend/src/` finds no reference to the DocType or to those fields. The records are therefore plain data today; a link built from the token only works if something outside the app implements it.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `AISH-.YYYY.-.#####`. |
| Session ID | `session_id` | Data | Yes | Name of the shared [Dashboard Chat Session](dashboard-chat-session.md), stored as text. Shown in the list. |
| Share Token | `share_token` | Data | Yes | Unique across all records. Shown in the list. |
| Created By | `user` | Link (User) | Yes | The user who made the share. Fieldname is `user`. |
| Expires At | `expires_at` | Datetime | | Empty means no expiry is recorded. |
| Is Active | `is_active` | Check | | Default `1`. |
| View Count | `view_count` | Int | | Default `0`. Not read-only, so it can be edited by anyone with write access. |

## Naming and type

- DocType: `AI Insight Share`, module Nakhoda, standard.
- Naming: by naming series, `AISH-.YYYY.-.#####`. There is no `title_field`, so the list shows the record name.
- Track changes: no.
- Linked DocTypes: `User`. `session_id` is text and is not enforced as a link.

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| Nakhoda Intelligence | Yes | | Yes | |
| Insights User | Yes | | Yes | |
| System Manager | Yes | Yes | Yes | Yes |

Because only a System Manager has write access, an ordinary user cannot deactivate a share they created. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller class `AIInsightShare` has no methods: no validation, no events and no automatic changes. `share_token` uniqueness is enforced by the database through the `unique` property, and the standard duplicate-entry error applies if you reuse a token.

## Who creates the records

Nothing in the app writes this DocType. Records are created from the Desk list or through the standard resource API by a user holding one of the create roles above.

## Related pages

- [Dashboard Chat Session](dashboard-chat-session.md)
- [AI Insight Feedback](ai-insight-feedback.md)
- [Reference overview](README.md)
