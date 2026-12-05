---
title: Upgrades and patches
order: 30
---

Updating Education Kenya runs a fixed list of one-time patches, then a set of steps that run after every migrate. This page explains both, lists each patch with its purpose, and gives a checklist for the day you update.

## How an update runs

An update is `bench update`, or `bench get-app` for a specific branch followed by a migrate. The step that changes your data is `bench --site <site> migrate`. It runs in this order:

| Step | What happens |
|---|---|
| 1. Patches, `pre_model_sync` list | Run before DocTypes are changed. Used to move data out of fields that are about to disappear. |
| 2. DocType sync | Frappe updates every DocType from the app files. |
| 3. Patches, `post_model_sync` list | Run after the new DocType columns exist. |
| 4. Scheduled jobs sync | New jobs from the app are added and jobs the app no longer lists are removed. Your **Stopped** setting on a job is kept. See [Scheduled jobs](scheduled-jobs.md). |
| 5. Fixtures sync | The Custom Sidebar and the CBC Pathway Placement workflow are re-imported. Local edits to them are overwritten. See [Fixtures and seed data](fixtures-and-seed-data.md). |
| 6. `after_migrate` | The app's own setup runs again; see below. |

Each patch runs once per site. Frappe records it in **Patch Log** (`/desk/patch-log`) and does not run it again. A new install does not run the patches. It marks every patch as done, because the install code already creates the current data.

## What runs after every migrate

`after_migrate` runs these steps on every migrate, so a run on an up-to-date site changes nothing:

| Step | Effect |
|---|---|
| Create roles | Adds any of the nine app roles that are missing. |
| Create custom fields | Adds a Custom Field only when it does not exist. It never changes a field that is already there. |
| Seed reference data | Restores the `CBC Performance Levels` grading scale, the Meal Types and the Student Categories when missing. |
| School operations setup | Adds the identifier, library, timetable, parent, bursary, collection, pathway, teaching and messaging fields, workflows and permissions. Existing workflows with the app's names are updated to the shipped version. The `Fee Payment SMS` notification is only created when missing, so your edits to it stay. |
| Education home merge | Rebuilds the Education Home cards, charts and shortcuts from the app's definition. |

It does not re-create CBC levels, counties or MoE return templates, and it does not restore ones you deleted. Custom Permission rows that the app grants are added if missing and are not removed.

## Patch list

Patches live in `frappe_education_kenya/patches/` and are listed in `patches.txt`.

### Before the DocType sync

| Patch | Purpose |
|---|---|
| `retire_runtime_navigation` | Removes the old navigation the app used to inject at runtime: Kenya cards, charts, shortcuts and card breaks on the Education workspace, non-standard Number Cards and Charts, and the old `Kenya Education` workspace, workspace sidebar and desktop icon. |
| `consolidate_academic_year_setting` | Copies the current academic year and term from the old Education Kenya Settings to Education Settings, only where those fields are empty. |
| `merge_student_settings_into_kenya_settings` | Moves values and table rows from the old CBC Student Settings into Education Kenya Settings. |
| `move_communications_settings_to_education_settings` | Moves the pledge reminder days, pledge reminders switch and scheduled messages switch to Education Settings. |
| `move_kenya_settings_to_education_settings` | Moves every field of the old Education Kenya Settings to a `kenya_` field on Education Settings, re-parents its three child tables, deletes the old settings rows and places the Communications tab after the transport item. |

### After the DocType sync

| Patch | Purpose |
|---|---|
| `create_custom_fields_on_student` | Creates the Kenya custom fields on Student and the other Education DocTypes. |
| `seed_cbc_curriculum_data` | Seeds the 50 CBC Learning Areas. |
| `remove_parallel_assessment_fee_doctypes` | Drops the retired CBC Assessment Result, CBC Assessment Learning Outcome, CBC Assessment and CBC Fee Component DocTypes when they hold no rows. A non-empty DocType is skipped and the skip is logged. |
| `convert_transport_term_fee_to_fares` | Turns each route's old term fee into a `Two Way` fare. The old column is never dropped. |
| `rename_full_boarder_status` | Renames the Student boarder status `Boarder (Full)` to `Boarder` on Student records and in the Custom Field options. |
| `remove_unused_fee_settings` | Deletes the stored values of the retired CBC Fee Settings. |

## Before you update

1. Take a backup that includes files: `bench --site <site> backup --with-files`. Backups are written to `sites/<site>/private/backups/`. Copy them off the server.
2. Read the app's `CHANGELOG.md` for the version you are moving to.
3. If you edited the Custom Sidebar `Education Kenya Navigation`, the `CBC Pathway Placement` workflow or any other workflow that the app ships, save a copy under another name. A migrate replaces the shipped versions.
4. Check that no import, timetable generation or bulk invoicing is running.
5. If you use `Transport Route` fares, check that every route with an old term fee has no conflicting `Two Way` fare. The conversion patch stops with `Legacy fare conflicts with the baseline for route <route>.` otherwise.
6. For a version jump, run the update on a copy of the site first. Restore the backup into a test site with `bench --site <test-site> restore <backup file>` and migrate it there.

## Run the update

```
bench update
```

To update only this app, pull the new version, then run the migrate yourself:

```
bench --site <site> migrate
bench --site <site> clear-cache
```

Then restart the processes (`bench restart`, or restart the supervisor and web services on a production host).

## After you update

| Check | How |
|---|---|
| Patches applied | Open **Patch Log**, search for `frappe_education_kenya` and check that each patch in the list above is present. |
| Scheduler jobs | Open **Scheduled Job Type**, filter **Method** by `frappe_education_kenya` and check eight jobs, none unexpectedly stopped. |
| Settings kept | Open **Education Settings** and check the School, Students, Finance and Communications tabs. |
| Error Log | Open **Error Log** and look for entries dated after the migrate, especially `Frappe Education Kenya installation failed`. |
| Navigation | Open the Education workspace and check the cards and charts. |
| Roles and workflows | Open one document of each approval workflow (scheme, lesson plan, exam paper, bursary award, electronic collection) and check that the actions appear for the right role. |
| Tests | A developer can run the app's tests on a test site. See [Testing](../developer/testing.md). |

## If something goes wrong

| Problem | What to do |
|---|---|
| A patch raises an error and the migrate stops | Frappe prints the patch name and the error. Fix the cause in your data, then run `bench --site <site> migrate` again; patches that completed are not repeated. |
| `Legacy fare conflicts with the baseline for route <route>.` | Open that Transport Route, compare the `Two Way` fare with the old term fee and make them match or remove the extra fare, then migrate again. See [Transport](../workflows/transport.md). |
| `Skipped dropping non-empty DocType` in the log | One of the retired assessment or fee DocTypes holds rows. The patch left it alone. Review the rows and delete the DocType yourself if you do not need them. |
| An edit you made to a workflow or the sidebar is gone | A migrate replaced it with the shipped version. Restore it from your copy under another name. |
| The data is wrong after the update | Restore the backup: `bench --site <site> restore <backup file>` with the matching `--with-private-files` and `--with-public-files` options if you backed up files. Then go back to the previous app version and migrate. |

Install and uninstall commands are in [Installation](../getting-started/installation.md). For the checks in the table above that return an error text, see [Troubleshooting](troubleshooting.md).

## Related pages

- [Scheduled jobs](scheduled-jobs.md)
- [Fixtures and seed data](fixtures-and-seed-data.md)
- [Hooks and events](../developer/hooks-and-events.md)
