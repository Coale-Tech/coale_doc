---
title: Hooks and events
order: 20
---

This page lists every hook that `hooks.py` registers in Education Kenya, with the function that runs and what it enforces. Use it to find which code reacts when a document is saved, a user logs in or a job fires. Function paths start with `frappe_education_kenya.` unless the table shows a longer path.

## App metadata and install hooks

| Hook | Value | Purpose |
|---|---|---|
| `required_apps` | `frappe/erpnext`, `frappe/education` | Frappe refuses to install the app on a site without them. |
| `before_install` | `install.before_install` | Throws `Frappe Education app is required but not installed...` when the Module Def `Education` is missing, then creates the roles. |
| `after_install` | `install.after_install` | Creates custom fields, seed data, roles, default settings, runs `school_operations.setup()` and `merge_home()`. On any error it rolls back, writes an Error Log and raises the error again. |
| `after_migrate` | `install.after_migrate` | Recreates missing roles and custom fields and seed data, then runs `school_operations.setup()` and `merge_home()`. It does not re-create levels, counties or MoE templates. |
| `app_include_js` | `education_kenya.bundle.js` | Student form buttons. See [Architecture](architecture.md). |
| `code_only_modules` | `{"Frappe Education Kenya": ["Education"]}` | The module's DocTypes show under Education. The app has no tile of its own. |

See [Upgrades and patches](../administration/upgrades-and-patches.md) for the order of these steps relative to patches and fixtures.

## `doc_events`

| DocType | Event | Function | What it does |
|---|---|---|---|
| Student | `validate` | `kenya_settings.validate_student_kenya_fields` | Shows an orange alert when UPIN or NEMIS number is missing and the matching setting is on. It does not block the save. |
| Student | `on_update` | `kenya_settings.sync_student_to_nemis_fields` | Upper-cases and strips the UPIN and strips the NEMIS number. |
| Assessment Result | `validate` | `frappe_education_kenya.assessment.map_assessment_to_performance_level` (module path `frappe_education_kenya.frappe_education_kenya.assessment`) | Sets the CBC performance level from the `CBC Performance Levels` grading scale. |
| Assessment Result | `validate`, `before_update_after_submit` | `parent_ops.validate_result_publication` | Only System Manager, Academic Admin or Head Teacher can change `kenya_guardian_published`. Raises a permission error otherwise. |
| Course Schedule | `validate`, `on_trash` | `timetable.protect_course_schedule` | Stops direct edits and deletes of schedules from a published timetable. |
| Question | `validate`, `on_trash` | `teaching.protect_question` | Locks questions used by approved, locked or released exam papers. |
| Topic | `validate` | `teaching.validate_topic_curriculum` | Checks the strand belongs to the level and the sub-strand to the strand. |
| Payment Entry | `validate` | `bursary.validate_payment` | Checks company, currency and party for payments linked to pledges, awards and collections. |
| Payment Entry | `before_submit` | `bursary.before_payment_submit` | Pre-submit checks for linked payments. |
| Payment Entry | `on_submit` | `bursary.payment_rollup`, `messaging.fee_payment_notifications` | Updates pledge and award totals; triggers the fee payment SMS. |
| Payment Entry | `on_cancel` | `bursary.payment_rollup` | Recalculates the totals. Cancelling a payment posted from an approved collection is refused. |
| Fee Structure | `validate` | `billing.validate_kenya_fee_structure` | Requires a Student Category; warns when no CBC Level is set. |
| Fee Schedule | `validate` | `billing.validate_schedule_category` | Requires a category that matches its Fee Structure. |
| Program Enrollment | `validate` | `billing.set_enrollment_category` | Sets the Student Category from the boarder status. |
| Program Enrollment | `on_submit` | `...student_transition.student_transition.after_program_enrollment` | Creates and submits a Student Transition from `Program.cbc_level_mapping`. |
| Program Enrollment | `on_cancel` | `...student_transition.student_transition.after_program_enrollment_cancel` | Reverses it. |

The full path of the two transition functions is `frappe_education_kenya.frappe_education_kenya.doctype.student_transition.student_transition.<function>`.

## `scheduler_events`

| Frequency | Function |
|---|---|
| `hourly` | `teaching.release_exam_papers` |
| `daily` | `bursary.daily_reminders`; `check_upcoming_deadlines` and `generate_daily_attendance_snapshot` in the `moe_return_submission` module |
| `weekly` | `kenya_settings.validate_nemis_data_completeness` |
| `monthly` | `auto_generate_monthly_enrolment_return` in the `moe_return_submission` module |
| `cron` `*/5 * * * *` | `messaging.dispatch_due` |
| `cron` `0 8 * * 1` | `check_vehicle_compliance` in the `transport_vehicle` module |

What each job does is on [Scheduled jobs](../administration/scheduled-jobs.md). Frappe adds new jobs to **Scheduled Job Type** on migrate and removes jobs that you delete from this list.

## `has_permission`

A `has_permission` function is called for each document check. It runs in addition to role permissions: when it returns a falsy value, access is refused even for a role that has it in the DocType.

