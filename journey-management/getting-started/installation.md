---
title: Installation
order: 10
---

This page installs Journey Management on a bench and checks that the install worked. It follows the app's own `INSTALL.md`, corrected where that file does not match what the code and Frappe do (each correction is marked **Correction**).

## Goal

A site with the app installed, the default Travel Policy and Push Notification Settings records created, the workspace cards and charts created, the traveller portal built, and the two workflows (Incident Management, Journey Approval) imported.

## Prerequisites

| Requirement | Source |
|---|---|
| Frappe v16 or later | `INSTALL.md`; the sandbox runs Frappe 16.26.3 |
| ERPNext installed on the site | `hooks.py`: `required_apps = ["frappe/erpnext", "frappe/hrms"]` |
| HRMS installed on the site | same. The [Training Compliance](../reports/training-compliance.md) report reads the HRMS Training Event DocTypes, and the security team on a journey is made of HRMS **Employee** records |
| Node.js 18+ and Yarn (only to rebuild the portal) | `INSTALL.md` |
| Python 3.12+ | `INSTALL.md` |
| System Manager access on the site and shell access to the bench | needed for `bench` commands |

The app's `README.md` shows the installation branch as `--branch version-16`.

## Steps

### 1. Get the app

From the bench directory:

```bash
bench get-app journey_management <repo-url> --branch version-16
```

`<repo-url>` is the git URL of the app repository. The branch is the one named in the app's README.

### 2. Install it on the site

```bash
bench --site <site-name> install-app journey_management
```

`hooks.py` registers `after_install = "journey_management.install.after_install"`. The hook runs these steps in order and prints `JourneyGuard: Default settings created.` and `JourneyGuard: Workspace cards and charts created.`:

| Created | Details |
|---|---|
| **Travel Policy** (single record) | Destination weight 0.6, traveller weight 0.4, thresholds 20 / 40 / 60 / 80, provider `Mock`. Policy Name, Policy Version, Effective Date and Risk Appetite are not set by the hook: on the sandbox the API returns an empty policy name and the effective date `0001-01-01`. These four fields are mandatory on the form, so fill them in before you save the policy for the first time |
| **Push Notification Settings** (single record) | Push disabled (`enable_push_notifications` = 0) |
| 8 **Number Cards** | Active Journeys, High Risk Journeys, Open Incidents, Pending Approvals, Total Travelers, Risk Assessments, Destination Profiles, Geofence Zones. Created with `is_standard = 0`, module Journey Management, only if a card of that name does not exist |
| 6 **Dashboard Charts** | Monthly Incidents, Journey Status Distribution, Risk Rating Distribution, Incident Severity Breakdown, Monthly Journey Plans, Risk Assessments Trend |

The Desk workspace, the two Desk pages (TRM Command Center, Compliance Dashboard), the seven reports and the roles used in DocType permissions come with the app files and are created by the normal migrate step.

> **Roles.** `install.py` does not create roles. Frappe creates a Role record for every role named in a DocType permission table when the DocType is synced, so `TRM Manager`, `Journey Security Officer`, `Security Officer`, `Journey Manager`, `Journey HR Manager` and `Journey Executive` exist after install. The role **`Traveler` is created by nothing that runs**: the `hooks.py` fixture filter that lists it matches an empty `fixtures/role.json`, `utils/setup.py:create_journey_guard_roles` is never called, and no DocType permission names it. On the sandbox `Role` has no `Traveler` record. See [Roles and permissions](./roles-and-permissions.md).

### 3. Migrate

```bash
bench --site <site-name> migrate
bench --site <site-name> clear-cache
```

`patches.txt` is empty, so migrate only syncs DocTypes, reports, pages, the workspace and the scheduled jobs. The three scheduled jobs of the app are created as **Scheduled Job Type** records at this point (see [Scheduled jobs](../administration/scheduled-jobs.md)).

### 4. Build the traveller portal (only when you change the front end)

The repository already contains the production build in `journey_management/public/frontend/` and `journey_management/www/journeyguard.html`. A rebuild is needed only if you changed the Vue sources:

```bash
cd apps/journey_management/frontend
yarn install
yarn build
cd ../../..
bench build --app journey_management
```

