---
title: Fleet Alert
order: 290
---

A Fleet Alert is a notification record that something needs attention: a document about to expire, a driver whose score is falling, fuel that does not add up, an overdue trip. Alerts are created by the app, then acknowledged and resolved by your team.

![Fleet Alert form showing type, severity, message and status](../images/fleet-alert-01-form.png)

- DocType: `Fleet Alert` (module Fleet Management), standard.
- Naming: `ALERT-.YYYY.-.#####`.
- Track changes: yes.
- Linked DocTypes: [Trip](trip.md), Vehicle, [Driver](driver.md), User.

## Types, severity and status

- **Alert Type**: Fuel Variance, Speeding, Harsh Braking, Geofence Exit, Trip Overdue, Low Fuel, Idling, Document Expiry, Document Expired and Performance Decline.
- **Severity**: Critical, Warning or Info.
- **Status**: Open, Acknowledged or Resolved.

The app creates alerts of the types below. Speeding, Harsh Braking, Geofence Exit and Idling exist in the list so that you can record them manually; no scheduled job creates them.

| Type | Created by | When |
|---|---|---|
| Trip Overdue | Hourly check | An In Progress trip is past its planned end: Warning under two hours late, Critical after that |
| Fuel Variance | Hourly check and Trip completion | A recently completed trip's fuel use differs from the expected figure |
| Low Fuel | Hourly check | An Active vehicle reports a fuel level below 20; at most one alert every four hours per vehicle |
| Document Expiry | Daily document check | A [Fleet Document](driver.md#documents) on a vehicle or driver expires within the reminder period: Warning within 7 days, Info before that |
| Document Expired | Daily document check | The document has expired: Critical |
| Performance Decline | Daily performance check | A driver's score drops sharply, falls well below the fleet average, declines over several periods or loses a grade; one alert per driver every 48 hours |

Messages follow fixed patterns, for example `Document '{type}' for driver '{name}' will expire in {n} days on {date}.` and `Driver {driver} score dropped from {prev} to {cur} (drop of {n} points)`.

> **Unverified:** The scheduled checks were not run on the verification site because they scan the whole fleet. The alerts in the screenshots were created by calling the alert creation function for demonstration records.

## Who is notified

When an alert is created through the alert API, Fleet Manager and System Manager users receive a Notification Log and a real-time pop-up, and so does the driver assigned to the vehicle when that driver has a user account. Alerts created by the document and performance checks are saved without a notification.

## Acknowledging and resolving

The Desk form has no action buttons. You have three ways to move an alert on:

- In the Coale Fleet web app, open the alert (`/coale-fleet/alerts/<name>`) and choose **Acknowledge** or **Resolve**. Resolve asks for notes.
- In the Desk form, set **Status** to Acknowledged or Resolved and save. When the status is Acknowledged, **Acknowledged By** and **Acknowledged On** are filled in on save.
- Call the whitelisted methods `acknowledge_alert` and `resolve_alert` on the document. `acknowledge_alert` works only on Open alerts and shows `Alert acknowledged`; `resolve_alert` stores the notes and shows `Alert resolved`.

![Fleet Alert list filtered to demonstration alerts](../images/fleet-alert-02-list.png)

## Other reminders that are not Fleet Alerts

The daily jobs for driver licences, certifications, vehicle insurance, maintenance due, tyre tread, tyre rotation and tyres overdue at the retreader send a Notification Log to the responsible users and do not create a Fleet Alert. See [Fleet alerts](../workflows/fleet-alerts.md).

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Alert Type | `alert_type` | Select | Yes | Kind of alert. Options: `Fuel Variance`, `Speeding`, `Harsh Braking`, `Geofence Exit`, `Trip Overdue`, `Low Fuel`, `Idling`, `Document Expiry`, `Document Expired`, `Performance Decline`. Shown in list view. |
| Severity | `severity` | Select | Yes | Critical, Warning or Info. Options: `Critical`, `Warning`, `Info`. Shown in list view. |
| Reference DocType | `reference_doctype` | Data |  | DocType of the record that caused the alert. Read-only. |
| Reference Name | `reference_name` | Data |  | Name of that record. Read-only. |
| Trip | `trip` | Link |  | Trip concerned. Links to [Trip](trip.md). |
| Vehicle | `vehicle` | Link |  | Vehicle concerned. Links to Vehicle. Shown in list view. |
| Driver | `driver` | Link |  | Driver concerned. Links to [Driver](driver.md). |
| Message | `message` | Text | Yes | Text of the alert. |
| Timestamp | `timestamp` | Datetime | Yes | When the alert was raised. Default `Now`. |
| Status | `status` | Select |  | Open, Acknowledged or Resolved. Options: `Open`, `Acknowledged`, `Resolved`. Default `Open`. Shown in list view. |
| Acknowledged By | `acknowledged_by` | Link |  | User who acknowledged. Links to User. Read-only. |
| Acknowledged On | `acknowledged_on` | Datetime |  | When acknowledged. Read-only. |
| Resolution Notes | `resolution_notes` | Text |  | What was done to resolve it. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  |  | Yes |

## See also

- [Driver](driver.md), [Fleet Document Type](fleet-document-type.md) and [Driver Behavior Log](driver-behavior-log.md)
- [Fleet Settings](../getting-started/fleet-settings.md) for reminder periods
- [Fleet alerts workflow](../workflows/fleet-alerts.md)