| DocType | Function | Rule |
|---|---|---|
| Transport Route, Transport Vehicle | `frappe_education_kenya.permissions.has_transport_permission` | System Manager, Kenya System Administrator, Head Teacher and Transport Manager have access. Bursar can read, select, report and print only. |
| Daily Meal Record | `...permissions.has_meals_permission` | The same list with Catering Manager instead of Transport Manager. |
| MoE Return Submission | `...permissions.has_moe_permission` | The same list with MoE Reporter. |
| Library Circulation, Library Copy | `library.circulation_has_permission`, `library.copy_has_permission` | Library staff roles pass. Other users may only read, print or select circulations and copies of students linked to them (as guardian or as the student). |
| Timetable Availability | `timetable.availability_permission` | Everyone with role access can read. Only Academic Admin, or the user linked to the instructor's Employee record, can change a row. |
| Guardian Consent | `parent_ops.consent_permission` | System Manager has full access. Bursar, Head Teacher and Academic Admin can read, report, export, print and select. A guardian can only reach a consent of their own that links them to the student. |
| Student Pathway Choice | `pathways.choice_has_permission` | Reviewers read all; the linked guardian or student reads and edits their own draft; nothing edits a placed choice. |
| Scheme of Work, Lesson Plan, Exam Paper | `teaching.preparation_permission` | Owner instructor, administrators, and read-only access for learners once released. |
| Question, Quiz | `teaching.question_permission`, `teaching.quiz_permission` | Defer to the exam paper rule: a question that belongs to a paper the user may not read is hidden, and a question in a frozen paper cannot be changed. A quiz is hidden when any of its questions is hidden. |
| File | `teaching.file_permission` | Hides files attached to an embargoed exam paper or question. |
| Fee Pledge, Bursary Award | `bursary.guardian_finance_permission` | Administrator and the finance roles (System Manager, Bursar, Head Teacher, Accounts Manager, Accounts User) fall through to the normal role permissions. Others can only read, print or select rows of their linked students. |

The path prefix `...permissions.` stands for `frappe_education_kenya.frappe_education_kenya.permissions.`. The Kenya System Administrator role is accepted by the three permission functions in that module, but the app does not create it.

## `permission_query_conditions`

These functions add a filter to list queries so users only see rows they may open.

| DocType | Function |
|---|---|
| Library Circulation | `library.circulation_query_conditions` |
| Library Copy | `library.copy_query_conditions` |
| Guardian Consent | `parent_ops.consent_query` |
| Student Pathway Choice | `pathways.choice_query_conditions` |
| Scheme of Work | `teaching.scheme_query` |
| Lesson Plan | `teaching.lesson_query` |
| Exam Paper | `teaching.paper_query` |
| Question | `teaching.question_query` |
| Quiz | `teaching.quiz_query` |
| File | `teaching.file_query` |
| Fee Pledge | `bursary.fee_pledge_query` |
| Bursary Award | `bursary.bursary_award_query` |

For Fee Pledge and Bursary Award, Administrator and users with System Manager, Bursar, Head Teacher, Accounts Manager or Accounts User see all rows. Other users see only the rows of their linked students, or no rows when they have none. In `parent_ops`, the staff roles are System Manager, Bursar, Head Teacher and Academic Admin.

## `extend_doctype_class`

| DocType | Class | Effect |
|---|---|---|
| File | `teaching.ExamFileMixin` | Applies the exam attachment rules before the file is written, when it is downloaded and when it is deleted: private files only, no detaching, no changes after approval. |
| Quiz | `teaching.ExamQuizMixin` | Stops a quiz from including confidential exam questions. |

Frappe mixes these classes into the standard DocType class, so the app can change behaviour without a Custom Script or a monkey patch.

## `on_session_creation`

`parent_ops.on_session_creation` runs at login. For each Guardian linked to the user it writes a Parent Login Log. The log is inserted with permission checks bypassed and a flag that marks it as coming from the guardian login; the DocType refuses any other writer.

## Jinja

`jinja.methods` registers four helpers from `frappe_education_kenya.frappe_education_kenya.utils.jinja_filters`. Frappe adds them as global functions in print formats and report templates:

| Call | Result |
|---|---|
| `format_moe_date(date)` | The date as `dd/mm/yyyy`. |
| `format_nemis_id(value)` | The identifier stripped and upper-cased. |
| `performance_level_label(level)` | PL1 to PL4 as Exceeds, Meets, Approaches or Below Expectations. |
| `cbc_level_name(level_code)` | The level name for a CBC Level code. |

Call them as functions, for example `{{ format_moe_date(doc.date) }}`. They are not registered as filters, so `{{ doc.date | format_moe_date }}` does not work.

## Fixtures

| Fixture entry | Filter | Shipped file |
|---|---|---|
| CBC Level, CBC Learning Area, CBC Strand, CBC Sub Strand, CBC Learning Outcome | `is_standard_fixture = 1` | None |
| MoE Return Template | `is_standard_template = 1` | None |
| Kenya County, Kenya Sub County | none | None |
| Custom Sidebar | module `Education` and no user | `fixtures/custom_sidebar.json` |
| Custom Field, Property Setter | none | None |
| Workflow `CBC Pathway Placement` | | `fixtures/cbc_pathways_workflow.json` |

On migrate Frappe imports every `.json` file in the app's `fixtures` folder, whether or not it appears in this list. The `fixtures` list only controls what `bench export-fixtures` would write. See [Fixtures and seed data](../administration/fixtures-and-seed-data.md).

> **Unverified:** the output of `bench export-fixtures` was not tested. The entries for `CBC Strand`, `CBC Sub Strand` and `CBC Learning Outcome` filter on a field that these DocTypes do not define.

## Other

| Item | Detail |
|---|---|
| Translations | The app has no `translations` folder, although `hooks.py` mentions one. |
| Desk config | `config/desktop.py` is legacy and not used for navigation. |

## Related pages

- [Architecture](architecture.md)
- [API reference](api-reference.md)
- [Testing](testing.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
