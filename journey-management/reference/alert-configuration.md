---
title: Alert Configuration
order: 40
---

An **Alert Configuration** describes how one type of alert (geofence breach, missed check-in, SOS, incident, schedule deviation) should be raised: channels, priority, escalation and conditions. Records are managed in the Desk; see the behaviour section for exactly which fields the code reads today.

## Screenshots

![Alert Configuration form](../images/alert-configuration-01-form.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Alert Name | `alert_name` | Data | Yes | Unique. Shown in list view. |
| Alert Type | `alert_type` | Select | Yes | Options: Geofence Breach, Missed Check-in, SOS Activated, Incident Reported, Schedule Deviation. Shown in list view. |
| Is Enabled | `is_enabled` | Check | No | Default: `1`. |
| Priority | `priority` | Select | No | Options: Low, Medium, High, Critical. Default: `High`. Shown in list view. |

### Notification Settings

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Send Email | `send_email` | Check | No | Default: `1`. |
| Send SMS | `send_sms` | Check | No | Default: `0`. |
| Send Push | `send_push` | Check | No | Default: `0`. |
| Email Template | `email_template` | Link | No | Link to Email Template. |
| Escalation Minutes | `escalation_minutes` | Int | No | Minutes before escalation. Default: `30`. |
| Escalate to Role | `escalate_to_role` | Link | No | Link to Role. |

### Conditions

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Applies to Risk Rating | `applies_to_risk_rating` | Select | No | Options: All, Low, Moderate, Medium, High, Extreme. Default: `All`. |
| Custom Condition | `custom_condition` | Code | No | Optional Python expression. Language: Python. |

## Naming and document type

Autoname `field:alert_name` (unique). Not submittable. Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | Yes | Yes | Yes | - | - | - | Yes | Yes | Yes | - | - |
| Journey Security Officer | 0 | Yes | Yes | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Validation.** When `send_sms` is ticked, `validate` requires the SMS Gateway URL in *SMS Settings*: `SMS Gateway URL is not configured in SMS Settings. Please configure SMS Settings before enabling SMS notifications.`
- **Where it is read.** The only code that reads this DocType is `tracking._get_grace_period_minutes`, which looks for the enabled `Missed Check-in` record and selects `grace_period_minutes` and `escalation_delay_minutes`. **Those two columns do not exist in the DocType** (the fields are `escalation_minutes` and no grace field), so on the sandbox the query fails with `OperationalError 1054 Unknown column 'grace_period_minutes'`; see [Troubleshooting](../administration/troubleshooting.md). The other fields (channels, priority, escalation role, conditions) are stored but not evaluated by any code path.

## Related pages

- [Reference index](./README.md)
- [Overdue check-in escalation and SOS](../workflows/overdue-check-in-escalation-and-sos.md)
- [Notifications](../administration/notifications.md)
