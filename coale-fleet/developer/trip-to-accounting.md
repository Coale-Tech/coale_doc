---
title: Trip to Accounting Data Flow
order: 73
---

This page traces how a trip and its fuel turn into ERPNext stock and general-ledger entries. For the business view see [Trip Lifecycle](../workflows/trip-lifecycle.md) and [Daily Fuel Reconciliation](../workflows/daily-fuel-reconciliation.md).

## Overview

```text
Trip (submit) ──► vehicle and trailer "On Trip", Vehicle Log
Fuel Entry (submit) ──► Stock Entry (internal tank) ──► stock ledger
                    └─► Trip fuel table (cost, litres)
Trip.complete_trip() ──► telematics aggregation ──► fuel variance
                     └─► Journal Entry (expenses + external fuel)
                     └─► driver, route and vehicle statistics
                     └─► post-trip inspection work order
Daily job ──► Vehicle Cost Summary
```

## Trip submit and cancel

| Step | Code (`route_management/doctype/trip/trip.py`) |
|---|---|
| Draft becomes Planned on submit | `before_submit` |
| Vehicle and trailer set to `On Trip` with `current_trip`, `current_trailer`, `paired_truck` | `update_vehicle_status`, `update_trailer_status` |
| Vehicle Log created when a start odometer is present and the driver has a linked Employee | `create_vehicle_log` |
| On cancel both return to `Available` and the trip becomes `Cancelled` | `on_cancel` |

## Start

`start_trip()` requires write permission, a submitted trip, then sets `status = In Progress`, `actual_start`, `started_by`, `start_method`. It copies fuel level, odometer and location from the vehicle's active Telematics Device; if there is no device it falls back to the vehicle's `last_odometer`. It publishes the realtime event `trip_started`.

## Fuel Entry

`Fuel Entry.on_submit` runs, in order: `create_stock_entry`, `update_vehicle_odometer`, `update_fuel_pump`, `check_variance`, `link_to_planned_trip`, `sync_cost_to_trip`.

| Entry type | Stock Entry type | Warehouses |
|---|---|---|
| Issue to Vehicle | Material Issue | From the pump or tank warehouse |
| Tank Refill | Material Receipt | To the tank warehouse, with the entered rate |
| Transfer | Material Transfer | From the source rows to the destination |
| Adjustment | Material Issue | From the source warehouse |

Only the **Internal Tank** source creates a Stock Entry; an **External Station** purchase does not touch stock and is costed on the trip instead. The Stock Entry is submitted immediately and its name is stored in `stock_entry`. Cancelling the Fuel Entry cancels the Stock Entry and removes the row from the trip.

The Fuel Entry validates that the trip status is Draft, Planned or In Progress, that an internal-tank warehouse is marked **Is Fuel Storage**, and that the odometer is not lower than the vehicle's last reading.

## Complete

`complete_trip(end_odometer, fuel_consumed)` requires write permission and status `In Progress`, then, in one request:

1. Stores `Completed`, `actual_end`, `completed_by`.
2. Reads final fuel level, odometer and location from the device and updates `Vehicle.last_odometer`.
3. Calculates `actual_distance` and `fuel_efficiency` (distance divided by fuel consumed).
4. `aggregate_telematics_events` counts linked Telematics Events: harsh braking, harsh acceleration, idling minutes.
5. `calculate_fuel_metrics`: `fuel_consumed_telematics = level at start - level at end`; `fuel_variance = fuel_issued - fuel_consumed_telematics`; status `OK` up to 5 %, `Warning` up to 10 %, `Critical` above.
6. `create_expense_journal_entry` (below).
7. `notify_fuel_variance`: a Critical status inserts a Fleet Alert of type Fuel Variance and publishes `fleet_alert`.
8. Resets vehicle and trailer to `Available`, updates driver statistics, route analytics, vehicle cost statistics and creates a post-trip inspection work order.
9. Publishes `trip_completed`.

Because Frappe wraps a request in one database transaction, an error in any step (for example a missing account) cancels the whole completion and the trip stays `In Progress`.

## Journal Entry

| Item | Rule |
|---|---|
| Created only when | `total_expenses` plus external-station fuel is greater than zero; an existing `journal_entry` is reused |
| Debit lines | One per (expense account, cost center) from the Expenses table; the account comes from the row or from the Trip Expense Type |
| External fuel line | The sum of External Station rows in the trip fuel table, debited to the expense account of the Trip Expense Type named `Fuel`, on the trip's default cost center |
| Credit line | The trip **Payable Account**, or the company **Default Cash Account**, for the total |
| Posting date | The day the trip is completed |
| Remark | `Trip Expenses for <trip>` |
| Link | `Trip.journal_entry` |

Internal-tank fuel is not repeated in the journal; it is already in the ledger through the Fuel Entry's Stock Entry.

## Variance thresholds

The trip's own 5 % and 10 % thresholds are fixed in the controller. The daily reconciliation uses the thresholds stored in Fleet Settings; see [Daily Fuel Reconciliation](../workflows/daily-fuel-reconciliation.md).

## Realtime events

| Event | When | Payload |
|---|---|---|
| `trip_started` | After start | trip, vehicle |
| `trip_completed` | After completion | trip, vehicle, trailer |
| `fleet_alert` | Critical fuel variance | alert type, severity, trip, message |

## Related

- [Architecture](architecture.md)
- [Error Messages](../administration/error-messages.md)
