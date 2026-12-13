---
title: Installation
order: 20
---

You install Nakhoda like any Frappe app, with one extra step: the web app at `/nakhoda` is a Vue build that is not committed to the repository, so you build it on the bench. This page covers the bench steps, what the install does to your site, the errors it can stop with, and what changes when you move a site from the previous Coale Insights fork.

Check the [requirements](requirements.md) first. The install refuses to continue on an unsupported Frappe or Insights version.

## Install on a bench

Run these from the bench directory. Replace `site1.local` with your site name.

1. Get stock Insights at a supported version (3.50 up to, but not including, 4.0), if the bench does not have it.

   ```bash
   bench get-app insights
   ```

2. Get Nakhoda.

   ```bash
   bench get-app https://github.com/Coale-Tech/nakhoda
   ```

3. Build the web app. The repository's root `package.json` defines `postinstall` as `yarn install --frozen-lockfile` in `frontend/` and `build` as `cd frontend && yarn build`. From `apps/nakhoda`:

   ```bash
   yarn install
   yarn build
   ```

   `yarn build` writes the build to `nakhoda/public/frontend/` and copies its `index.html` to `nakhoda/www/_nakhoda.html`. Both paths are in the repository's `.gitignore`, so a fresh checkout has neither. Without them `/nakhoda` has no page to serve.

4. Install the app on the site.

   ```bash
   bench --site site1.local install-app nakhoda
   ```

5. Run a migrate once. `install-app` does not run the `after_migrate` hooks, so the semantic model records and the column profile are created by the first migrate (or later, from the **Regenerate** button in the settings dialog).

   ```bash
   bench --site site1.local migrate
   ```

6. Link the built files into `sites/assets` and restart. The web app's HTML refers to `/assets/nakhoda/frontend/`.

   ```bash
   bench build --app nakhoda
   bench restart
   ```

> **Unverified:** Whether `bench get-app` or `bench build` runs the root `package.json` scripts for you depends on the bench version. This page runs `yarn install` and `yarn build` explicitly so it does not depend on that. A source comment in the web app says the built files are symlinked into `sites/assets/nakhoda/` on `bench build`; this page did not check that on a live bench.

## What the install does

| Step | What happens |
|---|---|
| Before install | Two checks run, one for the Frappe version and one for the Insights version. Either one stops the install with a message. |
| Sync | The app's DocTypes, the **Nakhoda** workspace and the Desk module are created. Roles named in the DocType permissions are created too (see [Roles and permissions](roles-and-permissions.md)). |
| After install | Nakhoda copies settings from the Coale Insights fork, if the site has them (see [Moving from the Coale Insights fork](#moving-from-the-coale-insights-fork)). On a fresh site there is nothing to copy and this does nothing. |
| First migrate | The semantic model and column profile refresh are queued on the `long` queue. The intelligence template updates sync. Frappe writes the `Nakhoda Analyst` Flow Agent if the site has an enabled Flow Model. |

The install also registers:

| Item | Detail |
|---|---|
| Apps screen tile | **Nakhoda**, linking to `/nakhoda`. |
| Web route | `/nakhoda` and every path below it serve the web app. A signed-out visitor is redirected to `/login` and returned to the page afterwards. |
| Desk workspace | **Nakhoda**, with shortcuts **Open Nakhoda**, **Verified Queries**, **Intelligence Templates** and **Settings** (the Nakhoda Settings record). |
| Scheduled jobs | Quota resets (daily), the semantic profile refresh (daily, long queue), a dashboard cache warm-up at 06:00 and 13:00, and a DuckDB copy rebuild at midnight. See [Administration](../administration/README.md). |

## Install errors

Both checks use `frappe.throw`, so the install stops and prints the message.

| Message | Cause | Fix |
|---|---|---|
| `Nakhoda needs Frappe 16.60 or newer (Frappe Flow); found {version}.` | The bench's Frappe is older than 16.60. | Upgrade Frappe. |
| `Nakhoda needs Frappe Insights 3.50 or newer 3.x; it is not installed.` | The `insights` package cannot be imported. | Run `bench get-app insights` at a 3.x version of 3.50 or newer, then install again. |
| `Nakhoda supports Frappe Insights >=3.50,<4; found {version}.` | Insights is installed but outside the range. | Move Insights to a supported version. |

Insights is installed before Nakhoda's checks run, so a failed install can leave Insights on the site.

## Moving from the Coale Insights fork

Nakhoda absorbs the intelligence features that earlier CoaleTech deployments ran in the "Coale Insights" fork of Frappe Insights. If a site ran the fork and now runs stock Insights plus Nakhoda, three things happen automatically.

| Step | What it does |
|---|---|
| Copy settings | Values of the fork's `Insights Settings` are copied into [Nakhoda Intelligence Settings](intelligence-settings.md), but only into fields that are empty or still at their default. Password fields are copied through Frappe's encrypted store, and only when the destination has no secret. `Insights Territory Geo Map` rows are re-parented if the destination has none. If either DocType is missing, the copy is skipped. It runs from the `after_install` hook and again as a patch, because `bench install-app` marks patches done without running them. |
| Migrate the AI provider fields | The patch `migrate_ai_provider_settings` maps the earlier `agent_provider` and `model_*` fields onto the per-provider fields of [Nakhoda Settings](settings.md). It sets **Enable AI** on when it wrote no provider, can be run twice safely, and deletes the old single values and the old password. |
| Strip stock DocTypes | The patch `strip_stock_doctypes` deletes the records of nine `Nakhoda`-module DocTypes that stock Insights now owns: Nakhoda Dashboard Chart, Table Import Log, Chart, Dashboard, Query, Workbook, Folder, Table and Data Source. |

The strip patch refuses to run, and the migrate stops, if any of those nine tables holds rows:

```
Refusing to strip DocTypes that hold rows (SPEC assumption 2): <list of DocTypes>
```

Nakhoda assumes no site has data in them. If you see this message, export the rows you need and empty the tables before you migrate again.

Stock Insights has a patch, `check_legacy_v2_data_before_upgrade`, that counts rows in `tabInsights Query`. A site from the fork has no such table, so the migrate would stop with a `ProgrammingError 1146`. Nakhoda's `before_migrate` hook records that patch as done when the table is absent. A site that has the table still runs the real check.

> **Unverified:** This section describes the patches as written. It did not run them against a site that has the fork's data.

## Next

Continue with [First run](first-run.md).
