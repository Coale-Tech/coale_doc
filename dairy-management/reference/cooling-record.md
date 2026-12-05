---
title: Cooling Record
order: 140
---

A tank cooling log: reception and target temperature, a table of timed temperature readings, the latest reading and the time taken to reach the target.

**Module:** Processing and Stock. **Kind:** standard.

![Cooling Record list](../images/cooling-record-02-list.png)

![Cooling Record form](../images/cooling-record-01-form.png)

## Naming

Naming pattern `COOL-.YYYY.-.####`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Collection Center** | `collection_center` | Link | v |  | -> Collection Center | List view. |
| **Company** | `company` | Link | v |  | -> Company | Fetched from `collection_center.company`. |
| **Date** | `date` | Date | v | Today |  | List view. |
| **Tank ID** | `tank_id` | Data | v |  |  | List view. |
| **Milk Quantity (Litres)** | `milk_quantity_litres` | Float | v |  |  |  |
| **Reception Temperature (°C)** | `reception_temperature` | Float | v |  |  |  |
| **Target Temperature (°C)** | `target_temperature` | Float |  | 4 |  |  |
| **Status** | `status` | Select |  | Cooling | Cooling, At Target, Dispatch Ready, Dispatched | List view. |

### Temperature Readings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Temperature Readings** | `readings` | Table |  |  | -> Temperature Reading |  |

### Summary

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Time to Target Temperature** | `time_to_target` | Duration |  |  |  | Read-only. |
| **Latest Temperature (°C)** | `latest_temperature` | Float |  |  |  | Read-only. |
| **Remarks** | `remarks` | Small Text |  |  |  |  |

## Child table: Temperature Reading

Rows of the `readings` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Reading Time** | `reading_time` | Time | v |  |  | List view. |
| **Temperature (°C)** | `temperature_c` | Float | v |  |  | List view. |
| **Recorded By** | `recorded_by` | Link |  |  | -> Employee | List view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy Operations Manager | v | v | v | v |  |  |  | v | v | v |
| Milk Collection Clerk | v | v | v |  |  |  |  | v | v | v |
| Quality Lab User | v |  |  |  |  |  |  | v | v | v |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [Collection Center](collection-center.md): via `collection_center`
- `Company` (stock Frappe/ERPNext DocType): via `company`
- `Employee` (stock Frappe/ERPNext DocType): via `recorded_by`

## Behaviour

- `validate()` sets `Latest Temperature` to the reading with the latest time. If it is at or below the target and the status is Cooling, the status becomes At Target and `Time to Target Temperature` is set to the seconds from the first reading to the first reading at or below the target.
- The hourly job raises a ToDo for the Dairy Operations Manager role when a record in status Cooling stays above the threshold in [Dairy Settings](dairy-settings.md). See [Scheduled jobs](../administration/scheduled-jobs.md).

## Related pages

- [Cooling and processing](../workflows/cooling-and-processing.md)
