---
title: MoE Return Template
order: 170
---

A **MoE Return Template** describes one kind of statutory return the school sends to the Ministry of Education (MoE): its code and name, the type and frequency, when it is due, how many days before the due date to remind people and which role is responsible. Every [MoE Return Submission](moe-return-submission.md) is created against a template and takes its name and type from it. Ten standard templates, `EMIS-001` to `EMIS-010`, are installed with the app. The process is described in [MoE returns](../workflows/moe-returns.md).

![MoE Return Template form for the financial return](../images/moe-return-template-01-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Template Code | `template_code` | Data | Yes | Unique. It becomes the name of the record (for example `EMIS-007`) and is used in the name of each submission. Shown in the list. |
| Template Name | `template_name` | Data | Yes | The descriptive title. Shown in the list. |
| Return Type | `return_type` | Select | Yes | `Enrolment`, `Staff`, `Infrastructure`, `Financial`, `Examination`, `Attendance`, `Special Needs`, `Orphans & Vulnerable`, `School Feeding`, `Boarders`, `Co-curricular` or `General`. Shown in the list. |
| Frequency | `frequency` | Select | Yes | `Daily`, `Weekly`, `Monthly`, `Termly`, `Annual` or `Ad-hoc`. Shown in the list. |
| Is Standard Template | `is_standard_template` | Check | | Read-only. On for the ten installed templates. |
| Generates NEMIS-Compatible CSV | `nemis_upload_format` | Check | | Marks a return whose data is prepared in the NEMIS upload layout. Informational. |
| Official MoE Template File | `template_file` | Attach | | The official blank form or spreadsheet from the Ministry, kept for reference. |
| Due Date Rule | `due_date_rule` | Data | | Free text describing when the return is due, for example `End of term + 14 days`. It is guidance for staff. |
| Reminder Days Before Due | `reminder_days_before` | Int | | How many days before a submission's **Due Date** the [MoE deadline check](../administration/scheduled-jobs.md#moe-deadline-check) starts to remind. |
| Responsible Role | `responsible_role` | Link → Role | | The role that receives the reminders. |
| Data Sources (DocTypes & Fields) | `data_sources` | Table → MoE Data Source | | Lists the DocTypes and fields the return is built from. See [MoE Data Source](#moe-data-source-child-table). |
| Description | `description` | Text Editor | | What the return covers. |
| Report Query (SQL) | `report_query` | Code | | Optional SQL used by the school's own report for this return. |

### MoE Data Source (child table)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Source DocType | `source_doctype` | Link → DocType | Yes | A DocType that holds the data, for example `Student`. Shown in the grid. |
| Source Field | `source_field` | Data | Yes | Fieldname in that DocType. Shown in the grid. |
| Target Column Name (in report) | `target_column_name` | Data | | The column heading to use in the prepared return. Shown in the grid. |
| Required Field | `is_required` | Check | | Marks a field that must be filled in for the return. Shown in the grid. |

The data sources, report query and template file document how the return is put together. The app does not run them: build the return from your own reports and attach the finished file to the submission.

![MoE Return Template report view with the ten standard templates](../images/moe-returns-01-templates-list.png)

## The standard templates

| Code | Name | Return type | Frequency | Due date rule | Reminder days | Responsible role |
|---|---|---|---|---|---|---|
| `EMIS-001` | Enrolment by Grade and Sex | Enrolment | Termly | End of term + 14 days | 7 | Academic Admin |
| `EMIS-002` | Teacher Establishment & Deployment | Staff | Annual | 31st March | 14 | Academic Admin |
| `EMIS-003` | Learners with Special Needs | Special Needs | Termly | End of term + 14 days | 7 | Academic Admin |
| `EMIS-004` | Orphaned and Vulnerable Children | Orphans & Vulnerable | Termly | End of term + 14 days | 7 | Academic Admin |
| `EMIS-005` | Infrastructure and Facilities | Infrastructure | Annual | 30th June | 14 | Academic Admin |
| `EMIS-006` | Examination Results Summary | Examination | Annual | 30 days after results release | 7 | Academic Admin |
| `EMIS-007` | Financial Returns (Public Schools) | Financial | Annual | 31st July | 14 | Bursar |
| `EMIS-008` | Daily Attendance Summary | Attendance | Daily | Daily by 5pm | 0 | Academic Admin |
| `EMIS-009` | Boarder vs Day Scholar Ratio | Boarders | Termly | End of term + 14 days | 7 | Academic Admin |
| `EMIS-010` | School Feeding Programme Returns | School Feeding | Termly | End of term + 14 days | 7 | Catering Manager |

All ten are marked **Is Standard Template**, and all but `EMIS-007` have **Generates NEMIS-Compatible CSV** on. They are created once when the app is installed; see [Fixtures and seed data](../administration/fixtures-and-seed-data.md). A template added later by a System Manager is not marked standard.

## Naming and permissions

- Name: the value of **Template Code** (naming by field). Not submittable; track changes is on. The only child table is **MoE Data Source**.
- Linked from: [MoE Return Submission](moe-return-submission.md) (**MoE Return Template**).

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | report, export, print, email, share |
| MoE Reporter | Yes | | | | |
| Academic Admin | Yes | | | | |

Only a **System Manager** can add or change templates. Roles are explained on [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The template has no save-time checks beyond the required fields. **Reminder Days Before Due** is used by the daily deadline check: an open submission is reminded on each daily run from *due date − reminder days*, and the first run after the due date marks it **Overdue**. With `EMIS-007` (14 days), a submission due on 8 December is reminded from 24 November. A template with 0 reminder days is reminded from the due date itself. **Responsible Role** decides who is reminded; a template with no role sends no reminder. The **Due Date Rule** text is not evaluated: each submission carries its own **Due Date**, which you enter. See [MoE Return Submission](moe-return-submission.md).

## Related pages

- [MoE returns](../workflows/moe-returns.md)
- [MoE Return Submission](moe-return-submission.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
