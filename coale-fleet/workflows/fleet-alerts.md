---
title: Fleet alerts
order: 90
---

Find the alerts that need attention, acknowledge them so that your team knows someone is on it, and resolve them with a note when the cause is dealt with.

## Prerequisites

- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).
- Reminder periods set in [Fleet Settings](../getting-started/fleet-settings.md).

## Steps

### 1. Find the open alerts

Open **Fleet Management > Fleet Alert**. Each [Fleet Alert](../reference/fleet-alert.md) has a type, a severity (Critical, Warning or Info), the vehicle or driver it concerns and a status. Filter the list by **Status** = Open to see what is waiting.

![Fleet Alert list with open, acknowledged and resolved alerts of several types](../images/fleet-alerts-01-list.png)

### 2. Open the alert

In the Coale Fleet web app, open the alert at `/coale-fleet/alerts/<name>`. The page shows the message, the severity and the related vehicle or driver.

![Alert in the web app with status Open and the Acknowledge and Resolve actions](../images/fleet-alerts-02-spa-open.png)

### 3. Acknowledge it

Choose **Acknowledge**. The status changes to Acknowledged and the page records who acknowledged it and when.

![Acknowledged alert showing who acknowledged it and when](../images/fleet-alerts-03-acknowledged.png)

### 4. Resolve it

Choose **Resolve**. A **Resolve Alert** dialog opens. Enter the **Resolution Notes**, which are required, and confirm.

![Resolve Alert dialog with the required resolution notes](../images/fleet-alerts-04-resolve-dialog.png)

The alert now shows Resolved with your notes.

![Resolved alert with the resolution notes](../images/fleet-alerts-05-resolved.png)

You can also change **Status** in the Desk form and save. The Desk form has no action buttons.

## What happens in the background

- The hourly check creates Trip Overdue, Fuel Variance and Low Fuel alerts. The daily checks create Document Expiry, Document Expired and Performance Decline alerts; see [Drivers and documents](drivers-and-documents.md) and [Driver behaviour and coaching](driver-behavior-and-coaching.md).
- When an alert is created through the alert API, Fleet Manager and System Manager users receive a Notification Log and a pop-up, and so does the driver assigned to the vehicle when that driver has a user account. Alerts from the document and performance checks are saved without a notification.
- Acknowledging works only on Open alerts and shows `Alert acknowledged`. Resolving stores the notes and shows `Alert resolved`.
- The daily jobs for driver licences, certifications, vehicle insurance, maintenance due, tyre tread, tyre rotation and tyres overdue at the retreader send a Notification Log to the responsible users instead of creating a Fleet Alert.

> **Unverified:** The scheduled checks were not run on the verification site, because they scan the whole fleet. The alerts shown were created for demonstration records and then moved through the steps above.

## Verify

- The alert status is Resolved and the resolution notes are filled in.
- The alert no longer appears in the list filtered by **Status** = Open.

## Common errors

| Message | What to do |
|---|---|
| Nothing changes when you choose Acknowledge | Only Open alerts can be acknowledged. Check the status first. |

## See also

- [Fleet Alert](../reference/fleet-alert.md)
- [Drivers and documents](drivers-and-documents.md)
- [Preventive maintenance](preventive-maintenance.md)
- [Fleet Audit Log](../reference/fleet-audit-log.md)