`yarn build` runs `vite build --base=/assets/journey_management/frontend/` and then copies the built `index.html` over `www/journeyguard.html`. If `/journeyguard` returns 404 or shows stale assets, run `bench build --app journey_management` and `bench --site <site-name> clear-cache` (the app's own troubleshooting table gives the same advice).

### 5. Import the workflows

The two workflows are **not** loaded automatically. `hooks.py` lists `Workflow` in `fixtures`, but the shipped `fixtures/workflow.json` contains only `[]`, so nothing is imported on migrate. The workflow definitions are in `journey_management/fixtures/`:

| File | Workflow | Document type |
|---|---|---|
| `incident_management_workflow.json` (and an identical `.json.bak`) | Incident Management | Incident Report |
| `journey_approval_workflow.json.bak` | Journey Approval | Journey Plan |

> **Correction.** `INSTALL.md` tells you to run `bench import-doc` on the two `.json.bak` files. Frappe's `import_doc` accepts only files ending in `.json` and raises `NotImplementedError: Only .json files can be imported` for anything else (`frappe/core/doctype/data_import/data_import.py`, `import_doc`). Copy the file to a `.json` name first:

```bash
cd <bench-directory>
bench --site <site-name> import-doc \
  apps/journey_management/journey_management/fixtures/incident_management_workflow.json

cp apps/journey_management/journey_management/fixtures/journey_approval_workflow.json.bak \
   /tmp/journey_approval_workflow.json
bench --site <site-name> import-doc /tmp/journey_approval_workflow.json
```

`import-doc` resolves a path relative to the bench `sites` folder and then to its parent, so the `apps/...` path above works from the bench directory. Importing a workflow sets its `is_active` flag as stored in the file (both are `1`).

> **Read before you import Journey Approval.** The workflow drives the Journey Plan field `approval_status`, and its transition conditions test `doc.overall_risk_rating`, which only exists after the journey has been submitted. Read [Risk-tiered approval](../workflows/risk-tiered-approval.md) first. On the sandbox it is not active for Journey Plans; only Incident Management is.

> **Unverified:** the import commands above were derived from the Frappe source and the files. The sandbox had the Incident Management workflow imported by hand earlier, so this exact sequence was not run end to end.

### 6. Enable the scheduler and a worker

The scheduled jobs and the background tasks need the scheduler and a worker:

```bash
bench --site <site-name> enable-scheduler
bench start        # development; production uses the supervisor worker and schedule processes
```

## Verify the installation

1. **Desk → Journey Management** (`/app/journey-management`) opens the workspace.

   ![Journey Management workspace](../images/workspace-journey-management-01-overview.png)

2. **Desk → Travel Policy** opens a record with the weights 0.6 / 0.4 and the thresholds 20 / 40 / 60 / 80.
3. **Desk → Push Notification Settings** shows push disabled.
4. **Desk → Scheduled Job Type**, filter *Method* starts with `journey_management`: three rows (`sync_risk_intelligence`, `check_expiring_journeys`, `check_overdue_checkins`).
5. **Desk → Workflow**: `Incident Management` (document type Incident Report) and, if you imported it, `Journey Approval`.
6. Open `/journeyguard` in a browser. A signed-out visitor is redirected to `/login` (see [Traveller portal access](./traveller-portal-access.md)).

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| `NotImplementedError: Only .json files can be imported` | Importing a `.json.bak` file as `INSTALL.md` says | Copy to a `.json` file, as in step 5 |
| Workflows missing | Fixtures are empty (`fixtures/workflow.json` is `[]`) | Import by hand (step 5) |
| `/journeyguard` is 404 or shows an old build | Assets not built or cache stale | `bench build --app journey_management`, `bench --site <site-name> clear-cache` |
| Saving the Travel Policy fails with a mandatory-field message | `after_install` leaves Policy Name, Version, Effective Date and Risk Appetite empty | Fill them in |
| `Destination Risk Weight and Traveler Risk Weight must sum to 1.0` | The two weights do not add to 1 (tolerance 0.01) | Correct the weights (the app's own table says "Risk scores not updating: verify Travel Policy risk weights sum to 1.0") |
| Scheduled jobs never run | Scheduler disabled or no worker | `bench --site <site-name> enable-scheduler`; start workers |
| Fixtures not exporting after you changed a role or workflow | Fixture export is a separate step | `bench --site <site-name> export-fixtures --app journey_management` |

## Next

[Settings and configuration](./settings.md) · [Roles and permissions](./roles-and-permissions.md) · [First-run checklist](./first-run-checklist.md)
