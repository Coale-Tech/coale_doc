---
title: AI Insight Alert
order: 100
---

An **AI Insight Alert** is a stored rule of the form "when this metric in this module is greater than (or less than, or equal to) this value, tell these people". The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing alert records survive the move, and only its module changed to Nakhoda.

> **Unverified:** nothing in the Nakhoda app evaluates these rules. A search of `nakhoda/` (Python, JavaScript, Vue, TypeScript) finds no code that reads `metric`, `condition` or `threshold_value`, sends mail to `notify_users`, or updates the three status fields, and no scheduler entry targets this DocType. The previous fork contains no such code either. Treat the DocType as a place to record alert definitions until you confirm that something outside the app acts on them.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `AIAL-.YYYY.-.#####`. |
| Alert Name | `alert_name` | Data | Yes | Title of the record (`title_field`). Shown in the list. |
| Module | `module` | Select | Yes | One of `accounts`, `selling`, `buying`, `stock`, `manufacturing`, `crm`, `hr` (blank is also an option in the list but the field is mandatory). Standard filter in the list. |
| Metric | `metric` | Data | Yes | Free text naming the measure. The field help gives the examples `outstanding_amount`, `low_stock_count`, `open_leads`. |
| Condition | `condition` | Select | Yes | `greater_than`, `less_than`, `equals`, `greater_than_or_equal`, `less_than_or_equal`. |
| Threshold Value | `threshold_value` | Float | Yes | The value the metric is compared with. |
| Enabled | `is_enabled` | Check | | Default `1`. |
| Notify via Email | `notify_via_email` | Check | | Default `1`. |
| Notify Users | `notify_users` | Small Text | | Comma-separated email addresses. |
| Last Triggered | `last_triggered` | Datetime | | Read-only. |
| Trigger Count | `trigger_count` | Int | | Read-only. Default `0`. |
| Last Measured Value | `last_value` | Float | | Read-only. |

The form has three groups: the definition (name, module, metric, condition, threshold, enabled), a **Notification** section and a **Status** section holding the three read-only fields.

## Naming and type

- DocType: `AI Insight Alert`, module Nakhoda, standard (not submittable, not a child table).
- Naming: by naming series, `AIAL-.YYYY.-.#####`.
- Track changes: no.
- Linked DocTypes: none.

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| Nakhoda Intelligence | Yes | | | |
| Insights User | Yes | | | |
| System Manager | Yes | Yes | Yes | Yes |

Only a System Manager can create or edit alerts. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller class `AIInsightAlert` has no methods: no validation, no events and no automatic changes. The read-only status fields are never written by the app.

## Who creates the records

Nothing in the app writes this DocType. Records are created by hand in the Desk list (**AI Insight Alert**) by a System Manager, or by a data import.

## Related pages

- [AI Insight Feedback](ai-insight-feedback.md)
- [Insights Financial Action](insights-financial-action.md), which has a `source_alert` field for an action raised from an alert message
- [Reference overview](README.md)
