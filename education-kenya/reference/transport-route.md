---
title: Transport Route
order: 130
---

A **Transport Route** is one school-bus run: a code and a name, the vehicle and driver that normally serve it, an ordered list of pickup and drop-off points, and, most importantly, the **fare schedule** that prices it. Every [Transport Subscription](transport-subscription.md) points at a route and takes its **Gross Fare** from that route's fare schedule on the subscription's start date. The process is described in [Transport](../workflows/transport.md).

![Transport Route form with the fare schedule and pickup points](../images/transport-route-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Route Code | `route_code` | Data | Yes | Unique. It becomes the name of the record (for example `RT-WEST`), is shown in the list and is what a subscription stores in its **Route** field. |
| Route Name | `route_name` | Data | Yes | The descriptive name shown in the list and copied to the **Route Name** field of each subscription. |
| Route Status | `route_status` | Select | Yes | `Active`, `Inactive` or `Seasonal`. Shown in the list. Informational: a subscription can be created on a route in any status. |
| Assigned Vehicle | `vehicle` | Link → [Transport Vehicle](transport-vehicle.md) | | The vehicle that normally runs the route. |
| Assigned Driver | `driver` | Link → Employee | | The driver on the route. |
| SACCO Association | `sacco_association` | Data | | The transport operator or SACCO that provides the service. |
| Route Distance (km) | `route_distance_km` | Float | | One-way distance, for information. |
| Estimated Duration (minutes) | `estimated_duration_minutes` | Int | | Typical one-way journey time, for information. |
| Effective Transport Fares | `fares` | Table → Transport Fare | | The fare schedule. See [Transport Fare](#transport-fare-child-table). |
| Applicable Days | `applicable_days` | Select | | `All School Days`, `Monday-Friday` or `Specific Days`. Information for staff and parents. |
| Pickup/Drop-off Points | `pickup_points` | Table → Transport Pickup Point | | The stops. See [Transport Pickup Point](#transport-pickup-point-child-table). |
| Total Subscribers | `total_subscribers` | Int | | Read-only. Number of **Active** subscriptions on the route, supplied by the `route_summary` method. |
| Monthly Revenue | `monthly_revenue` | Currency | | Read-only. The sum of the **Net Fare** of the Active subscriptions on the route divided by 3, supplied by the `route_summary` method. |

### Transport Fare (child table)

One row is one price for one trip type from one date. Rows are never edited in place for a price change: add a new row with a later date.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Trip Type | `trip_type` | Select | Yes | `One Way Morning`, `One Way Evening` or `Two Way`. Shown in the grid. |
| Term Fare | `amount` | Currency | Yes | The fare for one term. Shown in the grid. Must be between 0 and 999,999,999,999. |
| Effective From | `effective_from` | Date | Yes | The first start date to which this fare applies. It stays in force until a later row for the same trip type takes over. Shown in the grid. |

### Transport Pickup Point (child table)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Pickup/Drop-off Point | `pickup_point_name` | Data | Yes | The name of the stop. |
| Sequence Order | `sequence_order` | Int | | Position of the stop along the route (1 is the first stop). The grid keeps the order you enter. |
| Est. Arrival Time | `estimated_arrival_time` | Time | | Planned time the vehicle reaches the stop. |
| Nearby Landmark | `landmark` | Data | | A landmark to help parents find the stop. |
| GPS Coordinates | `gps_coordinates` | Data | | Free text, for example latitude and longitude. |

The **Pickup Point** on a [Transport Subscription](transport-subscription.md) is a free-text field; it is not checked against this table.

## Naming and linked DocTypes

- Name: the value of **Route Code** (naming by field). Not submittable; track changes is on. **Transport Fare** and **Transport Pickup Point** are child tables of the route.
- Linked from: [Transport Subscription](transport-subscription.md) (**Route**), the Student form (**Transport Route** field in the Transport & Meals section, see [Custom fields](custom-fields.md)).
- Links to: Transport Vehicle, Employee.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Transport Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| Bursar | Yes | | | | |
| Head Teacher | Yes | Yes | | | |

On top of the table above, a record-level rule (`has_transport_permission` in `permissions.py`, registered under `has_permission` in `hooks.py`) decides who can open, edit or create an individual route: **System Manager**, **Head Teacher** and **Transport Manager** pass it, and so does the role `Kenya System Administrator` if you create it (the app does not create it). Another role holding a row in the table, such as **Bursar**, passes the list-level check that shows the route list and reports, but not the record-level rule. Roles are explained on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

**On save** (`TransportRoute.validate` calls `validate_fares`), each fare row is checked:

| Message | Meaning |
|---|---|
| `Each fare needs a valid trip type and effective date.` | A row has no trip type or no **Effective From**. |
| `Only one fare per trip type and effective date is allowed.` | Two rows share the same trip type and date. |
| `Fare must be a finite non-negative amount.` | **Term Fare** is not a number. |
| `Fare must be finite and between 0 and 999999999999.` | **Term Fare** is negative or too large. |

**How a fare is chosen.** For a subscription with a trip type and a start date, the system keeps the route's fares for that trip type whose **Effective From** is on or before the start date and takes the one with the latest date. If none qualifies, the subscription cannot be saved: `No fare is effective for this trip type on the subscription start date.` Worked example from the sample route `RT-WEST`, which has these `Two Way` rows: 14,000 effective 2026-01-05 and 15,000 effective 2026-09-01.

| Subscription start date | Trip type | Gross Fare taken |
|---|---|---|
| 2026-08-31 | Two Way | 14,000 |
| 2026-09-01 | Two Way | 15,000 |
| 2025-12-31 | Two Way | none: `No fare is effective for this trip type on the subscription start date.` |
| 2026-09-01 | One Way Evening | 8,000 (row effective 2026-01-05) |

Because later rows only take over for later start dates, adding a new fare never changes an existing subscription, and old rows are kept as the fare history. An invoiced subscription cannot change its fare at all (see [Transport Subscription](transport-subscription.md)).

**Route statistics.** The two read-only fields in the **Statistics** section show the figures returned by `frappe_education_kenya.transport.route_summary`. The method answers a GET request, requires read access to the route and to Transport Subscription, and returns `total_subscribers` (count of Active subscriptions) and `monthly_revenue` (their total **Net Fare** divided by 3, that is one third of the term total). On the sample data `RT-WEST` returns 2 subscribers and 9,500 (the two net fares 15,000 and 13,500 add up to 28,500). The form does not save these values. If a message dialog appears when you open the route, close it: the fares, pickup points and other fields are not affected. Use the call in [API reference](../developer/api-reference.md) to read the figures.

**Buttons.** On a saved route, **Subscriptions** opens the Transport Subscription list filtered to this route.

**Upgrade patch.** Sites that used the earlier single *term fee* per route have it converted by the patch `convert_transport_term_fee_to_fares` into one `Two Way` fare effective `1000-01-01`, so every start date finds a fare. See [Upgrades and patches](../administration/upgrades-and-patches.md).

## Related pages

- [Transport](../workflows/transport.md)
- [Transport Subscription](transport-subscription.md)
- [Transport Vehicle](transport-vehicle.md)
- [Education Settings](../getting-started/education-settings.md)
