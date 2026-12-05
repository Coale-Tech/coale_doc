---
title: Architecture
order: 10
---

Education Kenya is a Frappe app that extends the Frappe Education app with Kenyan school operations. It adds DocTypes, custom fields on Education and ERPNext DocTypes, workflows, scheduled jobs and a guardian self-service page. This page shows how the code is laid out and how the pieces connect, for a developer who maintains or extends the app.

## Dependencies

| Item | Value |
|---|---|
| Required apps | `frappe`, `erpnext`, `education` (`required_apps` in `hooks.py`) |
| Frappe versions | `>=15,<17` (the app declares version 1.0.0) |
| Install guard | `before_install` stops with an error when the Module Def `Education` is missing |
| Modules | One module, `Frappe Education Kenya` (`modules.txt`) |
| App tile | None. `code_only_modules` marks the module as part of Education, so the app has no desk icon of its own. |

## Module map

The Python package is `frappe_education_kenya`. The files in the package root hold the logic; the inner package of the same name is the Frappe module with the DocTypes.

| File | Responsibility |
|---|---|
| `hooks.py` | Registers events, permission hooks, jobs, fixtures, and the Jinja helpers. See [Hooks and events](hooks-and-events.md). |
| `install.py` | `before_install`, `after_install`, `after_migrate`. Creates custom fields, roles, seed data and default settings. |
| `school_operations.py` | `setup()` runs the domain setups below and applies the permission grants. Idempotent. |
| `kenya_settings.py` | Reads the `kenya_*` fields of Education Settings and validates Student identifiers. The weekly NEMIS check lives here. |
| `learner_ids.py` | Student identifiers (KEMIS ULI, SHA number, KJSEA fields) with permission level 1. |
| `billing.py` | Student Category rules for Fee Structure, Fee Schedule and Program Enrollment. |
| `bursary.py` | Fee Pledge, Bursary Award, allocation to Payment Entry, pledge reminders. |
| `collections.py` | M-Pesa Paybill intake, matching, approval and posting of Electronic Collections. |
| `transport.py` | Fares, subscriptions, route summary, transport invoicing. |
| `library.py` | Issue, return, fines, waivers and fine invoicing. |
| `pathways.py` | Pathways, tracks, subject combinations, choices and placement. |
| `teaching.py` | Schemes of work, lesson plans, exam papers, question and file confidentiality, hourly release. |
| `timetable.py` and `timetable_run/generator.py` | Timetable requirements, generation (queued) and publication into Course Schedules. |
| `messaging.py` | Scheduled guardian SMS and the fee payment SMS. |
| `parent_ops.py` | Guardian consent, result publication and the Parent Login Log. |
| `portal.py` and `www/guardian.py` | Guardian and student API plus the `/guardian` page. |
| `workspace_home.py` and `home.json` | Merges the Education Home definitions into the Education workspace. |
| `run_own_tests.py` | Test runner. See [Testing](testing.md). |
| `frappe_education_kenya/` (inner) | `doctype/` (57 DocTypes, many are child tables), `report/` (7), `number_card/`, `dashboard_chart/`, `print_format/`, `permissions.py`, `assessment.py`, `utils/jinja_filters.py`, `tests/`. |
| Data folders | `fixtures/`, `finance_workflows/`, `teaching_fixtures/`, `notification_templates/`, `patches/`, `public/`, `templates/`, `config/`. |

## Settings: Education Settings with `kenya_` fields

The app has no settings DocType of its own. Its settings are Custom Fields on the standard **Education Settings** single, all named `kenya_<name>`, grouped in the tabs School, Students, Finance and Communications. `install.kenya_settings_fields()` defines them and `create_custom_fields` inserts them after the field `school_college_logo`. Earlier versions kept the settings in a separate "Education Kenya Settings" single. The patch `move_kenya_settings_to_education_settings` moved the values; see [Upgrades and patches](../administration/upgrades-and-patches.md).

`kenya_settings.get_settings()` returns these fields as one dictionary with the `kenya_` prefix removed, so code reads `get_settings().company` instead of the full field name. Some fields are stored without being read by any code. The user-facing list is in [Education Settings](../getting-started/education-settings.md).

## Custom fields

`install.create_custom_fields()` builds a dictionary of DocType to field definitions and creates a Custom Field only when it does not exist. It runs on install, on every migrate and in one patch. The domain setups add their own fields through `school_operations.setup()`:

| Setup | Fields it adds |
|---|---|
| `learner_ids.setup` | Student `kenya_kemis_uli` (unique), `kenya_sha_number`, `kenya_kjsea_year`, `kenya_kjsea_assessment_no`, `kenya_kjsea_score` (the last four at permission level 1) |
| `library.setup` | Article `kenya_isbn`, `kenya_call_number`, `kenya_publisher`, `kenya_edition` |
| `timetable.setup` | Course Schedule `timetable_run`; unique index `unique_timetable_day_start` on Timetable Period (day, start time) |
| `parent_ops.setup` | Assessment Result `kenya_guardian_published` (permission level 1, allowed on submit) |
| `bursary.setup` | Payment Entry `fee_pledge`, `bursary_award`, `electronic_collection` |

The complete list is in [Custom fields](../reference/custom-fields.md).

## Setup that runs on every migrate

`after_migrate` calls `school_operations.setup()`, which runs each domain's `setup` in turn and then `grant_permissions()`.

