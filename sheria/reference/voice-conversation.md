---
title: Voice Conversation
order: 300
---

A **Voice Conversation** holds the running context of the assistant's WhatsApp dialogue with the managing partner, so a follow-up such as "and the next one?" is understood. It stores the last turns of the dialogue and closes itself after a period of silence. Each message is then logged separately in a [Voice Command Log](voice-command-log.md).

**Module:** Voice Assistant. **Kind:** standard DocType, no workflow, no child tables.

![Voice Conversation list view](../images/voice-conversation-01-list.png)

![Voice Conversation form with history](../images/voice-conversation-02-form.png)

The records shown are sandbox data written for this documentation.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Conversation ID | `conversation_id` | Data | No | Read-only, unique. A UUID generated on insert. |
| Status | `status` | Select | No | `Active` or `Closed`. Default `Active`. |
| Triggered By | `triggered_by` | Select | No | `Voice Command` (the principal wrote first), `Daily Brief` (opened after a [Daily Brief](daily-brief.md) was sent) or `On Demand`. |
| Started At | `started_at` | Datetime | No | Read-only. Set on insert. |
| Last Activity | `last_activity` | Datetime | No | Read-only. Updated on every turn; used to decide when the conversation is idle. |
| Turn Count | `turn_count` | Int | No | Read-only. Number of entries currently held in the history (never more than 20). Default 0. |
| Conversation History | `conversation_history` | JSON | No | JSON list of `{"role": ..., "content": ...}` entries, oldest first. Roles are `user` and `assistant`. |

## Naming and type

- Naming: `VC-.#####` (for example `VC-00001`).
- No linked DocTypes. Not submittable, track changes off. Cannot be created through Data Import.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |

See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- `before_insert` fills **Conversation ID**, **Started At**, **Last Activity**, **Turn Count** (0) and an empty history (`[]`) when they are blank.
- `add_turn(role, content)` appends an entry, drops the oldest entries until 20 remain (a sliding window), recalculates **Turn Count**, refreshes **Last Activity** and saves. Each incoming message adds two turns: the principal's and the assistant's reply. For a spoken command the stored user entry is a placeholder rather than a transcript, so the history is a context aid and not a record of what was said.
- `get_or_create_conversation` is called for every message from the principal:
  1. Every `Active` conversation whose **Last Activity** is older than **Conversation Timeout (minutes)** in [Sheria Settings](sheria-settings.md) (default 30; a blank or zero value also means 30) is set to `Closed`.
  2. The most recently active remaining `Active` conversation is reused and its **Last Activity** is refreshed.
  3. If there is none, a new one is created with **Triggered By** `Voice Command`.
- The lookup compares status and idle time only. No phone number is stored on the conversation: the site holds at most one active conversation at a time, which is intended because only the single **Principal Phone** can converse with the assistant.
- The history is replayed to the model as context on every new message. It is not edited when a record is closed; closed conversations are kept as a history.

## Related pages

- [Sheria Voice and WhatsApp](../workflows/sheria-voice-whatsapp.md)
- [AI and voice internals](../developer/ai-and-voice-internals.md)
- [Voice and WhatsApp setup](../administration/voice-and-whatsapp-setup.md)
- [Voice Command Log](voice-command-log.md), [Daily Brief](daily-brief.md), [Staff Instruction](staff-instruction.md)
