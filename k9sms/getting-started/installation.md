---
title: Installation
order: 10
---

K9 Management System is a standard Frappe app named `k9sms`. This page lists what it needs, how to install it, and what installation and the first migrate create on the site.

## Requirements

| Requirement | Source |
|-------------|--------|
| Frappe, ERPNext and HRMS on the same site | `required_apps = ["frappe", "erpnext", "hrms"]` in `hooks.py` |
| Branch `16` of the repository | app `README.md` (`bench get-app $URL_OF_THIS_REPO --branch 16`) |
| An ERPNext company and a fiscal year covering today's date | Needed for stock (the Feeding Log creates a Stock Entry) and by the daily stock check, which skips itself when no Company or Fiscal Year exists |
| Node and yarn | Only to rebuild the Vue frontend; the repository already contains a built bundle in `k9sms/public/frontend` |

## Install

From the bench directory:

```bash
bench get-app $URL_OF_THIS_REPO --branch 16
bench --site <site> install-app k9sms
bench --site <site> migrate
```

The install hook `k9sms.install.after_install` only shows the message **K9 Management System installed successfully!**; it creates no data. Everything the app ships is created by `migrate`:

| What | How it is created | Content |
|------|-------------------|---------|
| Nine K9 roles | Patch `k9sms.patches.create_k9_roles` (listed under `[pre_model_sync]` in `patches.txt`) and the `Role` fixture | K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Veterinarian, K9 Quartermaster, K9 Handler, K9 Kennel Technician, K9 Legal, K9 Auditor |
| Reference data | Files in the app `fixtures/` folder | 5 breeds, 5 vaccine types, 5 specializations, 17 scent types, 3 training program templates |
| Two workflows | `fixtures/workflow.json` | K9 Incident Report Workflow, K9 Medical Leave Workflow |
| Four notifications | `fixtures/notification.json` | K9 Certification Expiring, K9 Vaccination Due, K9 Incident Report Submitted, K9 Weight Alert |
| Six scheduled jobs | `fixtures/scheduled_job_type.json` | See [System settings](system-settings.md#what-reads-the-settings) and the administration section |
| Five workspaces | `workspace/` and `workspace_sidebar/` | K9 Management, K9 Operations, K9 Health, K9 Training, K9 Logistics |
| Feeding Log stock settings | Patch script `migrate_stock_entry_improvements.py` in the Feeding Log folder, run manually with `bench execute k9sms.k9_logistics.doctype.k9_feeding_log.migrate_stock_entry_improvements.execute` (it is not listed in `patches.txt`) | Creates Custom Fields on Frappe's `System Settings`: `k9_stock_entry_max_retries` (default 3) and `k9_stock_entry_retry_delay` (default 2 seconds). The Feeding Log code reads them when it submits a Stock Entry; run the script once on every site. |

The reference data created here is listed per DocType in the reference section.

## App entry points

| Entry | Value |
|-------|-------|
| Desk home (`app_home`) | `/desk/k9-management` |
| Apps screen tile | **K9 Management System**, route `/desk/k9-management`, shown only to users for whom `k9sms.utils.check_app_permission` is true |
| Frontend | `/k9sms` (a website route rule maps `/k9sms/<path>` to the `k9sms` page) |

`check_app_permission` returns true for Administrator, rejects Website Users, and otherwise requires at least one of: System Manager and the nine K9 roles.

## Rebuilding the frontend

The Vue app lives in `apps/k9sms/frontend`. After a change:

```bash
cd apps/k9sms/frontend
yarn install
yarn build        # vite build --base=/assets/k9sms/frontend/ && copy index.html to ../k9sms/www/k9sms.html
bench build --app k9sms
```

`yarn dev` starts the Vite dev server for development.

## Verifying the install

1. Sign in as a user with the **K9 System Manager** role and open `/desk/k9-management`. The workspace shows the Profiles, Masters, Reports and Setup groups.
2. Open the Role list and filter on `K9`. Nine roles should exist (see below for the screenshot).
3. Open **K9 System Settings**; it should load with the defaults documented in [System settings](system-settings.md).

![Role list filtered to the K9 roles](../images/roles-and-permissions-01-role-list.png)
