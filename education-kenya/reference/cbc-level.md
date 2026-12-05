---
title: CBC Level
order: 100
---

A **CBC Level** is one year of the Kenyan 2-6-3-3 structure: Pre-Primary 1 and 2, Grades 1 to 12. The 14 levels are seeded on install and almost every other document refers to them: Students, Programs, Fee Structures, Topics, Assessment Plans, Student Transitions and the CBC curriculum records.

![CBC Level form for a transition level with its national examination](../images/cbc-level-01-form-transition-level.png)

![CBC Level form for a standard level](../images/cbc-level-02-form-standard-level.png)

## Seeded levels

| Level Code | Level Name | Sector | MoE Level Code | Transition level |
|---|---|---|---|---|
| `ECDE_PP1` | Pre-Primary 1 | Pre-Primary | PP1 | |
| `ECDE_PP2` | Pre-Primary 2 | Pre-Primary | PP2 | |
| `PRI_G1` to `PRI_G5` | Grade 1 to Grade 5 | Primary | G1 to G5 | |
| `PRI_G6` | Grade 6 | Primary | G6 | KPSEA (KNAT) |
| `JSS_G7`, `JSS_G8` | Grade 7, Grade 8 | Junior Secondary | G7, G8 | |
| `JSS_G9` | Grade 9 | Junior Secondary | G9 | KJSEA (KNAT) |
| `SSS_G10`, `SSS_G11` | Grade 10, Grade 11 | Senior Secondary | G10, G11 | |
| `SSS_G12` | Grade 12 | Senior Secondary | G12 | KACSE (KNEC) |

Seeding never overwrites a level that already exists. Seeded levels are marked **Is Standard Fixture**.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Level Code | `level_code` | Data | Yes | Unique. Becomes the document name. List column. |
| Level Name | `level_name` | Data | Yes | Display name, for example `Grade 4`. List column. |
| Education Sector | `education_sector` | Select | Yes | Pre-Primary, Primary, Junior Secondary or Senior Secondary. List column. |
| Years of Study | `years_of_study` | Int | Yes | Length of the level in years. |
| Sequence Order | `sequence_order` | Int | Yes | Position in the structure. The list sorts by it, ascending. |
| MoE Level Code | `moef_level_code` | Data | Yes | The code the Ministry of Education uses for the level. |
| Is Transition Level (Has National Exam) | `is_transition_level` | Check | | Default `0`. Ticking it shows the three fields below. |
| Examination Body | `examination_body` | Select | | KNAT, LNEC or KNEC. Shown when **Is Transition Level** is ticked. |
| National Exam Name | `national_exam_name` | Data | | For example `KPSEA`. Shown when **Is Transition Level** is ticked. |
| Is Standard Fixture | `is_standard_fixture` | Check | | Default `0`. Read-only. Set on seeded levels. |

## Naming and type

- Named by **Level Code** (`field:level_code`). Not submittable. Changes are tracked (version history).
- No controller code: the DocType has no validation of its own.
- Linked from: Student (`kenya_cbc_level`), Program (`cbc_level_mapping`), Fee Structure (`kenya_cbc_level`), Topic and Assessment Plan (`cbc_level`), [CBC Strand](cbc-curriculum.md), [Student Transition](student-transition.md) (`from_level`, `to_level`), CBC Learning Area (table **CBC Learning Area Level**).

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Report, Export, Print, Email, Share |
| Academic Admin | Yes | | | | Report, Export, Print, Email, Share |
| Instructor | Yes | | | | |

Only **System Manager** edits levels. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Related

- [CBC curriculum setup](../workflows/cbc-curriculum-setup.md)
- [CBC curriculum DocTypes](cbc-curriculum.md)
- [Fixtures and seed data](../administration/fixtures-and-seed-data.md)
