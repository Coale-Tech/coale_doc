---
title: Truck Inspections Template
order: 245
---

A Truck Inspections Template is the master checklist for a vehicle type. It holds the inspection points grouped by system, and a [Truck and Trailer Inspection](truck-and-trailer-inspection.md) copies them when you pick a vehicle of that type.

![Truck template: lighting, brake system and engine checklists](../images/truck-inspections-template-01-form-a.png)

![Truck template: fuel system, power train and electronics checklists](../images/truck-inspections-template-01-form-b.png)

![Truck template: electrical, steering, tires and suspension checklists](../images/truck-inspections-template-01-form-c.png)

![Truck template: air system and tire status checklists](../images/truck-inspections-template-01-form-d.png)

- DocType: `Truck Inspections Template` (module Fleet Maintainance), standard.
- Naming: `field:vehicle_type`.
- Track changes: yes.
- Linked DocTypes: [Truck Lighting](truck-inspection-checklists.md), [Truck Brakes](truck-inspection-checklists.md), [Truck Engine](truck-inspection-checklists.md), [Truck Fuel System](truck-inspection-checklists.md), [Truck Power Train](truck-inspection-checklists.md), [Truck Electronics](truck-inspection-checklists.md), [Truck Electrical Checklist](truck-inspection-checklists.md), [Truck Steering Checklist](truck-inspection-checklists.md), [Truck Tires Checklist](truck-inspection-checklists.md), [Truck Suspension Checklist](truck-inspection-checklists.md), [Truck Air System](truck-inspection-checklists.md), [Truck Tire Checklist](truck-inspection-checklists.md).

The app installs two templates: `Truck` (67 points) and `Trailer` (30 points). Add `Light Vehicle`, `Bus` or `Motorcycle` templates in the same way.

## How the template is used

The template is named after the vehicle type, and the inspection picks the template whose name equals the vehicle's type. Each of the twelve tables maps to an inspection area:

| Table | Area on the inspection |
|---|---|
| Lighting | Lighting |
| Brake System | Brake System |
| Engine | Engine |
| Fuel System | Fuel System |
| Power Train | Power Train |
| Electronics | Electronics |
| Electrical | Electrical |
| Steering | Steering |
| Tires | Tires |
| Suspension | Suspension |
| Air System | Air System |
| Tire Checklist | Tire Status |

Add a row to a table to add an inspection point. Existing inspections keep the points they were created with, so changing a template affects only new inspections.

![Truck Inspections Template list](../images/truck-inspections-template-02-list.png)

The row layout of each table is listed in [Truck inspection checklists](truck-inspection-checklists.md).

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Vehicle Type | `vehicle_type` | Select | Yes | Vehicle type the template serves. It is the record name. Options: `Truck`, `Trailer`, `Light Vehicle`, `Bus`, `Motorcycle`. Unique. |
| **Lighting Checklist** | | Section | | |
| lighting_checklist_details | `lighting_checklist_details` | Table |  | Inspection points for Lighting. They become Fleet Inspection Items on the inspection. Child table of [Truck Lighting](truck-inspection-checklists.md). |
| **Brake System Checklist** | | Section | | |
| brake_system_checklist_details | `brake_system_checklist_details` | Table |  | Inspection points for Brake System. They become Fleet Inspection Items on the inspection. Child table of [Truck Brakes](truck-inspection-checklists.md). |
| **Engine Checklist** | | Section | | |
| engine_checklist_details | `engine_checklist_details` | Table |  | Inspection points for Engine. They become Fleet Inspection Items on the inspection. Child table of [Truck Engine](truck-inspection-checklists.md). |
| **Fuel System Checklist** | | Section | | |
| fuel_system_checklist_details | `fuel_system_checklist_details` | Table |  | Inspection points for Fuel System. They become Fleet Inspection Items on the inspection. Child table of [Truck Fuel System](truck-inspection-checklists.md). |
| **Power Train Checklist** | | Section | | |
| power_train_details | `power_train_details` | Table |  | Inspection points for Power Train. They become Fleet Inspection Items on the inspection. Child table of [Truck Power Train](truck-inspection-checklists.md). |
| **Electronics Checklist** | | Section | | |
| electronics_details | `electronics_details` | Table |  | Inspection points for Electronics. They become Fleet Inspection Items on the inspection. Child table of [Truck Electronics](truck-inspection-checklists.md). |
| **Electrical Checklist** | | Section | | |
| electrical_details | `electrical_details` | Table |  | Inspection points for Electrical. They become Fleet Inspection Items on the inspection. Child table of [Truck Electrical Checklist](truck-inspection-checklists.md). |
| **Steering Checklist** | | Section | | |
| steering_details | `steering_details` | Table |  | Inspection points for Steering. They become Fleet Inspection Items on the inspection. Child table of [Truck Steering Checklist](truck-inspection-checklists.md). |
| **Tires Checklist** | | Section | | |
| tires_details | `tires_details` | Table |  | Inspection points for Tires. They become Fleet Inspection Items on the inspection. Child table of [Truck Tires Checklist](truck-inspection-checklists.md). |
| **Suspension Checklist** | | Section | | |
| suspension_details | `suspension_details` | Table |  | Inspection points for Suspension. They become Fleet Inspection Items on the inspection. Child table of [Truck Suspension Checklist](truck-inspection-checklists.md). |
| **Air System/Others Checklist** | | Section | | |
| air_system_details | `air_system_details` | Table |  | Inspection points for Air System. They become Fleet Inspection Items on the inspection. Child table of [Truck Air System](truck-inspection-checklists.md). |
| **Tire Status and Pressure** | | Section | | |
| tire_checklist_details | `tire_checklist_details` | Table |  | Inspection points for Tire Status. They become Fleet Inspection Items on the inspection. Child table of [Truck Tire Checklist](truck-inspection-checklists.md). |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  |  | Yes |

## See also

- [Truck and Trailer Inspection](truck-and-trailer-inspection.md)
- [Truck inspection checklists](truck-inspection-checklists.md)
- [Truck and trailer inspections workflow](../workflows/truck-and-trailer-inspections.md)
