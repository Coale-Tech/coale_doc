---
title: Troubleshooting
order: 50
---

Start with the **Known issues**: most of what looks like a configuration problem in this app is a defect in the code as shipped. Each entry gives the exact message, the cause found in the source, and what you can do without changing the app. All were reproduced on the sandbox site (Frappe 16.26.3) unless marked otherwise. Fixing them means changing the app; the source location is given so a developer can do it.

## Known issues (verified on the sandbox)

### 1. `AttributeError: module 'frappe' has no attribute 'has_role'`

**Seen as:** a **Server Error** dialog when opening the TRM Command Center; "Failed to load journey details." on the portal Journey Detail page; "Failed to send SOS. Please try again." when a non-Administrator user presses SOS.

![TRM Command Center server error](../images/troubleshooting-01-command-center-has-role-error.png)

**Cause:** `_user_has_journey_access()` in `api/tracking.py` line 18 calls `frappe.has_role(...)`. That function does not exist in Frappe 16.26.3 (the callable is `frappe.get_roles()`; `frappe.has_permission` and `frappe.only_for` exist). The test `user == "Administrator"` short-circuits first, so **Administrator works and everyone else fails**. The function guards `get_journey_tracking` and `sos_alert` and is called by the Command Center for every active journey on load.

**What you get meanwhile:** the Command Center journeys table and the "Active Journeys" and "Overdue Check-ins" counters still fill from `get_active_journeys`, which does not use the check; the *Active Alerts* panel stays empty. `get_compliance_kpis` and `checkin` are not affected. **SOS does not work for any traveller or officer** (live: the call raises before the Incident Report is created). Operational workaround: none in configuration. A developer should replace `frappe.has_role("X")` with `"X" in frappe.get_roles()` (two calls in that function).

### 2. `OperationalError (1054, "Unknown column 'grace_period_minutes' in 'SELECT'")`: missed check-in alerts never sent

**Cause:** `_get_grace_period_minutes()` selects fields `grace_period_minutes` and `escalation_delay_minutes` from Alert Configuration, which has only `escalation_minutes`. `check_overdue_checkins` calls it first, so the job fails on every 15-minute run.

**Why you don't see it:** the job type has *Create Log* off, so no Scheduled Job Log row is written, and the worker log still says "Successfully completed". To see the error: Desk → Scheduled Job Type → `check_overdue_checkins` → tick **Create Log** → Save, then use **Execute**; read the new Scheduled Job Log. Details in [Scheduled jobs](./scheduled-jobs.md#check_overdue_checkins-every-15-minutes).

**Meanwhile:** use the [Overdue Check-ins report](../reports/overdue-check-ins.md) with an Auto Email Report schedule.

### 3. `OperationalError (1054, "Unknown column 'end_date' in 'SELECT'")` in the daily job

