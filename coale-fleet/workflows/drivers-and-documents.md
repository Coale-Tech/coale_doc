---
title: Drivers and documents
order: 60
---

Register a driver, record the licence, certifications and compliance documents, and let the daily expiry check keep each document's status current and raise alerts before anything lapses.

## Prerequisites

- The document types you track exist as [Fleet Document Types](../reference/fleet-document-type.md), for example Driver's License, PSV License and Medical Certificate.
- Optional: an Employee record to link to the driver.
- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Register the driver

Open **Driver > Driver** and add a new [Driver](../reference/driver.md). Enter the name, the date of birth, the cell number and the licence details: **License Number**, **License Class** and **License Expiry Date** are required.

![New Driver form with name, cell number and licence details entered](../images/drivers-and-documents-01-new-driver.png)

Save. The driver is named `DRV-<year>-<number>` and starts Active.

![Saved driver with details and licence information](../images/drivers-and-documents-02-driver-documents-a.png)

### 2. Record certifications

Open the **Certifications** section and add a row per certificate with the issuing authority, the issue date and the expiry date. Attach the certificate in **Certificate Document**.

![Certifications table with two certificates and their expiry dates](../images/drivers-and-documents-05-certifications.png)

### 3. Record compliance documents

Open the **Documents** section. Each row is a Fleet Document: choose the **Document Type**, enter the **Document Number**, the **Issue Date** and the **Expiry Date**, and attach a copy. The **Status** column is Valid, Expiring Soon or Expired.

![Documents table with an expiring medical certificate, an expired PSV licence and a valid certificate](../images/drivers-and-documents-06-documents.png)

### 4. Maintain the document types

Document types define what you track. Each has a category, such as Driver Compliance, Vehicle Compliance, Insurance or Certification, and a default reminder period.

![Fleet Document Type list showing eight types and their categories](../images/drivers-and-documents-03-document-types.png)

### 5. Follow the alerts

The daily check creates a [Fleet Alert](../reference/fleet-alert.md) for each document that is close to expiry or has expired.

![Document alerts for a driver and a vehicle in Open, Acknowledged and Resolved states](../images/drivers-and-documents-04-document-alerts.png)

Acknowledge and resolve alerts as described in [Fleet alerts](fleet-alerts.md).

## What happens in the background

- The daily job reads the documents of every vehicle and driver. A document is **Expired** when its expiry date has passed, **Expiring Soon** when it is within its **Renewal Reminder Days** (30 when the row has no value) and **Valid** otherwise. The status is updated on the row.
- An alert is created for each Expiring Soon or Expired document: type **Document Expiry** or **Document Expired**, severity Critical when expired, Warning at seven days or fewer and Info otherwise, status Open.
- A document gets at most one alert per day and then one every seven days while it stays in the same condition.
- Alerts are linked to the driver or vehicle, and Fleet Managers can see them in the alert list.
- Drivers whose licence expiry date has passed cannot be saved until the date is corrected; see the common errors below.

> **Unverified:** The daily check was not run on the verification site, because it also processes the live documents of the whole fleet. The statuses and alerts shown above were created directly for the demonstration records.

## Verify

- The **Status** of each document row matches its expiry date.
- The alert list, filtered by the driver, shows the expected alerts.
- The licence expiry date is in the future.

## Common errors

| Message | What to do |
|---|---|
| `Driver license has expired on {0}` | Enter the renewed licence expiry date before saving. |

## See also

- [Driver](../reference/driver.md) and [Fleet Document Type](../reference/fleet-document-type.md)
- [Fleet alerts](fleet-alerts.md)
- [Driver behaviour and coaching](driver-behavior-and-coaching.md)
