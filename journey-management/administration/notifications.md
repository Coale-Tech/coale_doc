---
title: Notifications
order: 20
---

Journey Management raises alerts through four channels: e-mail, SMS, push (Firebase) and Desk records (Comments, ToDos, Error Log entries, Incident Reports). This page lists every event that sends something, which channel carries it, who receives it, what has to be configured, and what is **not** wired up, which is a lot. Read the "What is not connected" section before you rely on any alert.

## Summary

| Event | Trigger | E-mail | SMS | Push | Desk record |
|---|---|---|---|---|---|
| **SOS** | `sos_alert` API (portal SOS button) | Yes, to TRM Manager and Security Officer users | Yes, twice (two code paths, see below) | No | Incident Report (SEV 1), Error Log `SOS ALERT: <journey>` |
| **Geofence breach** | `checkin` API finds a breach (on **every** check-in while the traveller stays in breach) | No | Yes | No | Comment on the Journey Plan, Error Log `Geofence Breach: <zone> (<entry/exit>)` |
| **Missed check-in** | `check_overdue_checkins` job | Yes | Yes | No | None |
| **Journey completed** | Journey Plan `on_update` | No | No | No | ToDo, Comment, Corrective Action Item |
| **Threat alert from provider** | Webhook `receive_threat_alert` | No | No | No | Comments on Destination Risk Profiles and journeys, Error Log |
| **Journey ending soon** | `check_expiring_journeys` job | No | No | No | Comment (job currently fails) |

Recipients are always found the same way: every `User` with a **Has Role** row for the role. The code does **not** check that the user is enabled, so disabled users with the role are still addressed. SMS needs `User.mobile_no`.

## E-mail

Sent with `frappe.sendmail(..., now=True)`, so each message is delivered immediately instead of through the Email Queue; **Email Domain / Email Account** must be set up on the site (Desk → Email Account, default outgoing). A site with `"mute_emails": 1` in `site_config.json` has e-mail suppressed by Frappe (`frappe.are_emails_muted()`); the sandbox is configured that way, so no SOS or missed-check-in e-mail leaves it.

| Subject | Sent by | Body |
|---|---|---|
| `SOS ALERT — Journey Plan <name>` | `sos_alert` | "An SOS alert has been triggered for Journey Plan: <name>.", then Location (lat, lon), Incident Report name, and the traveller's message if given. |
| `Missed Check-in Reminder: <name> (<n> min overdue)` | `check_overdue_checkins` | "Journey Plan <name> (Customer: <customer>) has missed its scheduled check-in. Overdue by: <n> minutes." |
| `ESCALATION — Missed Check-in: <name> (<n> min overdue)` | `check_overdue_checkins` | Same text prefixed with `ESCALATION: `. |

Recipient roles: **TRM Manager** and **Security Officer** (the exact role names in the code, `api/tracking.py`). The role the DocType permissions use for field staff is **Journey Security Officer**; users who only have *Journey Security Officer* receive **no** SOS or missed-check-in e-mail or SMS. Give field staff the *Security Officer* role as well, or change the code. See [Roles and permissions](../getting-started/roles-and-permissions.md). A failed delivery to one user logs `SOS notification failed for <user>` or `Missed check-in notification failed for <user>` in the Error Log and the loop continues.

## SMS

Two independent SMS modules exist.

**1. `api/notifications.py`** (used for SOS, geofence breach and missed check-in). It calls Frappe's own SMS sender, so it needs **SMS Settings** (Desk → SMS Settings): at least the **SMS Gateway URL**, the message and receiver parameter names and any static parameters your provider requires. The module's header documents a Twilio setup (URL `https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Messages.json`, Message Parameter `Body`, Receiver Parameter `To`, static parameters `From=+<sender number>`, `Username=<account sid>`, `Password=<auth token>`). If the gateway URL is empty it writes an Error Log titled `SMS Alert Skipped — SMS Gateway Not Configured` (recipients and message in the body) and returns without sending. Users with the role but no `mobile_no` are dropped from the list and reported only in the function's return value, which the callers ignore. Messages:

| Event | Text |
|---|---|
| SOS | `SOS ALERT! Journey: <name>. Location: <lat 4dp>,<lon 4dp>. Incident: <IR name>.` plus ` Msg: <first 50 characters of the message>` |
| Geofence | `Geofence ENTRY|EXIT: Journey <name> entered|exited zone <zone>. Location: <lat 4dp>,<lon 4dp>.` |
| Missed check-in | `[ESCALATION: ]Missed check-in! Journey <name> (<customer>) is <n> min overdue.` |

