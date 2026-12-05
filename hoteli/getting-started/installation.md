---
title: Installation
order: 10
---

Hoteli is a Frappe app. It runs on a Frappe/ERPNext bench and adds the hotel DocTypes, the Hotel web app (a Vue single-page application served at `/Hotel`) and the scheduled jobs described in [Scheduled jobs](../administration/scheduled-jobs.md). This page lists what must be in place before you install it and the commands to add it to a site.

## Requirements

| Requirement | Version or detail |
|---|---|
| Python | 3.14 or later (`requires-python = ">=3.14"` in `pyproject.toml`). |
| Frappe Framework | 16.5.1 or later, below 17. |
| ERPNext | 16.5.1 or later, below 17. Imported throughout the app (invoices, stock, POS, accounts). |
| HRMS | 16.5.1 or later, below 17. Used for Salary Slip, Attendance, Shift Type, Additional Salary and the Staff Account Deduction salary component. |
| `tax_integration` | The CoaleTech KRA eTIMS app. Required because Hoteli's fixtures add a table field to its **KRA Device Logs** DocType; see [Custom fields](../reference/custom-fields.md). |
| `pycups` | Installed automatically with the app (`pycups~=2.0`). It needs the CUPS development headers (`libcups`) to build. Only used for server-side kitchen and bar ticket printing. |
| Node.js and Yarn | Only to rebuild the Hotel web app from source. A built copy ships in `hoteli/public/Hotel`. |

The `required_apps` list in `hooks.py` is `erpnext`, `hrms`, `tax_integration`: Frappe refuses to install Hoteli on a site that lacks them.

M-Pesa payment reconciliation uses the separate **frappe_mpsa_payments** app. It is *not* a required app. Without it everything else works, and the M-Pesa functions answer `M-Pesa payments require the frappe_mpsa_payments app to be installed`. See [Troubleshooting](../administration/troubleshooting.md).

## Install on a bench

Run these commands from the bench directory. Replace `<site>` with your site name and `<git-url>` with the repository you were given.

```bash
bench get-app <git-url> --branch main      # fetch hoteli (also fetches its Python dependencies)
bench --site <site> install-app erpnext    # skip the apps that are already installed
bench --site <site> install-app hrms
bench --site <site> install-app tax_integration
bench --site <site> install-app hoteli
bench --site <site> migrate
bench build --app hoteli
bench restart
```

During `install-app` Hoteli runs its `after_install` step, which:

1. creates the roles **Restaurant Manager**, **Restaurant Staff**, **Kitchen Staff**, **Restaurant Cashier**, **Housekeeping** and **Housekeeping Supervisor**, and the role **Can Request Item** (without desk access);
2. adds the custom field `is_housekeeping_item` (label *Is Housekeeping Item*) to **Item**.

The migration then loads the fixtures (custom fields, property setters, three print formats, the `POS Profile Kitchen Section` DocType and the `Staff Account Deduction` salary component) and runs the patches listed in `patches.txt`; see [Hooks and configuration](../developer/hooks-and-configuration.md).

## Open the app

- **Desk**: sign in at `https://<site>/desk` and open the **Hotel** workspace.

  ![The Hotel workspace in Desk](../images/hotel-workspace-01-desk-workspace.png)

- **Hotel web app**: browse to `https://<site>/Hotel`. A visitor who is not signed in is redirected to the login page and brought back to the page they asked for. See [Hotel web app](hotel-app-access.md).

## Rebuild the Hotel web app (developers only)

The web app source is in `apps/hoteli/Hotel`. After you change it:

```bash
cd apps/hoteli/Hotel
yarn install
yarn build
```

`yarn build` runs `vite build --base=/assets/hoteli/Hotel/` and then copies the generated `index.html` to `hoteli/www/Hotel.html`, which is the page Frappe serves at `/Hotel`. Run `bench build --app hoteli` (or `bench clear-cache` and restart) so that the new files are served. `yarn dev` starts the Vite development server with a proxy to the bench. See [Architecture](../developer/architecture.md).

## Scheduler and workers

Several features depend on Frappe's scheduler: the nightly Daily Operations Report, the morning e-mail, daily housekeeping tasks, automatic stay extension and scheduled stock takes. Make sure the scheduler is enabled for the site (`bench --site <site> scheduler enable`) and that a worker is running (`bench start` in development, the supervisor workers in production).

## Verify the installation

1. `bench --site <site> list-apps` shows `hoteli`.
2. In Desk, the **Hotel** workspace opens and shows the shortcuts *Reservations*, *Guests* and *Rooms*.
3. `https://<site>/Hotel` shows the Hoteli login or home page.
4. In Desk, open **Role List** and check that *Restaurant Manager* and *Housekeeping* exist.

Next: [First-run checklist](first-run-checklist.md).