| Step | What it does |
|---|---|
| Bursary and collections | Load the Bursary Award and Electronic Collection workflows from `finance_workflows/*.json`, updating an existing workflow of the same name. |
| Pathways | Creates the CBC Pathways and tracks (unconfirmed), workflow states and actions, and the workflow only when it is missing. Needs the System Manager role. |
| Teaching | Imports `teaching_fixtures/` (states, actions, three approval workflows and the `Exam Paper (Locked)` print format). Needs the System Manager role. |
| Messaging | Creates the `Fee Payment SMS` Notification from `notification_templates/` when missing. |
| `grant_permissions()` | Applies the `GRANTS` table (role, DocType, permission types) and `LINK_SELECT` (select-only access to link targets) as Custom DocPerm rows, without duplicating them. |

## Sidebar and navigation

The sidebar is the Custom Sidebar `Education Kenya Navigation`. It belongs to the module `Education` and has no user, so it applies to every user. It is a fixture (`fixtures/custom_sidebar.json`), so each migrate re-imports it and replaces local edits. The patch `retire_runtime_navigation` removed an older design in which the app injected cards into the Education workspace at runtime.

## Education Home

The Education Home is not a standard workspace file. `workspace_home.merge_home()` reads `home.json` and folds it into the existing Workspace `Education`:

1. It returns without error when the Workspace does not exist.
2. It matches rows by label, removes them, and adds them again, so running it twice gives the same result.
3. It places the `top` and `bottom` content blocks by block id and renumbers the row order.

`home.json` holds 8 number cards (total students, instructors, program enrollments, student applicants, transport routes, meal programmes, MoE return submissions, student transitions), 5 dashboard charts (enrollments by program, applicants by status, CBC performance levels, students by boarder status, students by level), shortcuts and link cards. See [Dashboard cards and charts](../reports/dashboard-cards-and-charts.md).

## Client script

`public/js/education_kenya.bundle.js` is included on every desk page through `app_include_js`. It adds the Student form **Kenya** buttons: **View CBC History** and **Student Transition**, plus the transport subscription and meal buttons when **Enable Transport** or **Enable Meals** is on.

## Data flow

How the main business flows pass through the code:

| Flow | Steps |
|---|---|
| Student enrollment | Program Enrollment `validate` sets the category (`billing.set_enrollment_category`). On submit, `student_transition.after_program_enrollment` creates and submits a Student Transition using `Program.cbc_level_mapping`. Cancel reverses it. |
| Student status | Each Student Transition updates the student's enabled flag, date of leaving and reason from the latest approved transition. |
| Assessment | Assessment Result `validate` runs `assessment.map_assessment_to_performance_level` (score to PL1-PL4 using the `CBC Performance Levels` grading scale). |
| Result publication | Only System Manager, Academic Admin or Head Teacher can change `kenya_guardian_published` (`parent_ops.validate_result_publication`). Guardians see only published, submitted results through `portal.results`. |
| Fee payment | Payment Entry `validate` runs `bursary.validate_payment`. On submit, `bursary.payment_rollup` updates the pledge and award totals and `messaging.fee_payment_notifications` triggers the `Fee Payment SMS`. Cancel recalculates the totals. |
| Bursary | `bursary.allocate` creates a draft Payment Entry linked to the award, after checks on the award, the invoice and the school finance settings. |
| M-Pesa collection | Daraja calls `collections.ingest_paybill` with a token. The call creates an Electronic Collection, queues `collections.match`, then Bursar actions `approve` or `reject`. Approval creates a Payment Entry. |
| Pledge reminder | The daily job `bursary.daily_reminders` checks consent and gateway, sends an SMS and records the result on the pledge. |
| Scheduled message | `messaging.schedule` builds the recipient list. The five-minute job `messaging.dispatch_due` sends each recipient and records the result. |
| Timetable | `timetable.generate` queues `_generate` on the long queue. The run stores slots and conflicts. `timetable.publish` replaces the Course Schedules for the term. |
| Exam paper | The approval workflow moves a paper to Locked. The hourly job `teaching.release_exam_papers` releases it at `release_on`. The `File` and `Quiz` classes are extended so the question files stay private until then. |
| Pathway choice | A guardian or student drafts a choice through `/guardian` or `portal.choose_pathway`. `pathways.py` checks guardian consent and the one-choice-per-year rule, and reviewers place the student. |
| Parent login | The `on_session_creation` hook writes a Parent Login Log for each Guardian of the user. |

## Design rules visible in the code

| Rule | Where it shows |
|---|---|
| State changes go through whitelisted actions, not direct edits. | Library Copy, Electronic Collection, Fee Pledge, Timetable Run and Bursary Award controllers refuse direct changes with `Use ... action` messages. |
| Audit records are append-only. | Guardian Consent, Parent Login Log, Library Circulation and Electronic Collection refuse edit and delete. |
| Guardians and students see only their linked students. | `permission_query_conditions` and `has_permission` hooks for consent, pledges, awards, pathway choices and library items. |
| Setup code is safe to repeat. | Every `setup()` checks before it creates, because it runs on every migrate. |

## Related pages

- [Hooks and events](hooks-and-events.md)
- [API reference](api-reference.md)
- [Testing](testing.md)
- [Fixtures and seed data](../administration/fixtures-and-seed-data.md)
