---
title: Truck inspection checklists
order: 240
---

The checklist child tables are the rows inside a [Truck Inspections Template](truck-inspections-template.md) and, in older records, inside a [Truck and Trailer Inspection](truck-and-trailer-inspection.md). Each table lists the inspection points for one system of the vehicle.

![Lighting, brake system and engine checklist tables in the Truck template](../images/truck-inspections-template-01-form-a.png)

## Which tables are used where

There are 24 child tables, in two families:

- **Template tables** (12), used by [Truck Inspections Template](truck-inspections-template.md) and by the legacy sections of [Truck and Trailer Inspection](truck-and-trailer-inspection.md): Truck Lighting, Truck Brakes, Truck Engine, Truck Fuel System, Truck Power Train, Truck Electronics, Truck Electrical Checklist, Truck Steering Checklist, Truck Tires Checklist, Truck Suspension Checklist, Truck Air System and Truck Tire Checklist.
- **Details tables** (12), whose names end in "Details": Truck Lighting Details, Truck Brake Details, Truck Engine Details, Truck Fuel System Details, Truck Power Train Details, Truck Electronics Details, Truck Electrical Details, Truck Steering Details, Truck Tires Details, Truck Suspension Details, Truck Air System Details and Truck Tire Details. No DocType in the app uses them as a child table.

None of the tables has a Select field, so there are no fixed value lists. The only values are the point name, a **Mark** tick box (a text value in the steering and tires tables) and, in lighting, brakes and engine, a remarks box.

A new inspection does not fill these tables. It copies the template rows into **Inspection Items** and records Pass, Fail or N/A there. The marks in the template tables are not used to calculate the result.

## Template tables

### Truck Lighting

Headlights, tail lights, brake lights, turn signals, hazard lights, clearance lights and reverse lights in the shipped Truck template.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Lighting | `lighting_check` | Data |  | Point checked. Shown in list view. |
| Mark | `light_mark` | Check |  | Tick when checked. Default `0`. Shown in list view. |
| Remark | `lighting_remarks` | Data |  | Remarks. |

### Truck Brakes

Service brakes, parking brake, brake lines, brake drums, brake pads, air brake system and ABS warning light.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Brake System | `brake_system` | Data |  | Point checked. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |
| Remarks | `brake_remarks` | Data |  | Remarks. Shown in list view. |

### Truck Engine

Oil level, coolant level, belt condition, air filter, engine mounts, exhaust system and turbocharger.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Engine | `engine_system` | Data |  | Point checked. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |
| Remark | `engine_remarks` | Data |  | Remarks. Shown in list view. |

### Truck Fuel System

Fuel tank, lines, cap, filter and pump.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Fuel System | `fuel_system` | Data |  | Point checked. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |

### Truck Power Train

Transmission, clutch, driveshaft, differential and U-joints.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Power Train | `power_train` | Data |  | Point checked. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |

### Truck Electronics

Dashboard gauges, GPS unit, radio, wipers and horn.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Electronis | `electornics_part` | Data |  | Point checked. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |

### Truck Electrical Checklist

Battery, alternator, starter, wiring harness and fuses.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Electrical | `electrical_part` | Data |  | Point. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |

### Truck Steering Checklist

Steering wheel play, power steering fluid, tie rods and steering column.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Steering | `steering_part` | Data |  | Point. Shown in list view. |
| Mark | `mark` | Data |  | Result text entered by the inspector. Shown in list view. |

### Truck Tires Checklist

Tread depth, tire pressure, sidewall condition, valve stems and lug nuts.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Tires | `criteria` | Data |  | Point. Shown in list view. |
| Mark | `mark` | Data |  | Result text entered by the inspector. Shown in list view. |

### Truck Suspension Checklist

Leaf springs, shock absorbers, air bags, bushings and king pins.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Suspension | `part` | Data |  | Name of the point checked. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |

### Truck Air System

Air compressor, air dryer, air tanks, air lines and governor.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Part | `part` | Data |  | Name of the point checked. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |

### Truck Tire Checklist

Tyre status and pressure by position: front left, front right, rear left outer and inner, rear right outer and inner, and spare.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Tire Position | `tire_position` | Data |  | Tyre position checked. Shown in list view. |
| Mark | `mark` | Check |  | Tick when the point has been checked. Default `0`. Shown in list view. |

## Details tables

These tables hold a single field each and are not attached to any parent.

### Truck Lighting Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Vehicle Truck Part | `vehicle_truck_part` | Data |  | Name of the point. Shown in list view. |

### Truck Brake Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Vehicle Truck Part | `vehicle_truck_part` | Data |  | Name of the point. Shown in list view. |

### Truck Engine Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Criteria | `criteria` | Data |  | Point. Shown in list view. |

### Truck Fuel System Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Vehicle Part | `fuel_part` | Data |  | Point. Shown in list view. |

### Truck Power Train Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Power Train | `power_train_part` | Data |  | Point. Shown in list view. |

### Truck Electronics Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Electronics | `electronic_part` | Data |  | Point. Shown in list view. |

### Truck Electrical Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Electrical | `electrical_part` | Data |  | Point. Shown in list view. |

### Truck Steering Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Criteria | `steering_part` | Data |  | Point. Shown in list view. |

### Truck Tires Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Criteria | `criteria` | Data |  | Point. Shown in list view. |

### Truck Suspension Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Criteria | `parts` | Data |  | Name of the point. Shown in list view. |

### Truck Air System Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Parts | `parts` | Data |  | Name of the point. Shown in list view. |

### Truck Tire Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Tire Part | `tire_part` | Data |  | Point. Shown in list view. |

## Permissions

Every table in this page is a child table. Access follows the parent document: [Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) can read and edit the template and the inspection.

## See also

- [Truck Inspections Template](truck-inspections-template.md)
- [Truck and Trailer Inspection](truck-and-trailer-inspection.md)
- [Truck and trailer inspections workflow](../workflows/truck-and-trailer-inspections.md)
