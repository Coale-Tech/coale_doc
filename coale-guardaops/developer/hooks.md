---
title: Hooks explained
order: 20
---

Every entry in `coale_guardaops/hooks.py`, what it does and what to know before changing it. The file is 73 lines; nothing is omitted below.

## App identity

| Hook | Value | Notes |
|---|---|---|
| `app_name` | `coale_guardaops` | Python package name. |
| `app_title` | the product's older display name | Shown in the Apps screen title and in some web and Android labels. The Desk workspace is titled **GuardForce Operations**. |
| `app_publisher`, `app_email`, `app_license` | CoaleTech, the publisher contact address, MIT | |
| `required_apps` | `frappe`, `erpnext`, `hrms` | Install order is enforced by bench. |
| `app_logo_url` | `/assets/coale_guardaops/images/logo.svg` | |
| `add_to_apps_screen` | one entry routing to `/app/guardforce-operations` | `has_permission` is `coale_guardaops.utils.check_app_permission`: true for Administrator, or any user holding System Manager or one of the six GuardForce roles. A user without them does not see the tile; direct URLs still follow DocType permissions. |

## Desk assets

| Hook | Value |
|---|---|
| `app_include_css` | `/assets/coale_guardaops/css/coale_guardaops.css` (brand colours and form styling, 200 lines) |
| `app_include_js` | `/assets/coale_guardaops/js/coale_guardaops.js` (137 lines): list view indicators for Guard Deployment, Occurrence, Client Site, Roster Schedule, Guard Asset Issue, Guard Face Enrollment, Offline Sync Log and Biometric Consent, plus the helper object `frappe.guardaops` |

These are loaded on every Desk page, so a JavaScript error here affects the whole Desk. After editing run the asset build and clear the browser cache.

## Fixtures

```python
fixtures = [
    {"dt": "Role", "filters": [["name", "like", "GuardForce%"]]},
    {"dt": "Custom Field", "filters": [["name", "in", [
        "Employee-guardforce_details_section",
        "Employee-gw_number",
        "Employee-guard_rank",
        "Attendance-face_verified",
    ]]]},
]
```

`bench export-fixtures` writes the fixtures to `coale_guardaops/fixtures/`; the repository currently holds only `custom_field.json` there, so the roles come from `after_install` rather than a Role fixture file. Only these four custom fields are exported; adding one means adding its name here. Fields are described in [Custom fields on stock DocTypes](../reference/custom-fields-on-stock-doctypes.md). 

## Scheduler events

```python
scheduler_events = {
    "cron": {
        "*/15 * * * *": ["coale_guardaops.tasks.detect_no_shows"],
        "0 6 * * *":   ["coale_guardaops.tasks.compute_daily_coverage"],
    },
    "hourly": [
        "coale_guardaops.tasks.auto_escalate_occurrences",
        "coale_guardaops.utils.translation.retry_failed_translations",
    ],
    "daily": [
        "coale_guardaops.tasks.flag_overdue_action_items",
        "coale_guardaops.api.retention.run_data_retention",
    ],
}
```

Behaviour of each is described in [Scheduled jobs](../administration/scheduled-jobs.md). Notes for developers:

- Each function takes no arguments and runs in the scheduler's context as Administrator.
- `detect_no_shows` and the escalation/overdue jobs call `frappe.db.commit()` themselves.
- To add a long job use `"daily_long"` or `"hourly_long"` rather than `daily`/`hourly`.

## Document events

| DocType | Event | Handler | Effect |
|---|---|---|---|
| Employee | `on_update` | `coale_guardaops.events.employee.on_update` | For an Active employee without an Issued Guard Asset Issue, creates a Material Request for a [Guard Kit](../reference/guard-kit.md). Currently fails on the Company `default_warehouse` lookup (see [Troubleshooting](../administration/troubleshooting.md#known-issues)). |
| Occurrence | `on_update` | `coale_guardaops.utils.translation.enqueue_translation` | Queues EN/FR translation of `description` and `resolution_notes` when changed. |
| Client Site | `on_update` | `coale_guardaops.utils.translation.enqueue_translation` | Queues translation of `special_requirements` when changed. |

Both handlers have the signature `(doc, method)`. DocType-controller events (`validate`, `after_insert`, ...) are in the controller classes of the DocTypes, not in `hooks.py`.

## After install

`after_install = "coale_guardaops.install.after_install"` creates the six roles if absent (`GuardForce Guard`, `GuardForce Site Supervisor`, `GuardForce Ops Manager`, `GuardForce Country Manager`, `GuardForce Regional Director`, `GuardForce Admin`) and commits.

## Website route rules

```python
website_route_rules = [
    {"from_route": "/guardaops/<path:app_path>", "to_route": "guardaops"},
    {"from_route": "/guardaops", "to_route": "guardaops"},
]
```

Every URL under `/guardaops` renders the page `coale_guardaops/www/guardaops.html` with the context from `www/guardaops.py`, which sets `no_cache = 1`, commits (to persist the session), and passes `csrf_token`, `frappe_user` and a small `boot` object. The Vue router (history mode, base `/guardaops`) then takes over in the browser. A guest is redirected to `/login?redirect-to=/guardaops` by the router guard.

## Patches

`patches.txt` contains one line, `coale_guardaops.patches.v1_1.backfill_translation_fields`, with no `[pre_model_sync]` or `[post_model_sync]` heading; it runs once when the site is migrated. See [Translation](../administration/translation.md).

## What the app does not hook

There are no `permission_query_conditions`, `has_permission` hooks, `override_doctype_class`, `override_whitelisted_methods`, `on_session_creation`, `boot_session` or `after_migrate` entries. Nothing in the app extends stock DocType controllers other than the Employee event above.

## Related

- [Architecture and data flow](architecture.md), [Extending and testing](extending.md)