**2. `utils/sms_utils.py`** (used only by the SOS path, after the first one). It builds the message from a template, sends it with `send_sms`, and writes one **Communication** per recipient (type *Automated Message*, medium *SMS*, subject `JourneyGuard Alert: sos_alert`) as an audit trail. The SOS text is `URGENT - JourneyGuard SOS: <session user> activated SOS on journey <name>. Location: <lat>, <lon>. Respond immediately.`. Because both modules run on every SOS, **a recipient with a mobile number receives two SMS per SOS**. If the gateway is not configured, this module writes an Error Log with title `SMS Gateway not configured` and body `SMS Alert Failed` (the arguments are given in the order message, title; Frappe's single-line detection makes the first one the title). With no gateway, one SOS therefore writes two Error Log entries, one from each module. Templates for `check_in_reminder`, `geofence_breach`, `incident_reported` and `escalation` exist in the file but nothing calls them; the geofence and missed-check-in SMS use the texts of the first module.

SMS delivery failures: Error Log titles `SMS Send Failed`, `SOS SMS Failed`, `SOS SMS (sms_utils) Failed`, `Geofence SMS Failed`, `Missed Check-in SMS Failed` (each with the traceback).

## Push (Firebase Cloud Messaging)

Configured in the single DocType [Push Notification Settings](../reference/push-notification-settings.md): **Enable Push Notifications**, **Firebase Project ID**, **Firebase Server Key** (Password field), **Firebase Sender ID**, and five checkboxes (check-in reminder, SOS, geofence breach, incident, journey status change). `after_install` creates the record with push **disabled**. Devices register through the `register_device_token` API (see [Portal API](./portal-api.md#register_device_token-and-unregister_device_token)) into [Device Token](../reference/device-token.md) records.

The sending code is in `utils/push_utils.py`: `send_push_notification(users, title, body, data)` posts to `https://fcm.googleapis.com/fcm/send` with the header `Authorization: key=<server key>` and the active device tokens of the users (timeout 10 seconds), and `send_alert_push(alert_type, journey_plan)` picks the title and text for `checkin_reminder`, `sos_alert`, `geofence_breach`, `incident` or `status_change`, checks the matching checkbox and addresses users with **TRM Manager** or **Journey Security Officer**. Failure messages: Error Log `FCM server key not configured` (body `Push Notification Failed`), `FCM Push Failed` (HTTP status and body when the response is not 200) and `FCM Push Error` (exception text).

> **Not connected:** no code in the app calls `send_alert_push` or `send_push_notification`, and the Vue portal never calls `register_device_token`. Enabling push and ticking the checkboxes therefore sends nothing today. > **Unverified:** the endpoint and `key=` authentication are the legacy FCM HTTP API; whether your Firebase project still accepts it was not tested.

## Alert Configuration

[Alert Configuration](../reference/alert-configuration.md) holds per-alert-type options (enabled, priority, e-mail/SMS/push flags, escalation minutes, escalation role, risk rating, custom condition). The only place the code reads it is `check_overdue_checkins`, for two fields (`grace_period_minutes`, `escalation_delay_minutes`) that do not exist on the DocType, which makes that job fail (see [Scheduled jobs](./scheduled-jobs.md#check_overdue_checkins-every-15-minutes)). **SOS, geofence and e-mail/SMS routing do not consult Alert Configuration at all**: the *Send Email / Send SMS / Send Push* checkboxes and *Is Enabled* have no effect on what is sent.

## Inbound: provider webhook

External risk-intelligence providers can push threat alerts to

```
POST /api/method/journey_management.api.webhook.receive_threat_alert
```

The method is `allow_guest=True` because the caller is a provider, not a logged-in user; security rests on the signature.

1. Set a secret in the site's `site_config.json`: `"webhook_secret": "<long random string>"`. **If it is missing, every call is rejected** and the Error Log gets `Webhook Security Configuration Missing`.
2. The provider sends the header `X-Webhook-Signature` set to the lower-case hex HMAC-SHA256 of the **raw request body** with the secret as key. A missing or wrong signature raises `Invalid webhook signature` (HTTP 401).
3. Body (JSON): required `provider`, `event_type` (`new_alert`, `update_alert` or `cancel_alert`), `country_code`, `alert_type`, `severity`, `title`; optional `city`, `description`, `reference_id`, `issued_date`, `expiry_date`. Errors: `No JSON data received`, `Missing required field: <field>`, `Unknown event type: <value>` (HTTP 417).
4. `new_alert` and `update_alert` do the same: add an Info Comment "Threat Alert (<severity>): <title>" to every Destination Risk Profile whose `country` equals `country_code`; add a Comment "THREAT ALERT (<severity>): <title> - Affects destination <country_code>" to every submitted Journey Plan with a Journey Destination row for that country and `status` Approved or In Progress; write an Error Log `Threat Alert: <title>` as an audit record. `cancel_alert` only writes the Error Log `Threat Alert Cancelled: <title>`. The response is `{"status": "ok", "message": "Processed <event_type>"}`.

The comparison is a literal match against the **Country** link value, which is the country's name (for example `Kenya`), not an ISO code. The `"IQ"` shown in the code's docstring will not match a profile whose country is `Iraq`. `city` is accepted but not used for matching.

## Journey completion records

When `journey_status` becomes Completed, a ToDo, a Comment and Corrective Action Items are created (no message is sent). Details in [Scheduled jobs](./scheduled-jobs.md#journey-plan-document-events). Assignees are not notified by e-mail by this code; Frappe's own ToDo assignment notification applies if it is enabled on the site.

## What is not connected

- Alert Configuration (except the failing grace lookup), push notifications and the SMS templates other than `sos_alert` are unused.
- Incident creation by hand does not notify anyone: only the SOS API sends messages for an incident. On [Geofence Zone](../reference/geofence-zone.md), `alert_on_entry` and `alert_on_exit` are loaded by the `checkin` API but not used: `check_geofence_breach` reports a breach for every active zone regardless, and `alert_recipients` is never read. Every breach goes to the same two roles.
- The portal has no notification inbox. Travellers receive nothing.
- Missed check-in alerts are not sent at all today (see Scheduled jobs).

## Related

[Scheduled jobs](./scheduled-jobs.md) · [Portal API](./portal-api.md) · [Logs and error messages](./logs-and-error-messages.md) · [Overdue and SOS workflow](../workflows/overdue-check-in-escalation-and-sos.md)
