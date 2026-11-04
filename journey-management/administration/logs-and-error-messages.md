---
title: Logs and Error Messages
order: 40
---

Journey Management has no log DocType of its own. It records what it does in standard Frappe places. This page says where to look, lists every Error Log title the app can write, and lists the messages a user can see in the Desk and the portal.

## Where to look

| Place | What lands there | How to open |
|---|---|---|
| **Error Log** | Every caught failure of the app, and also deliberate audit records: SOS, geofence breaches and inbound threat alerts are written as Error Log rows because the app has no alert log of its own. The *Method* column holds the title the app gave the entry. | Desk → Error Log, or filter *Method* by the journey name, zone name or the title text below |
| **Scheduled Job Log** | Result of the two daily jobs, Complete or Failed, with the traceback in *Details*. **No entries for the 15-minute `check_overdue_checkins` job** (its *Create Log* is off). | Desk → Scheduled Job Log (filter *Scheduled Job Type* by `journey_management`) |
| **Comments on the Journey Plan** | Geofence breach lines, threat alerts, "Journey completed. Post-journey review scheduled.", the daily "Journey ending soon" line | Journey Plan form → timeline |
| **Comments on Destination Risk Profile** | Threat alerts received through the webhook | Destination Risk Profile form → timeline |
| **Communication** | One row per SMS sent by the template SMS module (subject `JourneyGuard Alert: sos_alert`) | Desk → Communication, filter *Communication Medium* SMS |
| **Email Queue** | Not used: the app sends with `now=True`. A failed immediate send shows only in the Error Log. | |
| **Incident Report** | Each SOS creates one (SEV 1, status Open) | Desk → Incident Report |
| **ToDo** | Post-journey review tasks | Desk → ToDo, reference type Journey Plan |
| **Bench logs** | `logs/scheduler.log` (scheduler decisions), `logs/worker.log` (queue execution), `logs/web.error.log`. On the sandbox the scheduler log holds repeated lines `Skipped queueing journey_management.api.tracking.check_overdue_checkins because it was found in queue for <site>`; the scheduler is skipping a run because the previous one was still queued, which is not an error in the app. | On the server |

The app's own `frappe.logger()` lines (for example the sync summary "Risk Intelligence Sync: N updated, M errors out of K profiles") are written at INFO level and are discarded at Frappe's default level (`ERROR`, or `WARNING` on a developer server); raise the level with `frappe.utils.logger.set_log_level("INFO")` in a console session when you need them.

## Error Log titles written by the app

| Title (Error Log *Method*) | Written by | Meaning |
|---|---|---|
| `SOS ALERT: <journey>` | `sos_alert` | Audit record of an SOS; body names the Incident Report |
| `Geofence Breach: <zone> (entry|exit)` | `checkin` | Audit record of a breach; body has journey, zone, distance and location |
| `Geofence SMS Failed` | `checkin` | SMS sending raised; traceback in the body |
| `SOS notification failed for <user>` | `sos_alert` | E-mail to one recipient failed |
| `SOS SMS Failed` | `sos_alert` | First SMS module raised |
| `SOS SMS (sms_utils) Failed` | `sos_alert` | Template SMS module raised |
| `Missed check-in notification failed for <user>` | `_notify_missed_checkin` | E-mail to one recipient failed |
| `Missed Check-in SMS Failed` | `_notify_missed_checkin` | SMS raised |
| `SMS Alert Skipped — SMS Gateway Not Configured` | `api/notifications.py` | **SMS Settings** has no gateway URL; recipients and message are in the body |
| `SMS Send Failed` | `api/notifications.py` | The Frappe SMS sender raised; traceback in the body |
| `SMS Gateway not configured` (body `SMS Alert Failed`) | `utils/sms_utils.py` | Same cause, second module |
| `FCM server key not configured` (body `Push Notification Failed`) | `push_utils.py` | Push enabled but no server key |
| `FCM Push Failed` | `push_utils.py` | Firebase replied with a status other than 200; body has status and response |
| `FCM Push Error` / `Device Token Update Error` | `push_utils.py` | Exception while posting or while updating `last_used` |
| `Risk Sync Failed: <Destination Risk Profile>` | `sync_risk_intelligence` | One profile failed to update; body is the exception text |
| `Threat Alert: <title>` / `Threat Alert Cancelled: <title>` | webhook | Audit record of a provider alert |
| `Webhook Security Configuration Missing` | webhook | `webhook_secret` is not set in site config |

