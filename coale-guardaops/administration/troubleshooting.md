---
title: Troubleshooting
order: 80
---

Symptoms, causes and fixes for Coale GuardaOps, followed by the defects found while documenting the app against its source and a sandbox site. Error texts are in [Logs and error messages](logs-and-errors.md).

## Quick diagnosis

| Symptom | Likely cause | What to do |
|---|---|---|
| No deployments appear after publishing a roster | The Desk **Publish** button only changes the status (see Known issues) | Call the `publish` method on the Roster Schedule through the API, or create deployments by hand. |
| Deployments never turn into **No-Show** | Scheduler off, or Shift Type has no start time | Check `bench --site <site> scheduler status`, the Scheduled Job Log and the deployment's Shift Type. See [Scheduled jobs](scheduled-jobs.md). |
| Check-in refused: `You are <n>m from the site. Must be within <r>m to check in.` | Guard far from the site, site coordinates missing or wrong, radius too small, or Desk button used | Fix the site's latitude, longitude and **Geofence Radius (meters)**; guards check in from the app. Desk **Check In** always sends 0, 0. |
| Guard cannot see any roster in the app | No Employee linked to the login user, or no deployments in the next 7 days | Set the Employee's **User ID**; publish rosters. |
| Face check-in always falls back to manual/PIN | No active enrollment or templates not on the phone | Check [Guard Face Enrollment](../reference/guard-face-enrollment.md) status and the template sync notes in [Mobile app administration](mobile-app-administration.md). |
| Client did not receive an occurrence e-mail | Site notification level, severity, contact flags or outgoing e-mail | See the checklist in [Notifications](notifications.md). |
| Occurrence translation fields stay empty | `deepl_api_key` missing, worker not running, or DB not migrated | See [Translation](translation.md). |
| Reports show no rows | Report filters; deployments not `Checked-Out` (Billing Exceptions, Site Profitability) | See the individual [report pages](../reports/README.md). |
| Report or API call fails with `Unknown column ...` | Site database behind the app source | Run the site migration, then clear the cache. |
| Mobile call fails with `No Employee record linked to your user account` | User has no Employee | Set **User ID** on the Employee. |
| Desk icon or workspace missing | User lacks one of the GuardForce roles allowed by `check_app_permission` | Roles allowed: System Manager, GuardForce Guard, Site Supervisor, Ops Manager, Country Manager, Regional Director, Admin; the Administrator user always passes. |
| Web app shows a blank page or 404 on a screen | Screen not present in the built bundle | See [Developer: web frontend](../developer/web-frontend.md). |

## After upgrading the app

1. Run the site migration so DocType changes and patches apply (new fields such as Client Site translation fields, new DocTypes such as Translation Failure Log).
2. Clear the cache and restart workers (translation jobs and scheduler pick up the new code).
3. Rebuild the web app bundle if the frontend changed (see [Developer: web frontend](../developer/web-frontend.md)).

A site not migrated after an update is the most common cause of `Unknown column` errors.

## Checks you can run

- Scheduler: `bench --site <site> scheduler status`, then **Scheduled Job Log** in Desk.
- Run one job by hand from the bench folder: `bench --site <site> execute coale_guardaops.tasks.detect_no_shows` (the function names are listed in [Scheduled jobs](scheduled-jobs.md)).
- Roles of a user: User form, **Roles** table; the six `GuardForce ...` roles are created at install and exported as fixtures.
- Hooks in effect: [Hooks explained](../developer/hooks.md).

## Known issues

These were found by reading the source and testing on the sandbox site (4 November 2026). They are defects in the application, not configuration mistakes. Re-test them against your version before working around them.

### 1. Roster-to-invoice billing cannot run

`coale_guardaops.api.billing.generate_invoices(company, period_start, period_end, billing_mode)` fails with:

`Unknown column 'reference_name'`

The query that finds unbilled deployments filters out deployments already invoiced with `SELECT DISTINCT reference_name FROM tabSales Invoice Item WHERE reference_doctype = 'Guard Deployment'`. Stock ERPNext's Sales Invoice Item has neither a `reference_name` nor a `reference_doctype` column (checked in the installed ERPNext DocType definition). The function reads `default_warehouse` from the Company just after the query; the Company DocType has no such field either, so that line would fail next. Nothing in Desk calls the function, so no screen shows the failure. Until it is fixed, invoice from the [Billing Exceptions](../reports/billing-exceptions.md) list by hand or with your own script, using the posts' rates (see [Site Profitability](../reports/site-profitability.md)).

### 2. Saving an Active Employee can fail with `Unknown column default_warehouse`

