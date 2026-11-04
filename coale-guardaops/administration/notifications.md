---
title: Notifications
order: 20
---

This page lists every message Coale GuardaOps sends or tries to send, through which channel, who receives it, and what must be configured. Read it before promising a client "instant alerts": only some channels are live.

## Channel status at a glance

| Channel | Used for | Status in the source |
|---|---|---|
| **E-mail** | Occurrence notice to the client's site contacts | Live, needs an outgoing Email Account |
| **SMS (server)** | SOS text to the first site contact | Live only if SMS Settings is configured and the guard has a deployment today |
| **SMS (phone)** | SOS text sent from the guard's phone | Code exists in the Android app but is never called |
| **Realtime (Socket.IO)** | `sos_alert`, `no_show_alert`, `coverage_gap` | Published by the server; no listener in the web or Android code |
| **Push (Firebase)** | Any | Not delivered: the server method only logs, the Android Firebase service is commented out |
| **Desk message** | Material Request created for a new employee's kit | Live (a message in the browser, no mail) |

## E-mail: occurrence notice to the client

Sent when an [Occurrence](../reference/occurrence.md) is **created** (`after_insert`), never on later edits.

1. The controller loads the Occurrence's [Client Site](../reference/client-site.md) and reads **Client Notification Level**.
2. It decides whether to notify:

| Client Notification Level | Notified when severity is |
|---|---|
| `All` | any |
| `High and Critical` | `High` or `Critical` |
| `Critical Only` | `Critical` |
| `None` or empty | never |

3. Recipients are the rows of the site's **Site Contacts** table that have **Receives Notifications** ticked **and** an e-mail address. If there are none, nothing is sent.
4. A message is queued with `frappe.sendmail`:
   - Subject: `[<severity>] Occurrence at <site name>: <category>`
   - Body: an HTML paragraph naming the site, then category, severity and the Occurrence description.
   - It is linked to the Occurrence (reference doctype and name).
5. On success the Occurrence's **Client Notified** box is set. On failure the exception goes to the Error Log with the title `Occurrence notification failed for <occurrence name>` and the Occurrence is still saved.

Notes:

- Mail goes through the Frappe **Email Queue** and needs a default outgoing **Email Account**. With none configured, the queue entry fails and Client Notified stays empty. On the documentation sandbox e-mail sending is muted, so no mail leaves the system.
- The description is sent in the language it was typed in; the translated companion fields are not used here.
- An **SOS** creates an Occurrence of category `Security`, severity `Critical`, so a site set to anything but `None` e-mails its contacts about every SOS.
- Occurrences created through the mobile or sync API follow the same path.

## SMS: SOS text from the server

When a guard sends an SOS (`coale_guardaops.api.mobile.send_sos`) the server, after creating the Occurrence and publishing the realtime event, calls `_send_sos_sms`:

1. It picks **one** Site Contact row of the guard's site (`limit 1`, no ordering stated) and requires that row to have a **Phone**. If it has none, nothing is sent.
2. The text is `SOS ALERT: <employee name> at <site>. GPS: <lat>,<lng>. <message or "Emergency assistance requested.">`.
3. It calls Frappe's `send_sms` from **SMS Settings** (`frappe.core.doctype.sms_settings`), so a working SMS gateway must be configured there.
4. Errors are caught and logged in the Error Log as `SOS SMS send failed` (gateway error) or `SOS SMS fallback failed` (anything else). The SOS itself still succeeds.

Limits to be aware of:

- The "site" is the site of the guard's deployment today in status `Scheduled` or `Checked-In`. With no such deployment the site name is the text `Unknown`; the Occurrence is attached to the first Active site of the company, but the SMS lookup uses `Unknown`, finds no contact, and **no SMS is sent**.
- Only the first returned contact is messaged, whether or not **Receives Notifications** is ticked and whatever the contact's role.
- Nothing is sent to ops managers or supervisors: they are not contacts of the site unless you list them in Site Contacts.

## SMS: from the guard's phone (not wired)

The Android app declares the `SEND_SMS` permission and contains `SmsFallbackModule.sendSosSms`, designed to text the ops manager from the phone when there is no data connection. Nothing in the app calls it. When a phone has no connectivity the SOS action is not queued either (the offline queue has no writers, see [Mobile app administration](mobile-app-administration.md)). Do not rely on offline SOS.

## Realtime events

The server publishes three events with `frappe.publish_realtime(..., after_commit=True)`, which are delivered through the Frappe Socket.IO server to **all** connected browser sessions of the site (no `user` or `room` argument is passed):

| Event | Published by | Payload |
|---|---|---|
| `sos_alert` | `send_sos` | `employee` (name), `site`, `latitude`, `longitude`, `occurrence` |
| `no_show_alert` | `detect_no_shows` | `employee`, `site`, `post` |
| `coverage_gap` | `compute_daily_coverage` | `site`, `post`, `required`, `deployed`, `gap` |

The Vue app and the Desk client script in this repository do not subscribe to them (no `frappe.realtime.on` for these names was found), so the events are available to custom clients only. The Android app defines a notification channel `sos_alerts` but has no Socket.IO client. See [Extending](../developer/extending.md) to subscribe from Desk.

## Push notifications

- A device registers its Firebase token with `coale_guardaops.api.device.register_device`; it is stored in **FCM Token** on the [Mobile Device](../reference/mobile-device.md).
- `coale_guardaops.api.device.send_push_notification(recipients, title, body, data)` looks up devices with a token and only writes an info line to the server log (`Push notification: title=..., body=..., recipients=<n>`). The source says `TODO: Phase 3 - actual FCM HTTP call via Firebase Admin SDK`. It returns `{"status": "ok", "sent_to": <count of devices with a token>}`, which is a **count of candidate devices, not delivered messages**.
- In the Android project the Firebase dependency and `google-services.json` are not enabled and the Firebase messaging service class is commented out; the file lists the steps to enable it.

No server code calls `send_push_notification`; it is available only to API callers.

## Desk message: guard kit Material Request

Saving an **Active** Employee (`Employee.on_update`) can show the message `Material Request <name> created for guard kit provisioning`. See [Troubleshooting](troubleshooting.md#known-issues) for the condition and the current failure.

## What does not notify anyone

- Auto-assignment of a High or Critical Occurrence to an ops manager (it only sets **Assigned To** and status `Assigned`).
- Escalation, whether automatic or manual.
- Marking an action item Overdue.
- Standby assignment, replacement approval, No-Show detection (other than the realtime event above).

## Related

- [Scheduled jobs](scheduled-jobs.md), [Logs and error messages](logs-and-errors.md)
- [Client Site](../reference/client-site.md) (notification level and site contacts)