Because `get_journey_tracking` reads Error Log rows whose title contains the journey name to fill the Command Center *Active Alerts* panel, the audit rows above are the app's alert list (see [Portal and API reference](./portal-api.md#get_journey_tracking)).

## Messages in the Desk

Validation messages thrown by the DocType controllers (all verified in the source):

| Where | Message |
|---|---|
| [Travel Policy](../reference/travel-policy.md) | `Destination Risk Weight and Traveler Risk Weight must sum to 1.0` · `All risk threshold fields are required` · `Risk thresholds must be in ascending order: Low < Moderate < Medium < High` |
| [Incident Report](../reference/incident-report.md) | `Resolution Details are required when status is <Resolved or Closed>.` · on submit: `Incident Report can only be submitted when status is Resolved or Closed.` (cancelling resets the status to Open) |
| [Geofence Zone](../reference/geofence-zone.md) | `Radius (km) must be greater than 0.` · `Center Latitude must be between -90 and 90.` · `Center Longitude must be between -180 and 180.` |
| [Destination Risk Profile](../reference/destination-risk-profile.md) | `<field label> must be between 1 and 10` (any non-zero sub-score outside 1 to 10) |
| [Alert Configuration](../reference/alert-configuration.md) | With *Send SMS* ticked and no SMS gateway: `SMS Gateway URL is not configured in SMS Settings. Please configure SMS Settings before enabling SMS notifications.` |
| [Push Notification Settings](../reference/push-notification-settings.md) | When enabled: `Firebase Project ID is required when push notifications are enabled.` · `Firebase Server Key is required when push notifications are enabled.` |
| [Device Token](../reference/device-token.md) | `Token cannot be empty` · `Token appears to be invalid (too short)` (under 20 characters) · `User is required` · `Cannot register tokens for Guest user` |
| [Traveler Profile](../reference/traveler-profile.md) | Orange notice `Passport for <full name> has expired on <date>` (title *Expired Passport*); saving is not blocked |
| [Journey Plan](../reference/journey-plan.md) | On submit, blue notice `Risk Assessment <name> created automatically. Overall rating: <rating>` (title *Risk Assessment*) |

Workflow transition buttons and the standard Frappe errors (mandatory field missing, link not found, permission denied) are not listed here; the workflow tables are in [Workflows](../workflows/risk-tiered-approval.md) and [Data and fixtures](./data-and-fixtures.md#workflows).

Errors on the Command Center page appear as the standard **Server Error** dialog with `Possible source of error: journey_management (app)`; see the known issue in [Troubleshooting](./troubleshooting.md#known-issues-verified-on-the-sandbox).

## Messages in the portal

| Text | Page | Cause |
|---|---|---|
| `No journeys found` / `Your journeys will appear here` | My Journeys | Empty list, **or** the list request failed (see Troubleshooting) |
| `Failed to load journey details.` | Journey Detail | `get_journey_tracking` returned an error |
| `Check-in failed. Please try again.` or the server message | Check In | Any failure of `checkin` (for example `Check-in is only allowed for journeys with status 'In-Progress'. Current status: <status>.`) |
| `Location permission denied. Please enable GPS access.` · `Location unavailable. Please check your GPS settings.` · `Location request timed out. Please try again.` · `GPS is not available on this device.` · `Could not determine your location.` | Check In | Browser geolocation errors (codes 1, 2, 3, no API, other) |
| `You are outside the expected geofence zone.` (default text) with the checkpoint and distance | Check In | A breach returned by `checkin` |
| `Failed to send SOS. Please try again.` or the server message | SOS | Any failure of `sos_alert` (for non-Administrator users: `module 'frappe' has no attribute 'has_role'`) |
| `Failed to load contacts. Showing cached data if available.` | Emergency Contacts | List request failed |
| `Failed to load briefings. Please try again.` | Briefings | The list request failed (in the code; the sandbox screenshot of this page nevertheless shows the next line, cause not established) |
| `No briefings assigned` / `You will see briefings here when assigned to a journey.` | Briefings | Empty list |
| `Failed to load profile. Please try again.` | Profile | List request failed |
| `Profile updated successfully.` | Profile | Saved |

## Related

[Scheduled jobs](./scheduled-jobs.md) · [Notifications](./notifications.md) · [Troubleshooting](./troubleshooting.md)