**Cause:** `check_expiring_journeys` queries `end_date`; Journey Plan has `return_date`. The job fails every day (Scheduled Job Log status **Failed**). No "Journey ending soon" comments are created. See [Scheduled jobs](./scheduled-jobs.md#check_expiring_journeys-daily).

### 4. Portal pages that cannot load their data

| Page | Message shown | Cause (exact server error) |
|---|---|---|
| My Journeys | "No journeys found" | `Field not permitted in query: start_date`. The page requests `start_date` and `end_date`; Journey Plan has `departure_date` and `return_date`. |
| Profile | "Failed to load profile. Please try again." | `Field not permitted in query: email`. Traveler Profile is linked to a Contact (`contact`), it has no `email` field. |
| Briefings | "No briefings assigned" (empty state) | `Field not permitted in query: briefing`. The page uses `briefing`, `status`, `contact` and the DocType `Briefing`; the real names are `traveler_briefing`, `acknowledged`, `assigned_to` and DocType **Traveler Briefing**. Acknowledging would set a non-existent `status` field. |
| Emergency Contacts | "Failed to load contacts. Showing cached data if available." (the hotline card is a fixed element and always shows) | `Field not permitted in query: contact_name`. Emergency Number has `service`, `number`, `notes`. |

![Portal: Profile](../images/portal-desktop-06-profile.png)

![Portal: Emergency Contacts](../images/portal-desktop-04-emergency.png)

In addition the **Traveler** role has no DocType permission at all, so these calls would be refused for a pure Traveler user even with correct field names. Only the check-in and SOS pages (custom methods) are written to be used by travellers, and SOS is blocked by issue 1; check-in needs read permission on the Journey Plan, which the Traveler role lacks. Practical consequence today: the portal is usable by users holding the desk roles, for check-in only. Details: [Portal and API reference](./portal-api.md#portal-data-calls-frappes-generic-api).

### 5. Risk scores overwritten daily by the Mock provider

With **Risk Intelligence Provider = Mock** in [Travel Policy](../reference/travel-policy.md) (the default created at install), `sync_risk_intelligence` replaces the six sub-scores of **every** [Destination Risk Profile](../reference/destination-risk-profile.md) with random values every day, including scores you entered by hand. Because journey risk scores are computed from these (see [Risk scoring](../developer/risk-scoring.md)), new Journey Plans can get a different rating from yesterday's for the same destination. The other choice, International SOS, fails for each profile (`International SOS integration not yet configured`, Error Log `Risk Sync Failed: <profile>`) and changes nothing. **To keep manually entered scores, there is no off switch in the app;** the only way to stop the writes is to disable the Scheduled Job Type `journey_management.tasks.sync_risk_intelligence` (Desk → Scheduled Job Type → *Stopped*).

### 6. Settings that look active but do nothing

- **Alert Configuration** records (enabled, channels, escalation role, condition) and the **Push Notification Settings** checkboxes have no effect on alerting; push is never sent. See [Notifications](./notifications.md#what-is-not-connected).
- **Geofence Zone** `alert_on_entry`, `alert_on_exit`, `alert_recipients` are not used.
- The Command Center map shows a placeholder asking you to "Configure in *Journey Management Settings*". No such DocType exists, and `google_maps_api_key` is not read by any code, so INSTALL.md's Google Maps step has no effect.
- A recipient who has only **Journey Security Officer** gets no SOS or missed-check-in message; the code addresses **TRM Manager** and **Security Officer**. The sandbox has a *Security Officer* role, but `hooks.py` (fixtures filter), `role.json` and INSTALL.md do not mention it, and the setup helper that creates it is never called. Create the role by hand and assign it to field staff.

### 7. Roles and workflows are not installed automatically

`fixtures/role.json` and `fixtures/workflow.json` are empty lists in the repository, and the two workflow definitions are stored as `incident_management_workflow.json` (not matched by the `fixtures` hook, which only reads `role.json` and `workflow.json`) and `journey_approval_workflow.json.bak`. On a fresh site the six roles and both workflows are therefore not created by installing the app [INFERENCE from the empty files and the hook filters; not tested on a clean site]; you must create or import them (the sandbox's were imported by hand). Steps in [Data and fixtures](./data-and-fixtures.md#workflows); note that INSTALL.md's `import-doc ...json.bak` command fails because Frappe's `import-doc` only accepts `.json` files. Symptom of the missing workflow: no *Start Investigation / Escalate / Resolve* buttons on an Incident Report, or no *Submit for Approval* on a Journey Plan.

### 8. Offline SOS is not queued

The service worker has an SOS queue and a `flush-sos` sync handler, but nothing in the portal posts `QUEUE_SOS` or registers the sync, so pressing SOS while offline just fails with "Failed to send SOS. Please try again." [INFERENCE: the worker's replay `fetch` sends no CSRF header, so even a queued SOS would probably be rejected with a CSRF error, after which the queue is cleared.] Emergency Contacts are cached in the browser tab's `sessionStorage` after a successful load; with issue 4 that cache is never filled, and it is lost when the tab closes.

### 9. Dashboard numbers that cannot be trusted

- Compliance Dashboard **Open Incidents** is always 0: it counts only *submitted* Incident Reports that are not Resolved/Closed, but an Incident Report can only be submitted when it is Resolved or Closed. Open and in-progress incidents (including every SOS) are not counted.
- **Risk assessment rate** is submitted Risk Assessments divided by submitted Journey Plans; it passes 100% when a plan has several assessments (live: 178.9).
- **Briefing acknowledgement rate** counts `acknowledged = 1`; the portal would set a different field, so portal acknowledgements never count.

### 10. Duplicate post-journey tasks

Completing a journey runs two handlers (see [Scheduled jobs](./scheduled-jobs.md#journey-plan-document-events)); the second checks for an existing "Post-Journey Review" ToDo, the first does not and runs in a background job, so two ToDos can result. [INFERENCE from the code, not reproduced.]

## A journey is in progress in one place and not in another

Journey Plan has **three independent status fields** and different features read different ones. Nothing keeps them in step.

| Field | Options | Read by |
|---|---|---|
| `journey_status` | Pre-Journey, In-Progress, Completed, Cancelled | `checkin` (must be `In-Progress`), `check_overdue_checkins`, the completion handlers (ToDo, corrective actions), `get_journey_tracking` |
| `approval_status` | Draft, Pending Approval, Approved, Rejected, Cancelled (the Journey Approval workflow uses this field as its state field) | the approval workflow |
| `status` | Draft, Approved, In Progress, Completed, Cancelled | `get_active_journeys` and therefore the Command Center, Compliance Dashboard KPIs, the *Active Journeys* number card, the [Overdue Check-ins](../reports/overdue-check-ins.md) report, `check_expiring_journeys`, the webhook's journey matching |

Symptoms and fixes:

| Symptom | Cause | Fix |
|---|---|---|
| Journey is missing from the Command Center | `status` is not `In Progress` (or the plan is not submitted) | Set `status` to `In Progress` on the submitted plan |
| Check-in says `Check-in is only allowed for journeys with status 'In-Progress'` | `journey_status` is Pre-Journey (the default) | Set `journey_status` to `In-Progress` when the traveller departs |
| Overdue report lists a journey but the 15-minute job (when working) would not alert | `status` is In Progress but `journey_status` is not | Keep both fields set together |
| No post-journey ToDo on completion | Only `journey_status` = Completed triggers it | Set `journey_status` (not only `status`) to Completed |

See also [Status fields](../developer/status-fields.md).

## Other common problems

| Symptom | Likely cause | What to do |
|---|---|---|
| No e-mail on SOS | Site has `mute_emails` set (this sandbox does), or no outgoing Email Account; recipient lacks the *Security Officer* or *TRM Manager* role | Check `site_config.json`, Email Account, user roles |
| No SMS | SMS Settings has no gateway URL (Error Log `SMS Alert Skipped — SMS Gateway Not Configured`), or users have no `mobile_no`, or gateway credentials wrong (Error Log `SMS Send Failed`) | Fix SMS Settings; fill Mobile No on each recipient |
| Two SMS per SOS | Two SMS modules both fire | Expected today; see [Notifications](./notifications.md#sms) |
| Saving Alert Configuration fails: `SMS Gateway URL is not configured in SMS Settings...` | *Send SMS* is ticked and no gateway exists | Configure SMS Settings first |
| Cannot enable Push Notification Settings | `Firebase Project ID is required...` / `Firebase Server Key is required...` | Fill both fields; remember push is never sent anyway |
| Travel Policy will not save | Weights do not sum to 1.0 or thresholds not ascending | Correct the values, e.g. 0.6 and 0.4; 20 < 40 < 60 < 80 |
| New journey is rated 50 or has a low traveller score | A plan with no linked Destination Risk Profile uses a destination score of 50, a plan with no Traveler Profile a traveller score of 10 | Link profiles in the Destinations and Client Travelers tables; see [Risk scoring](../developer/risk-scoring.md) |
| Incident Report cannot be saved as Resolved | `Resolution Details are required when status is Resolved.` | Fill Resolution Details |
| Incident Report cannot be submitted | `Incident Report can only be submitted when status is Resolved or Closed.` | Resolve first |
| `/journeyguard` shows 404 or a blank page | Frontend not built | `bench build --app journey_management` (or `yarn build` in the app's `frontend` folder), clear cache |
| Scheduler never runs jobs | Scheduler disabled or no worker | `bench --site <site> enable-scheduler`; check Desk → Scheduled Job Type *Last Execution*; `bench doctor` |
| `Skipped queueing ... because it was found in queue` in `scheduler.log` | The previous run of the job had not finished | Harmless; no action |
| A report is empty | Report role list, or the report reads `status` of Journey Plan | See each report page, e.g. [Journey Risk Summary](../reports/journey-risk-summary.md) |
| Webhook returns 401 `Invalid webhook signature` | `webhook_secret` missing or signature computed over a different body | Set the secret; sign the raw body with HMAC-SHA256, lower-case hex |
| Webhook succeeded but nothing appears on a journey | `country_code` must equal the Country name used in the profile and journey destination; the plan must be submitted and have `status` Approved or In Progress | Use the same Country name |

## Related

[Scheduled jobs](./scheduled-jobs.md) · [Notifications](./notifications.md) · [Portal and API reference](./portal-api.md) · [Logs and error messages](./logs-and-error-messages.md) · [Data and fixtures](./data-and-fixtures.md)
