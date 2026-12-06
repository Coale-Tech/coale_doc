---
title: Fuel Pump
order: 110
---

A Fuel Pump is a dispenser attached to a fuel storage tank; it carries the meter that [Daily Fuel Reconciliation](daily-fuel-reconciliation.md) reads and the running total of fuel issued through it.

![Fuel Pump form for Demo Pump 1 with its tank, meter and calibration dates](../images/fuel-pump-01-form.png)

- DocType: `Fuel Pump` (module Fleet Management), standard.
- Naming: `field:pump_name`.
- Track changes: yes.
- Linked DocTypes: Warehouse, Item, [Fleet Location](fleet-location.md), [Telematics Device](telematics-device.md).

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  |  | Yes |

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Pump Name | `pump_name` | Data | Yes | Name of the pump or dispenser. Used as the record name. Unique. Shown in list view. |
| Linked Warehouse (Tank) | `warehouse` | Link | Yes | Fuel storage tank the pump draws from. Daily Fuel Reconciliation loads pumps by tank. Links to Warehouse. Shown in list view. |
| Default Fuel Item | `fuel_item` | Link |  | Fuel item normally issued from this pump. Links to Item. |
| Status | `status` | Select |  | Active, Inactive or Under Maintenance. Inactive pumps are not offered on a reconciliation. Options: `Active`, `Inactive`, `Maintenance`. Default `Active`. Shown in list view. |
| Location | `location` | Link |  | Where the pump is. Links to [Fleet Location](fleet-location.md). |
| **Meter** | | Section | | |
| Current Meter Reading | `meter_reading` | Float |  | Current pump meter in litres. Updated when a Daily Fuel Reconciliation is submitted. |
| Total Dispensed (L) | `total_dispensed` | Float |  | Litres dispensed through Issue to Vehicle fuel entries that name this pump. Added to on submit. Default `0`. Read-only. |
| Last Calibration | `last_calibration` | Date |  | Date of the last calibration. |
| Next Calibration Due | `next_calibration` | Date |  | Date the next calibration is due. |
| Last Reading Date | `last_meter_reading_date` | Date |  | Date of the last submitted reconciliation that read this pump. Read-only. |
| Last Closing Meter | `last_closing_meter` | Float |  | Closing meter of the last submitted reconciliation. Read-only. |
| **Telematics Integration** | | Section | | |
| Tank Level Sensor Device | `telematics_device` | Link |  | Telematics device attached to the tank, if any. Links to [Telematics Device](telematics-device.md). |
| Sensor Type | `tank_sensor_type` | Select |  | Type of tank sensor. Options: (blank), `Capacitive`, `Ultrasonic`, `Float`, `Pressure`. Shown when `telematics_device`. |
| Tank Level (L) | `tank_level_liters` | Float |  | Reserved for a tank sensor level. Only read by the monitoring API; no process on this site writes it. Read-only. Shown in list view. |
| Tank Level (%) | `tank_level_percent` | Percent |  | Reserved for a tank sensor level. Only read by the monitoring API; no process on this site writes it. Read-only. |
| Last Sync | `last_telematics_sync` | Datetime |  | Reserved. No process on this site writes it. Read-only. |
| **Consumption Monitoring** | | Section | | |
| Today's Dispensed (L) | `daily_dispensed` | Float |  | Reserved consumption figure. Only read by the monitoring API; no process on this site writes it. Default `0`. Read-only. |
| This Week (L) | `weekly_dispensed` | Float |  | Reserved consumption figure. No process on this site writes it. Default `0`. Read-only. |
| This Month (L) | `monthly_dispensed` | Float |  | Reserved consumption figure. No process on this site writes it. Default `0`. Read-only. |
| Avg Daily Consumption (L) | `avg_daily_consumption` | Float |  | Reserved consumption figure. Only read by the monitoring API; no process on this site writes it. Read-only. |
| Days Until Empty | `days_until_empty` | Int |  | Reserved. No process on this site writes it. Read-only. |
| Low Fuel Alert Sent | `low_fuel_alert_sent` | Check |  | Reserved flag. No process on this site writes it. Read-only. Hidden. |

The **Telematics Integration** and **Consumption Monitoring** sections are collapsed on the form. Their read-only fields are reserved for tank sensor and consumption figures. The monitoring API reads them, but nothing on this site writes them, so they stay empty.

## Behaviour

- **Tank.** Linked Warehouse (Tank) must be a Warehouse marked **Is Fuel Storage Tank**; the form only offers such warehouses.
- **Meter.** Current Meter Reading is set when you create the pump and then moved by each submitted [Daily Fuel Reconciliation](daily-fuel-reconciliation.md), which also writes Last Meter Reading Date and Last Closing Meter.
- **Total dispensed.** Each submitted [Fuel Entry](fuel-entry.md) of type Issue to Vehicle that names the pump adds its quantity to Total Dispensed.
- **Reconciliation.** A reconciliation lists the pumps of the tank whose status is not Inactive.

![Fuel Pump list with tank, status and meter reading](../images/fuel-pump-02-list.png)

## See also

- [Fuel pumps and tank calibration](../workflows/fuel-pumps-and-tank-calibration.md)
- [Fuel Entry](fuel-entry.md), [Daily Fuel Reconciliation](daily-fuel-reconciliation.md)