The Employee `on_update` hook (`coale_guardaops.events.employee.on_update`) creates a Material Request for the first [Guard Kit](../reference/guard-kit.md) of the employee's company (or, failing that, the first kit with no company) when an Employee is Active and has no issued kit. It reads `default_warehouse` from the Company; the field does not exist, so the save fails with `Unknown column default_warehouse`. The error blocks saving that Employee. The hook returns early when the employee already has an Issued [Guard Asset Issue](../reference/guard-asset-issue.md), when no matching Guard Kit exists, or when the kit has no items. So the save only succeeds for employees who already have an issued kit or whose company has no kit with items; until the hook is fixed, issue the kit first or keep kits without items for that company. See [Custom fields on stock DocTypes](../reference/custom-fields-on-stock-doctypes.md).

### 3. The Desk Publish button does not generate deployments

On a [Roster Schedule](../reference/roster-schedule.md) the Desk **Publish** button sets the status to Published and saves. Deployment generation lives in the whitelisted method `RosterSchedule.publish()`, and nothing in the repository's Desk script, web app or Android app calls it. A roster published from Desk therefore produces no Guard Deployments. Call `publish` through the REST/`frappe.call` method for the document instead (see [API reference](api-reference.md)).

### 4. The Desk Occurrence buttons do not run the controller methods

The Assign, Escalate, Resolve and Close buttons on an [Occurrence](../reference/occurrence.md) set fields in the form (`assigned_to` and status; `escalated_to`, `escalation_level` (typed in the dialog), `escalation_datetime` and status; `resolution_notes`, `resolved_by` and status; `closed_datetime` and status) and save; they do not call the controller's `escalate()`, `resolve()` or `close()`. Escalation from Desk is therefore whatever the dialog says, and the automatic choice of the next-level manager does not run. The hourly auto-escalation job does call `escalate()`.

### 5. Standby replacement reason stays "No Change"

`StandbyPool.assign_guard` sets `replacement_reason = replacement_reason or "Sick Replacement"`. The Guard Deployment field defaults to `No Change`, which is a non-empty value, so the fallback never applies and the stored reason remains `No Change`. Effects: [Daily Reconciliation](../reports/daily-reconciliation.md) shows `No Change` for standby replacements, and [Monthly Compliance](../reports/monthly-compliance.md) counts "sick replacement" hours only for deployments whose reason is exactly `Sick Replacement`, so standby cover is not in that figure. Set the reason on the deployment by hand after assigning.

### 6. The phone's SOS SMS fallback is never called

The Android project contains an SMS fallback module (`SmsFallbackModule.sendSosSms`) and requests the SEND_SMS permission, but no code path calls it. When the phone is offline the SOS action is queued, not texted. When the SOS reaches the server, `send_sos` still creates a Critical [Occurrence](../reference/occurrence.md), publishes the realtime event `sos_alert`, and tries to SMS the **first** Site Contact of the site (a single contact, no ordering, only if it has a phone and SMS Settings is configured). See [Notifications](notifications.md).

### 7. High and Critical occurrence assignment ignores company

For High and Critical occurrences, `auto_assign_ops_manager` takes the first user holding the role `GuardForce Ops Manager` from the Has Role table (no ordering, no company filter, and only if that user has an Employee) and assigns the occurrence to that employee. `escalate()` does the same for the Country Manager (level 1) and Regional Director (later levels). In a multi-company site the person chosen may belong to another company. Order of "first" is whatever the database returns.

### 8. Sandbox database behind the source

On the sandbox site the Face Verification Log lacked four fields, Client Site translation fields were missing, and the Translation Failure Log and "GuardForce Settings" DocTypes were not installed; on a migrated site they appear. Where this documentation describes them it is from the source and says so. Notably **GuardForce Settings** is not defined anywhere in the app's DocType folders, only referenced by `check_app_update`, so the update-notification feature has no settings screen (see [Mobile app administration](mobile-app-administration.md)).

### 9. Push notifications are placeholders

`send_push_notification` counts matching devices and writes a log line; the Firebase service in the Android project is commented out. Nothing is pushed. See [Notifications](notifications.md).

### 10. Desk Check In sends coordinates 0, 0

See [Logs and error messages](logs-and-errors.md#check-in-check-out-and-deployments). Desk check-in works only for sites without coordinates.

### 11. Face enrollment on the phone does not reach the server

The face enrollment screen captures three angles, encrypts the templates and returns them to its caller as an activity result. The Profile and Enroll entries start it with `startActivity` and do not read the result, and no Android code calls `coale_guardaops.api.face.enroll_face`. A guard who completes enrollment on the phone therefore gets no [Guard Face Enrollment](../reference/guard-face-enrollment.md) record from this flow (code read, not run on a device). Verify on a real build before promising face check-in. The older WebView shell `MainActivity` passes native results back to its WebView, but it is not declared in the Android manifest, so the app cannot reach it.

## Related

- [Logs and error messages](logs-and-errors.md), [Scheduled jobs](scheduled-jobs.md), [Notifications](notifications.md)
- [Mobile app administration](mobile-app-administration.md)
