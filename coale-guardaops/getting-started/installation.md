---
title: Installation
order: 10
---

How to install Coale GuardaOps on a Frappe bench, what the installer creates, and how to upgrade it. Everything on this page is taken from the app's `hooks.py`, `install.py`, `pyproject.toml` and `frontend/package.json`.

## Requirements

| Requirement | Detail |
|---|---|
| Frappe | v16 (`pyproject.toml` comments `frappe~=16.0.0`, managed by bench) |
| Required apps | `frappe`, `erpnext`, `hrms` (`required_apps` in `hooks.py`); install them on the site before the app |
| Python dependency | `langdetect>=1.0.9` (declared in `pyproject.toml`, installed with the app) |
| Python | 3.12 or newer (`requires-python = ">=3.12"`) |
| Node and yarn | Only to rebuild the web app; the repository ships a built bundle in `coale_guardaops/public/frontend` |
| Scheduler | Must be enabled; the app depends on six scheduled jobs |
| Workers | A worker on the `long` queue if you use automatic translation |

## Install

From the bench folder:

```bash
bench get-app <repository-url-of-coale_guardaops>
bench --site <site> install-app coale_guardaops
bench --site <site> migrate
bench --site <site> clear-cache
```

Use `bench get-app` with your own repository address or a local path. If `erpnext` and `hrms` are not yet on the site, install them first (`bench --site <site> install-app erpnext hrms`).

## What the installer creates

1. **Six roles** (`after_install` in `install.py`, created only if missing): `GuardForce Guard`, `GuardForce Site Supervisor`, `GuardForce Ops Manager`, `GuardForce Country Manager`, `GuardForce Regional Director`, `GuardForce Admin`.
2. **Fixtures** (`hooks.py`): every Role whose name starts with `GuardForce`, and four Custom Fields: `Employee-guardforce_details_section`, `Employee-gw_number`, `Employee-guard_rank` and `Attendance-face_verified`. See [Custom fields on stock DocTypes](../reference/custom-fields-on-stock-doctypes.md).
3. **DocTypes** of the module `GuardForce Operations`: 24 DocTypes (14 standalone, 10 child tables) listed in the [Reference](../reference/README.md), seven script reports, four dashboard charts, six number cards and the workspace.
4. **Scheduler entries** (`scheduler_events`): `detect_no_shows` every 15 minutes, `compute_daily_coverage` at 06:00, `auto_escalate_occurrences` and `retry_failed_translations` hourly, `flag_overdue_action_items` and `run_data_retention` daily. See [Scheduled jobs](../administration/scheduled-jobs.md).
5. **Document events**: `Employee.on_update` (kit provisioning), `Occurrence.on_update` and `Client Site.on_update` (translation). See [Hooks explained](../developer/hooks.md).
6. **A patch**: `coale_guardaops.patches.v1_1.backfill_translation_fields` copies existing Occurrence and Client Site free text into the English companion fields and queues French translations.
7. **Desk entries**: an entry on the Apps screen (route `/app/guardforce-operations`, shown to users passing `check_app_permission`), desktop icons for the workspace and an external link that opens `/guardaops`.
8. **A web route**: `website_route_rules` maps `/guardaops` and `/guardaops/<path>` to the page `guardaops`, which serves the Vue single-page app.

> The first Employee save after install can fail with `Unknown column default_warehouse` when a Guard Kit exists. See [Troubleshooting, known issue 2](../administration/troubleshooting.md#known-issues).

## Verify the install

1. Open `/app/guardforce-operations`. The workspace shows the shortcuts, six number cards and four charts.
2. Open **Role List** and search `GuardForce`: six roles.
3. Open an Employee: a **GuardForce Details** section with **GW Number** and **Guard Rank** exists.
4. Open `/guardaops` while logged in: the web app redirects to `/guardaops/dashboard`. When you are logged out it redirects to `/login?redirect-to=/guardaops`.
5. `bench --site <site> scheduler status` reports the scheduler as enabled.

![The workspace after install](../images/desk-workspace-01-guardforce-operations.png)

## Building the web app

The source is in `apps/coale_guardaops/frontend`. The build writes to `coale_guardaops/public/frontend` and copies the entry page to `coale_guardaops/www/guardaops.html`:

```bash
cd apps/coale_guardaops/frontend
yarn install
yarn build
```

`yarn build` runs `vite build --base=/assets/coale_guardaops/frontend/` followed by `copy-html-entry`. Then clear the cache. The `yarn dev` server listens on port 8082 and proxies `/app`, `/login`, `/api`, `/assets`, `/files` and `/private` to the bench web server. See [Developer: web frontend](../developer/web-frontend.md).

## Optional: demo data

`coale_guardaops/demo/setup_demo_data.py` creates sample client sites, kits, deployments, rosters, standby pools, asset issues and occurrences, and can remove them again:

```bash
bench --site <site> execute coale_guardaops.demo.setup_demo_data.execute
bench --site <site> execute coale_guardaops.demo.setup_demo_data.teardown
```

It reads existing employees and a shift type; run it on a test site only.

## Upgrade

1. Pull the new app version into `apps/coale_guardaops`.
2. `bench --site <site> migrate` (applies DocType changes, fixtures and patches).
3. Rebuild the web app if `frontend/` changed.
4. `bench --site <site> clear-cache` and restart workers.

A site that was not migrated after an update shows `Unknown column ...` errors; see [Troubleshooting](../administration/troubleshooting.md).

## Uninstall

`bench --site <site> uninstall-app coale_guardaops` removes the app's DocTypes and their data. The six roles and custom fields exported as fixtures are not documented as removed by the code; check the Role List and Customize Form afterwards. [Inference: standard Frappe uninstall behaviour; not run for this documentation.]
