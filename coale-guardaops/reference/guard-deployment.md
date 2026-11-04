---
title: Guard Deployment
order: 60
---

A **Guard Deployment** is one guard on one post for one shift on one date. It is the operational unit of the app: the roster generates it, the guard checks in and out against it, the no-show job flags it, a standby guard can replace its employee, and the reports, billing and attendance all read it.

![Guard Deployment form, top half: post, status, replacement tracking, check-in and check-out](../images/guard-deployment-01-form-part1.png)

![Guard Deployment form, bottom half: face verification and hours](../images/guard-deployment-01-form-part2.png)

![Guard Deployment list view](../images/guard-deployment-02-list.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Series** | `naming_series` | Select |  | Options: `DEP-.YYYY.-.#####`. |
| **Date** | `date` | Date | Yes | Date of the shift. A guard can check in through the mobile API only on today's date. |
| **Shift Type** | `shift_type` | Link |  | HRMS **Shift Type**. Its start and end time give **Contracted Hours**, and its start time plus 30 minutes is the no-show deadline. |
| **Client Site** | `client_site` | Link | Yes | Site of the deployment. Its GPS point and radius drive the geofence check. |
| **Guard Post** | `guard_post` | Data | Yes | Post name as free text (Data, not a link). The form script filters this field by site, but a Data field cannot show a filtered list, so type the name exactly as in the site's [Guard Post](guard-post.md) rows. |
| **Employee** | `employee` | Link | Yes | Guard who is actually on duty. If it differs from **Planned Employee**, the deployment is flagged as a replacement. |
| **Employee Name** | `employee_name` | Data |  | Read-only. Fetched from `employee.employee_name`. |
| **Company** | `company` | Link | Yes | Company of the deployment. Copied from the roster, or from the employee for mobile-created deployments. |
| **Status** | `status` | Select |  | `Scheduled` to `Checked-In` to `Checked-Out`, with `No-Show` and `Relieved` as other states. Set by check-in, check-out, `detect_no_shows` and standby assignment. `Relieved` appears in the status options and in the UI colour maps, but no code in the app sets it. Options: `Scheduled`, `Checked-In`, `Checked-Out`, `No-Show`, `Relieved`. Default `Scheduled`. |
| **Roster Schedule** | `roster_schedule` | Link |  | Roster that generated the deployment (empty for manual or mobile-created ones). |
| **Guard Team** | `guard_team` | Link |  | Team of the guard, copied from the roster line or auto-detected. |
| **Planned Employee** | `planned_employee` | Link |  | Guard originally planned. Set by the roster and kept by standby assignment so the replacement can be traced. |
| **Planned Employee Name** | `planned_employee_name` | Data |  | Name of the planned guard. Read-only. Fetched from `planned_employee.employee_name`. |
| **Is Replacement** | `is_replacement` | Check |  | Set automatically on every save: 1 when **Planned Employee** is set and differs from **Employee**, otherwise 0. Default: unchecked. Read-only. |
| **Replacement Reason** | `replacement_reason` | Select |  | Why the planned guard was replaced; shown only when **Is Replacement** is ticked. The JSON has no explicit default, but Frappe preselects the first option (`No Change`) on every new document. `StandbyPool.assign_guard` writes `Sick Replacement` only when the field is empty, so on a normally created deployment the value stays `No Change` and the real reason must be picked by hand. Options: `No Change`, `Sick Replacement`, `Leave Cover`, `Training`, `Reassignment`, `Other`. Shown only when `is_replacement`. |
| **Replacement Reason (Other)** | `replacement_reason_other` | Small Text |  | Free-text reason when **Replacement Reason** is `Other`. Shown only when `doc.replacement_reason=='Other'`. |
| **Supervisor Approved** | `supervisor_approved` | Check |  | Set by `api.reports.approve_replacement`. Default: unchecked. |
| **Approved By** | `approved_by` | Link |  | Employee of the user who approved the replacement. |
| **Approved At** | `approved_at` | Datetime |  | Time of approval. |
| **Check-In Time** | `check_in_time` | Datetime |  | Server time of check-in. |
| **Check-In GPS Latitude** | `check_in_gps_lat` | Float |  | Latitude sent with the check-in. Precision 8. |
| **Check-In GPS Longitude** | `check_in_gps_lng` | Float |  | Longitude sent with the check-in. Precision 8. |
| **Check-Out Time** | `check_out_time` | Datetime |  | Server time of check-out. |
| **Check-Out GPS Latitude** | `check_out_gps_lat` | Float |  | Latitude sent with the check-out (not validated against the geofence). Precision 8. |
| **Check-Out GPS Longitude** | `check_out_gps_lng` | Float |  | Longitude sent with the check-out. Precision 8. |
| **Reliever (Legacy)** | `reliever` | Link |  | Deprecated field (help text: auto-synced from replacement tracking): the actual employee when **Is Replacement** is 1, empty otherwise. Do not edit. Read-only. Field help text: “Deprecated: auto-synced from replacement tracking. Use planned_employee + is_replacement instead.”. |
| **Reliever Name** | `reliever_name` | Data |  | Name of the legacy reliever. Read-only. Fetched from `reliever.employee_name`. |
| **Attendance Synced** | `attendance_synced` | Check |  | Set when the HRMS Attendance row has been created at check-out. See Behaviour for the case where it stays 0. Default: unchecked. Read-only. |
| **Face Verified** | `face_verified` | Check |  | 1 when the phone reports a successful face match. Shown in the list as a **Verified** or **Pending** pill and copied to the Attendance `face_verified` custom field. Default: unchecked. |
| **Face Confidence** | `face_confidence` | Float |  | Match score sent by the phone. Precision 4. |
| **Override Method** | `override_method` | Select |  | How a failed check was overridden: `Supervisor Override`, `Manual GPS` or `Supervisor PIN`. Required by the check-in method to accept a position outside the geofence. Options: (blank), `Supervisor Override`, `Manual GPS`, `Supervisor PIN`. |
| **GPS Verified** | `gps_verified` | Check |  | Set by check-in: 1 when coordinates were sent and passed the geofence; 0 when none were sent or the geofence failed but an override was used. A new record starts at 1. Default: checked. |
| **Contracted Hours** | `contracted_hours` | Float |  | Calculated on save from the Shift Type; overnight shifts add one day. Read-only. Precision 2. |
| **Delivered Hours** | `delivered_hours` | Float |  | Calculated at check-out: (check-out time minus check-in time) in hours, 2 decimals. Read-only. Precision 2. |
| **Is Overtime** | `is_overtime` | Check |  | Set at check-out when delivered hours exceed contracted hours. Default: unchecked. Read-only. |
| **Overtime Hours** | `overtime_hours` | Float |  | Delivered minus contracted hours when positive, otherwise 0. Read-only. Precision 2. |

Sections on the form, in order: **Replacement Tracking**, **Check-In / Check-Out**, **Reliever**, **Face Verification**, **Hours Tracking**.

## Naming, type and linked DocTypes

Naming series field `naming_series` with the single option `DEP-.YYYY.-.#####` (for example `DEP-2026-00001`). Submittable: no. Track changes: on. Default sort: `date` DESC.

Linked DocTypes: [Client Site](client-site.md), [Roster Schedule](roster-schedule.md), [Guard Team](guard-team.md), the stock **Shift Type**, **Employee**, **Company** and **Attendance** (created at check-out). Referenced by [Face Verification Log](face-verification-log.md) (`deployment`) and [Standby Guard](standby-guard.md) (`deployed_to`). The form dashboard (screenshot above, top) shows **Occurrence** under *Operations* and **Face Verification Log** under *Reference*: these come from the `links` of the DocType JSON, which use `client_site` and `deployment` as the link fields. The form script also calls `add_transactions` for Occurrence, Roster Schedule and Face Verification Log; those extra groups do not appear in the screenshot.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Ops Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Site Supervisor | Yes | Yes |  |  | Yes |  |  |  |  |
| GuardForce Guard | Yes | Yes |  |  | Yes |  |  |  |  |
| GuardForce Country Manager | Yes |  |  |  | Yes | Yes | Yes |  |  |
| GuardForce Regional Director | Yes |  |  |  | Yes | Yes | Yes |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**On every save** (`validate`):
1. `calculate_contracted_hours`: reads the Shift Type start and end times; if the end is not after the start, one day is added (overnight shift). Result rounded to 2 decimals. Does nothing without a shift type.
2. `set_replacement_flag`: `is_replacement = 1` when `planned_employee` is set and `employee != planned_employee`, else 0.
3. `sync_reliever_from_replacement`: `reliever = employee` for replacements, cleared otherwise.

**Check-in** (`check_in`, whitelisted; used by `api.mobile.check_in` and `api.sync`):
- Allowed from `Scheduled` and `No-Show` only; otherwise `Cannot check in from status '{0}'. Deployment must be Scheduled or No-Show.`
- With coordinates (any value that is not `None`, including 0) the geofence is validated. A guard outside the radius gets `You are {0}m from the site. Must be within {1}m to check in.` unless an `override_method` is supplied, in which case `gps_verified = 0` and the check-in proceeds. Without coordinates `gps_verified = 0`.
- Stores face result and confidence, sets `check_in_time`, `status = Checked-In` and saves with `ignore_permissions`.
- `api.mobile.check_in` also requires that the deployment belongs to the caller (`This deployment is not assigned to you`) and is dated today (`Can only check in for today's deployment`), then writes a [Face Verification Log](face-verification-log.md).

**Desk buttons** (`guard_deployment.js`): on a saved record with status `Scheduled` **Check In** calls `api.mobile.check_in` with latitude 0 and longitude 0; on `Checked-In` **Check Out** does the same for check-out. Because 0, 0 counts as coordinates, check-in from Desk at a site that has GPS set fails the geofence with the message above. **View Check-In Location** and **View Check-Out Location** open Google Maps.

**Check-out** (`check_out`): allowed only from `Checked-In` (`Cannot check out from status '{0}'. Guard must be Checked-In first.`). It stores the position (not geofence-checked), upgrades `face_verified` to 1 if the phone says so, sets `check_out_time` and `status = Checked-Out`, calculates delivered hours and overtime, saves, then `sync_attendance`.

**Attendance write-back** (`sync_attendance`): if an Attendance already exists for the employee, date and company, the method sets `attendance_synced = 1` on the in-memory document only; because the document was saved before this step, the flag is not stored in that case. Otherwise it inserts and submits an Attendance with status `Present`, the deployment's date, company and shift, and the face-verified flag, and stores `attendance_synced = 1`. See [Custom fields on stock DocTypes](custom-fields-on-stock-doctypes.md).

**No-show detection** (`tasks.detect_no_shows`, every 15 minutes): for deployments dated today or yesterday that are still `Scheduled` and have a shift, if now is more than 30 minutes after the shift start it sets `status = No-Show` directly in the database (no validation, no hooks) and publishes the realtime event `no_show_alert`. See [No-show and coverage detection](../workflows/no-show-and-coverage-detection.md).

**Standby replacement** (`StandbyPool.assign_guard`): see [Standby Pool](standby-pool.md). **Approval** (`api.reports.approve_replacement`) throws `This deployment is not a replacement` for a deployment whose `is_replacement` is 0.

**Other creators:** `api.mobile.create_deployment(client_site, guard_post, date, shift_type, employee, guard_team)` creates a `Scheduled` deployment (throws `Client Site '{0}' not found`); the roster generates the rest.

**List view:** indicator colours Scheduled blue, Checked-In green, Checked-Out dark grey, No-Show red, Relieved orange (from `public/js/coale_guardaops.js`).

## Related pages

- [Roster Schedule](roster-schedule.md)
- [Standby Pool](standby-pool.md)
- [Face Verification Log](face-verification-log.md)
- [Custom fields on stock DocTypes](custom-fields-on-stock-doctypes.md)
- [Check-in and check-out](../workflows/check-in-and-check-out.md)
- [Standby and replacement](../workflows/standby-and-replacement.md)
- [No-show and coverage detection](../workflows/no-show-and-coverage-detection.md)
- [Daily Reconciliation report](../reports/daily-reconciliation.md)
- [Delivered Hours Summary report](../reports/delivered-hours-summary.md)
