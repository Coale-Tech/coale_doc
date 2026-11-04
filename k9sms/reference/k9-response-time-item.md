---
title: K9 Response Time Item
order: 240
---

Child table of [K9 Training Log](k9-training-log.md): one row per trial with response time in seconds and result.

**Module:** K9 Training. **Kind:** child table.

![K9 Response Time Item response times](../images/k9-training-log-03-response-times.png)

## Naming

Child table. Rows are named automatically by Frappe and are only reachable through the parent document.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Trial #** | `trial_number` | Int | v |  |  | List view. |
| **Response Time (sec)** | `response_time_seconds` | Float | v |  |  | List view. |
| **Result** | `result` | Select |  |  | `Success`, `Fail`, `False Alert` | List view. |
| **Notes** | `notes` | Data |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend |
|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v |

Used as a child table in: [K9 Training Log](k9-training-log.md).

## Behaviour

- No controller logic. The parent counts rows whose `result` is `Success`.

## Related pages

- [K9 Training Log](k9-training-log.md)
- [Reference index](README.md)
