---
title: AI Usage Log
order: 150
---

An **AI Usage Log** row records one call to an AI model made through the model router, with the model used, the user and the time. The router also counts today's rows per model to decide whether a model has reached its daily share, so this DocType doubles as the usage counter. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing data survives the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `AILOG-.YYYY.-.#####`. |
| Model | `model` | Data | Yes | The model id the router used. Shown in the list and a standard filter. |
| User | `user` | Link (User) | | Who made the request. Defaults to the session user on insert. |
| Query Hash | `query_hash` | Data | | Reserved for a hash of the question. |
| Complexity | `complexity` | Select | | `simple`, `medium` or `complex` (blank allowed). |
| Tokens Used | `tokens_used` | Int | | Token count, when recorded. |
| Processing Time (s) | `processing_time` | Float | | Precision 3, in seconds. |
| Timestamp | `timestamp` | Datetime | | When the call was made. Defaults to the insert time. |

`Query Hash`, `Complexity`, `Tokens Used` and `Processing Time` sit on the form but the router does not fill them (see below).

## Naming and type

- DocType: `AI Usage Log`, module Nakhoda, standard.
- Naming: by naming series, `AILOG-.YYYY.-.#####`.
- Track changes: no.
- Linked DocTypes: `User`.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes | | | | |
| Insights User | Yes | | | | |
| System Manager | Yes | Yes | Yes | Yes | Export, Report |

See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

`before_insert` fills two fields when they are empty: `user` with the session user and `timestamp` with the current date and time. There is no validation and no other event.

## Who creates and reads the records

The only writer in the app is `AIModelRouter._update_usage` in `nakhoda/intelligence/ai_reasoning/model_router.py`. It runs after a model call succeeds, inside `route_request`, which the `get_ai_insights` endpoint calls when the answer is not already in the cache (a cached answer writes no row). It inserts a row with `model`, `user` and `timestamp`, ignoring permissions.

The same router reads the table: today's usage of a model is `count(model = <model>, timestamp >= start of today)`, and the router compares it with that model's daily limit. If you delete rows, you lower the counted usage for the day, so do not purge the table during the day to hide usage.

`_update_usage` also passes a `response_time` value. The DocType has no such field (the field for it is `processing_time`), so that value is not stored and `processing_time` stays empty.

The on-call notes in the app's `docs/oncall.md` name this DocType, with Nakhoda Agent Run, as a place to look when diagnosing AI behaviour.

## Related pages

- [Insights AI Query](insights-ai-query.md), the audit trail of questions and answers
- [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md)
- [Reference overview](README.md)
