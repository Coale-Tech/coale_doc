---
title: Roles and Permissions
order: 24
---

Access to Coale Fleet is controlled by Frappe roles. Two roles are created by the app (Fleet Manager and Fleet User). The app also recognises System Manager, HR Manager, HR User and a role named Driver when it decides who may use its APIs and the SPA.

## Roles

| Role | Created by | Purpose |
|---|---|---|
| Fleet Manager | Coale Fleet | Runs day-to-day fleet operations: trips, fuel, tyres, maintenance, drivers, alerts, claims. Can open and edit [Fleet Settings](fleet-settings.md), run the Ruptela sync and test buttons, and use every SPA page |
| Fleet User | Coale Fleet | Read access to Driver Behavior Log and Driver Performance Review; passes the API guard and the SPA access check. Grant further DocType permissions through Role Permissions Manager when you need a read-only operations role |
| System Manager | Frappe | Full access to every Coale Fleet DocType (create, delete and, for submittable documents, cancel), Fleet Settings and the Ruptela buttons |
| HR Manager, HR User | HRMS | Maintain the Truck Driver records and pass the API guard. HR roles keep their normal HRMS permissions on Employee |
| Driver | Your site | Recognised by the mobile API: a user with this role gets view access to trips and drivers and can upload attachments, but cannot create or edit trips. The role is not created by the app, so create it if you want to use it |

## Who can use the app

Three checks apply to every request that touches Coale Fleet:

| Check | Where | Rule |
|---|---|---|
| Apps screen and `/coale-fleet` access | `has_app_permission` | The user must have at least one of System Manager, Fleet Manager, Fleet User, Driver, HR Manager or HR User |
| API guard | `before_request` hook `coale_fleet.api.permission.guard_api` | Any call to a `coale_fleet.*` method by a logged-in user without one of those roles is rejected with `Not permitted`. Methods that allow guests (mobile login, version check) stay open |
| Administrative calls | `frappe.only_for(System Manager, Fleet Manager)` | Ruptela sync, test and import methods and `test_ruptela_connection` require System Manager or Fleet Manager |

DocType permissions then apply on top. A user who passes the guard but has no permission on a DocType cannot read or change its documents through the Desk or the REST API.

## Mobile permission flags

The mobile login and sync endpoints return a set of flags derived from the user's roles.

| Flag | Fleet Manager / System Manager | Driver | Other roles |
|---|---|---|---|
| can_view_trips | Yes | Yes | No |
| can_create_trips | Yes | No | No |
| can_edit_trips | Yes | No | No |
| can_view_vehicles | Yes | No | No |
| can_create_vehicles | Yes | No | No |
| can_view_drivers | Yes | Yes | No |
| can_create_drivers | Yes | No | No |
| can_view_fuel | Yes | No | No |
| can_create_fuel_entries | Yes | No | No |
| can_view_reports | Yes | No | No |
| can_sync_data | Yes | Yes | Yes |
| can_upload_attachments | Yes | Yes | No |

See [Mobile SPA](../workflows/mobile-spa.md) for how the SPA uses these flags.

## DocType permission matrix

Permissions are those defined in each DocType's JSON. Child tables inherit from their parent and are not listed. A dash means the role has no permission.

| DocType | System Manager | Fleet Manager | Fleet User | HR Manager | HR User |
|---|---|---|---|---|---|
| Coaching Session | Read Write Create Submit Delete | Read Write Create Submit | - | - | - |
| Daily Fuel Reconciliation | Read Write Create Submit Cancel Delete | Read Write Create Submit | - | - | - |
| Driver | Read Write Create Delete | Read Write Create | - | - | - |
| Driver Achievement | Read Write Create Delete | Read Write Create | - | - | - |
| Driver Badge | Read Write Create Delete | Read Write Create | - | - | - |
| Driver Behavior Log | Read Write Create Delete | Read Write Create | Read | - | - |
| Driver Performance Review | Read Write Create Submit Delete | Read Write Create Submit | Read | - | - |
| Fleet Accident Report | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel Delete | - | - | - |
| Fleet Alert | Read Write Create Delete | Read Write Create | - | - | - |
| Fleet Audit Log | Read Write Create Delete | Read | - | - | - |
| Fleet Cost Center | Read Write Create Delete | Read Write Create | - | - | - |
| Fleet Damage Assessment | Read Write Create Delete | Read Write Create Delete | - | - | - |
| Fleet Document Type | - | Read Write Create Delete | - | - | - |
| Fleet Expense | Read Write Create Delete | Read Write Create | - | - | - |
| Fleet Insurance Claim | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel Delete | - | - | - |
| Fleet Location | Read Write Create Delete | Read Write Create Delete | - | - | - |
| Fleet Region | Read Write Create Delete | Read Write Create | - | - | - |
| Fleet Settings | Read Write Create Delete | Read Write | - | - | - |
| Fleet Work Order | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel | - | - | - |
| Fuel Entry | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel | - | - | - |
| Fuel Pump | Read Write Create Delete | Read Write Create | - | - | - |
| Mobile Session | Read | Read | - | - | - |
| Mobile Sync Log | Read | Read | - | - | - |
| Mobile Sync Queue | Read | Read | - | - | - |
| Route | Read Write Create Delete | Read Write Create | - | - | - |
| Tank Calibration Chart | Read Write Create Delete | Read Write Create | - | - | - |
| Telematics Device | Read Write Create Delete | Read Write | - | - | - |
| Telematics Event | Read Write Create Delete | Read Write | - | - | - |
| Telematics Track Point | Read | Read | - | - | - |
| Trip | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel | - | - | - |
| Trip Breakdown | Read Write Create Delete | Read Write Create | - | - | - |
| Trip Expense Type | Read Write Create Delete | Read Write Create | - | - | - |
| Truck Driver | - | Read | - | Read Write Create Delete | Read Write Create Delete |
| Truck Inspections Template | Read Write Create Delete | Read Write Create | - | - | - |
| Truck Log | Read Write Create Delete | Read Write Create | - | - | - |
| Truck and Trailer Inspection | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel | - | - | - |
| Tyre | Read Write Create Delete | Read Write Create | - | - | - |
| Tyre Inspection | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel | - | - | - |
| Tyre Movement | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel | - | - | - |
| Tyre Position | Read Write Create Delete | Read Write Create | - | - | - |
| Tyre Retread | Read Write Create Submit Cancel Delete | Read Write Create Submit Cancel | - | - | - |
| Vehicle Cost Summary | Read Write Create Delete | Read | - | - | - |
| Vehicle Tyre Configuration | Read Write Create Delete | Read Write Create | - | - | - |
| Vehicle (ERPNext) | per ERPNext | Read Write Create Delete | - | - | - |
| Vehicle Log (ERPNext) | per ERPNext | Read Write Create Submit Cancel Delete | - | - | - |

## Assigning roles

1. Open **User** and select the user.
2. In **Roles**, tick **Fleet Manager** (or **Fleet User**) and save.
3. For drivers who use the mobile app, create the role **Driver** (Role list, New) and assign it.
4. Link the user to a Driver record: set **User ID** on the driver's Employee, or give the Driver the same email address as the User. The app resolves the logged-in driver from either link.

## Related

- [Fleet Settings](fleet-settings.md)
- [API Reference](../administration/api-reference.md)
