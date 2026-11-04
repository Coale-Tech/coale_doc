---
title: Hooks Reference
order: 20
---

All Frappe integration points of Journey Management are declared in `journey_management/hooks.py`. The file is the stock bench template with a handful of active entries; everything else is commented out. This page covers every active entry, what it resolves to in the code, and what is notably absent.

Source file: `apps/journey_management/journey_management/hooks.py`.

## App metadata

```python
app_name = "journey_management"
app_title = "JourneyGuard"
app_publisher = "<publisher>"
app_description = "ISO 31030 Travel Risk Management"
app_email = "<contact address>"
app_license = "mit"
required_apps = ["frappe/erpnext", "frappe/hrms"]
```

`app_title` is the name users see on the apps screen (**JourneyGuard**); the Desk module is called **Journey Management** (`modules.txt`). `required_apps` makes `bench install-app` refuse to install before ERPNext and HRMS. The code uses **Employee** (the security team members of a Journey Plan link to it, and `_user_has_journey_access` resolves the Employee linked to the current user; see [API reference](./api-reference.md#access-rule-used-by-the-api)) and **Customer** and **Contact** from ERPNext; the source does not state why HRMS itself is required. The values of `app_publisher` and `app_email` are omitted here on purpose.

## Apps screen

```python
add_to_apps_screen = [{
    "name": "journey_management",
    "logo": "/assets/journey_management/images/journey-logo.svg",
    "title": "JourneyGuard",
    "route": "/app/journey-management",
}]
```

Adds a tile to the Frappe app switcher that opens the Journey Management workspace at `/app/journey-management`. There is no `has_permission` callback, so every desk user sees the tile. The traveller portal is not linked from here; it lives at `/journeyguard` (see [Website route rules](#website-route-rules)).

## Fixtures

```python
fixtures = [
    {"doctype": "Role", "filters": [["name", "in", [
        "Traveler", "TRM Manager", "Journey Security Officer",
        "Journey Manager", "Journey HR Manager", "Journey Executive"]]]},
    {"doctype": "Workflow", "filters": [["name", "in", ["Incident Management", "Journey Approval"]]]},
]
```

`bench export-fixtures` writes these to `fixtures/role.json` and `fixtures/workflow.json`; `bench migrate` imports them. In the shipped source both files contain `[]` (two bytes), so **migrating installs no roles and no workflows**. The workflow definitions sit in files that the fixture mechanism does not read:

| File | State |
|---|---|
| `fixtures/incident_management_workflow.json` | The Incident Management workflow (states Open, In Progress, Escalated, Resolved, Closed; transitions for `Journey Security Officer` and `TRM Manager`). Must be imported by hand: `bench --site <site> import-doc apps/journey_management/journey_management/fixtures/incident_management_workflow.json` |
| `fixtures/incident_management_workflow.json.bak` | Same size as the file above (3477 bytes) |
| `fixtures/journey_approval_workflow.json.bak` | The Journey Approval workflow, only as a `.bak`; `INSTALL.md` tells the installer to import it manually |

Creating the six roles is likewise manual (or via the Role list): `utils/setup.py:create_journey_guard_roles` would create them but is not called, and it creates `Security Officer` rather than `Journey Security Officer` (see [Architecture](./architecture.md#roles-in-code-versus-roles-in-permissions)). On the sandbox the Incident Management workflow is active; no workflow exists for Journey Plan. See [Roles and permissions](../getting-started/roles-and-permissions.md) and [Risk-tiered approval](../workflows/risk-tiered-approval.md).

## Document events

```python
doc_events = {
    "Journey Plan": {
        "on_update": [
            "journey_management.api.tracking.on_journey_plan_update",
            "journey_management.api.post_journey.on_journey_complete",
        ],
    }
}
```

Both handlers fire on every save of a Journey Plan (`on_update` also fires for submit and for updates after submit) and both act only on the transition of `journey_status` into `Completed`, detected with `doc.get_doc_before_save()`.

| Handler | What it does on the transition |
|---|---|
| `tracking.on_journey_plan_update(doc, method)` | Enqueues `tracking._create_post_journey_review_task` on the `short` queue (`now=frappe.flags.in_test`, so tests run it inline). The task inserts a **ToDo** (priority Medium, description `Post-journey review required for Journey Plan: <name>`, owner the first user holding `TRM Manager`, else `Administrator`). It has no existence check. |
| `post_journey.on_journey_complete(doc, method=None)` | Skips if a ToDo for the journey whose description matches `%Post-Journey Review%` already exists. Otherwise inserts a ToDo (allocated to the first `TRM Manager` user, due in 3 days), a Comment `Journey completed. Post-journey review scheduled.`, and appends one **Corrective Action Item** row (`Review incident: <type> (Severity: <severity>). <first 200 characters of the description>`, due in 14 days, status Open) to every submitted Incident Report of the journey that does not already have a row starting with `Review incident:`. |

The two handlers do not know about each other, so a completion can produce two review ToDos (one from each). [INFERENCE: from reading the two code paths; the sandbox record for the completed journey `JG-JP-2026-00019` no longer shows a ToDo, so this was not reproduced.] Details of the business process are in [Incident management and post-journey review](../workflows/incident-management-and-post-journey-review.md); the status model is in [Status field model](./status-fields.md).

There are no `validate`, `on_submit` or `before_save` hooks registered through `hooks.py`; those run from the controllers (`journey_plan.py`: `before_save` builds the title, `on_submit` creates the Risk Assessment).

## Scheduler events

```python
scheduler_events = {
    "daily": [
        "journey_management.tasks.sync_risk_intelligence",
        "journey_management.tasks.check_expiring_journeys",
    ],
    "cron": {
        "*/15 * * * *": ["journey_management.api.tracking.check_overdue_checkins"],
    },
}
```

| Job | Schedule | Behaviour |
|---|---|---|
| `tasks.sync_risk_intelligence` | Daily | Calls the provider chosen in [Travel Policy](../reference/travel-policy.md) `risk_intelligence_provider`. For every Destination Risk Profile with `docstatus != 2` and a `country`, fetches city risk when the profile has a `city`, otherwise country risk, and updates only the six `*_score` fields that changed. Errors per profile are logged as `Risk Sync Failed: <profile>` and do not stop the run. Verified on the sandbox: last runs `Complete`. See [Destination risk intelligence](../workflows/destination-risk-intelligence.md). |
| `tasks.check_expiring_journeys` | Daily | Intended to add a Comment to submitted `In Progress` journeys ending within two days. **Known issue:** it filters on and reads `end_date`, which is not a column of `tabJourney Plan` (the field is `return_date`), so every run fails with `Unknown column 'end_date' in 'SELECT'`. The sandbox Scheduled Job Log shows consecutive daily `Failed` entries. |
| `api.tracking.check_overdue_checkins` | Every 15 minutes | Emails and SMS to `TRM Manager` and `Security Officer` for overdue check-ins, with escalation. **Known issue:** its first statement (`_get_grace_period_minutes`) selects `grace_period_minutes` and `escalation_delay_minutes` from Alert Configuration, but the DocType has `escalation_minutes` and no grace field, so the job fails with `Unknown column 'grace_period_minutes' in 'SELECT'` before checking any journey. Algorithm in [Check-ins and geofence tracking](./check-ins-and-geofences.md#overdue-check-ins). |

The three jobs are registered as Scheduled Job Types by Frappe on migrate (verified on the sandbox: `frequency` Daily, Daily, Cron `*/15 * * * *`; none stopped). Monitor them in **Scheduled Job Log**. See [Scheduled jobs and queues](../administration/scheduled-jobs.md).

## Website route rules

```python
website_route_rules = [
    {"from_route": "/journeyguard/<path:app_path>", "to_route": "journeyguard"},
]
```

Every path under `/journeyguard/...` is rendered by the same `www/journeyguard` page. Without it, deep links such as `/journeyguard/journeys/JG-JP-2026-00021/checkin` would be 404s because the Vue router (HTML5 history mode with base `/journeyguard`) owns those URLs. `/journeyguard` itself is served by the `www` folder naturally. See [Traveller portal](./portal.md#entry-point).

## Install hook

```python
after_install = "journey_management.install.after_install"
```

`install.after_install` runs once at `bench install-app` and, in order:

1. Creates the **Travel Policy** single if missing, with weights 0.6 / 0.4, thresholds 20 / 40 / 60 / 80 and provider `Mock`.
2. Creates the **Push Notification Settings** single with push disabled.
3. Creates eight **Number Cards** and six **Dashboard Charts** (non-standard, owner `Administrator`) used by the workspace, skipping any that exist by name.
4. Commits and prints `JourneyGuard: Default settings created.`

| Number Card | Filter |
|---|---|
| Active Journeys | `status = In Progress`, `docstatus = 1` |
| High Risk Journeys | `overall_risk_rating in (High, Extreme)`, `docstatus = 1` |
| Open Incidents | Incident Report `status not in (Resolved, Closed)`, `docstatus = 1` |
| Pending Approvals | `status = Pending Approval` (see note) |
| Total Travelers | all Traveler Profiles |
| Risk Assessments | submitted Risk Assessments |
| Destination Profiles | all Destination Risk Profiles |
| Geofence Zones | `is_active = 1` |

Note: Journey Plan `status` has no option `Pending Approval` (its options are Draft, Approved, In Progress, Completed, Cancelled; `Pending Approval` is an option of `approval_status`), so the **Pending Approvals** card cannot count anything unless the data is changed outside the form. See [Status field model](./status-fields.md).

The six charts are Monthly Incidents, Journey Status Distribution (group by `status`), Risk Rating Distribution, Incident Severity Breakdown, Monthly Journey Plans and Risk Assessments Trend.

Because the hook runs only at install time, a site that installs the app and later loses a card must recreate it by hand; `create_workspace_cards()` can be called from a console to restore them idempotently.

## Not hooked (and what that means)

| Hook | State |
|---|---|
| `after_migrate`, `before_install` | Not set; migrating never re-creates defaults |
| `permission_query_conditions`, `has_permission` | Not set; row-level access relies on DocType role permissions only, plus the explicit check inside the API (see [API reference](./api-reference.md#access-rule-used-by-the-api)) |
| `app_include_js` / `app_include_css` | Commented out; the Desk pages carry their own JS and styles |
| `override_whitelisted_methods`, `override_doctype_class` | Not used |
| `jinja` | Not used |
| `website_context`, `portal_menu_items` | Not used; the portal is a standalone single-page app |
| `demo/setup_demo_data.py` | Not referenced by any hook; run it by hand when you want sample data |

## Adding a hook

Follow the existing patterns: put handlers in `api/` (document events) or `tasks.py` (scheduled jobs), reference them by their dotted path in `hooks.py`, then run `bench --site <site> migrate` so that Scheduled Job Types are synced and `bench restart` so that workers load the new code. See [Extending the app](./extending.md).
