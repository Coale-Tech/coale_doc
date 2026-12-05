---
title: Transport Vehicle
order: 135
---

A **Transport Vehicle** is one school bus, van or coaster identified by its number plate. The record holds the vehicle's capacity and status, its insurance and NTSA inspection details, the driver and the routes it normally serves. The weekly vehicle compliance job reads the two expiry dates and reports vehicles whose papers are about to lapse. The process is described in [Transport](../workflows/transport.md).

![Transport Vehicle form with the compliance and assignment sections](../images/transport-vehicle-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Vehicle Registration (Number Plate) | `vehicle_registration` | Data | Yes | Unique. It becomes the name of the record (for example `KDA 214B`) and is shown in the list. |
| Vehicle Type | `vehicle_type` | Select | Yes | `School Bus`, `Van`, `Matatu`, `Coaster`, `Minibus` or `Other`. Shown in the list. |
| Vehicle Status | `vehicle_status` | Select | Yes | `Active`, `Maintenance`, `Retired` or `Sold`. Shown in the list. Only **Active** vehicles are examined by the compliance job. |
| Seating Capacity | `seating_capacity` | Int | Yes | Number of passenger seats. Informational: subscriptions are not counted against it. |
| GPS Tracking Enabled | `gps_tracking_enabled` | Check | | Default off. Informational. |
| SACCO Association | `sacco_association` | Data | | The operator or SACCO that owns the vehicle. |
| Insurance Provider | `insurance_provider` | Data | | Compliance & Documentation section. |
| Insurance Policy Number | `insurance_policy_number` | Data | | |
| Insurance Expiry Date | `insurance_expiry` | Date | | Read by the compliance job. |
| Insurance Certificate | `insurance_certificate` | Attach | | Scan or photo of the certificate. |
| NTSA Inspection Certificate | `inspection_certificate` | Attach | | Scan or photo of the certificate. |
| Last NTSA Inspection | `ntsa_inspection_date` | Date | | Date of the latest inspection. |
| NTSA Inspection Expiry | `ntsa_inspection_expiry` | Date | | Read by the compliance job. |
| Assigned Driver | `assigned_driver` | Link → Employee | | Assignment section. |
| Assigned Routes | `assigned_routes` | Table MultiSelect → Transport Vehicle Route | | The routes the vehicle serves. Pick one or more [Transport Routes](transport-route.md). |

The **Transport Vehicle Route** child table has one field, **Route** (`route`, Link → Transport Route, required). It exists only to hold the multi-select.

The **Assigned Vehicle** field on a [Transport Route](transport-route.md) and the **Assigned Routes** field on the vehicle are two separate entries. Fill in both if you want the information to show from either side.

## Naming and linked DocTypes

- Name: the value of **Vehicle Registration** (naming by field). Not submittable; track changes is on.
- Linked from: **Assigned Vehicle** on [Transport Route](transport-route.md).
- Links to: Employee, Transport Route (through **Assigned Routes**).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Transport Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Academic Admin | Yes | | | | |
| Head Teacher | | | | | select |

A record-level rule (`has_transport_permission` in `permissions.py`) also applies to vehicles: **System Manager**, **Head Teacher** and **Transport Manager** pass it, and so does the role `Kenya System Administrator` if you create it. A role that only has a row in the table, such as **Academic Admin**, sees the vehicle list but not the individual record. Roles are explained on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The vehicle has no save-time validation: any dates and values are accepted.

**Weekly compliance check.** The scheduled job `check_vehicle_compliance` runs every Monday at 08:00 (see [Scheduled jobs](../administration/scheduled-jobs.md)). It:

1. Takes every vehicle whose **Vehicle Status** is `Active`.
2. For **Insurance Expiry Date** and **NTSA Inspection Expiry**, ignores empty dates, treats a date before today as expired, and treats a date from today up to 30 days ahead as expiring soon.
3. When anything is found, writes **one** Error Log titled `Transport vehicle compliance alerts` whose text has one line per finding: `EXPIRED: <registration> — <insurance or NTSA inspection> expired <date>` for expired papers, then `Expiring soon: <registration> — <insurance or NTSA inspection> expires <date>`.

It writes nothing when every Active vehicle is in date. The job does not send an email or notification and does not change **Vehicle Status**; read the Error Log (**Error Log** list, filter **Title** = `Transport vehicle compliance alerts`) and act on it.

Worked example, from a run on the sample site on 3 December 2026 with `KDB 330C` (Active, insurance expiry 2026-11-23), `KDA 214B` (Active, insurance expiry 2026-12-23) and `KDC 441D` (status Maintenance, so skipped):

![Error Log written by the vehicle compliance check](../images/transport-vehicle-02-compliance-error-log.png)

## Related pages

- [Transport](../workflows/transport.md)
- [Transport Route](transport-route.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
