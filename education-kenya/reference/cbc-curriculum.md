---
title: CBC curriculum DocTypes
order: 105
---

The CBC curriculum is a four-level tree: **Learning Area** → **Strand** → **Sub Strand** → **Learning Outcome**. Each Strand also belongs to a [CBC Level](cbc-level.md). This page lists the four DocTypes, their child tables, and the two small tables that hold special needs categories and boarding types. For the working steps see [CBC curriculum setup](../workflows/cbc-curriculum-setup.md).

None of these DocTypes has controller code beyond the standard document class. All four main DocTypes are named by their code field, track changes and are not submittable.

## CBC Learning Area

A subject area such as English or Integrated Science. 50 are seeded across the 14 levels and marked **Is Standard Fixture**.

![Learning Area form](../images/cbc-curriculum-01-learning-area-form.png)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Learning Area Code | `learning_area_code` | Data | Yes | Unique. Becomes the document name, for example `JS-EN-01`. List column. |
| Learning Area Name | `learning_area_name` | Data | Yes | List column. |
| Category | `learning_area_category` | Select | Yes | Languages, Mathematics, Sciences, Humanities, Creative Arts, Technical, Life Skills, Religious Education or Physical Education. List column. |
| Is Core (Compulsory) | `is_core` | Check | | Default `1`. |
| Is Examinable | `is_examinable` | Check | | Default `1`. |
| Is Standard Fixture | `is_standard_fixture` | Check | | Default `0`. Read-only. |
| Applicable CBC Levels | `applicable_levels` | Table MultiSelect → CBC Learning Area Level | Yes | The levels at which the area is taught. |

### CBC Learning Area Level (child table)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| CBC Level | `cbc_level` | Link → CBC Level | Yes | List column. |

## CBC Strand

A major theme of a learning area at one level, for example Numbers in Grade 4 Mathematics.

![Strand form](../images/cbc-curriculum-02-strand-form.png)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Strand Code | `strand_code` | Data | Yes | Unique. Becomes the document name. List column. |
| Strand Name | `strand_name` | Data | Yes | List column. |
| Learning Area | `learning_area` | Link → CBC Learning Area | Yes | List column. |
| CBC Level | `cbc_level` | Link → CBC Level | Yes | List column. |
| Number of Sub-Strands | `sub_strand_count` | Int | | Read-only. Not filled in by the app. |
| Description | `description` | Text | | |

## CBC Sub Strand

A topic within a strand.

![Sub-Strand form](../images/cbc-curriculum-03-sub-strand-form.png)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Sub-Strand Code | `sub_strand_code` | Data | Yes | Unique. Becomes the document name. List column. |
| Sub-Strand Name | `sub_strand_name` | Data | Yes | List column. |
| Strand | `strand` | Link → CBC Strand | Yes | List column. |
| Suggested Learning Activities | `suggested_activities` | Text | | |
| Assessment Criteria | `assessment_criteria` | Text | | |

## CBC Learning Outcome

What a learner should be able to do after a sub-strand.

![Learning Outcome form](../images/cbc-curriculum-04-outcome-form.png)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Outcome Code | `outcome_code` | Data | Yes | Unique. Becomes the document name. List column. |
| Outcome Description | `outcome_description` | Text | Yes | List column. |
| Sub-Strand | `sub_strand` | Link → CBC Sub Strand | Yes | List column. |
| Suggested Resources | `suggested_resources` | Text | | |
| Suggested Assessment Methods | `suggested_assessment_methods` | Select | | Observation, Oral Questioning, Written Test, Practical Activity, Project, Portfolio, Peer Assessment or Self Assessment. |
| Performance Level Indicators | `performance_level_indicators` | Table → CBC Performance Level Rubric | | One row per level. |

### CBC Performance Level Rubric (child table)

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Performance Level | `performance_level` | Select | Yes | PL1, PL2, PL3 or PL4. List column. |
| Level Label | `level_label` | Data | | Read-only. Not filled in by the app. List column. |
| Descriptor (What the learner can do) | `descriptor` | Text | | List column. |
| Min Score | `min_score` | Float | | Descriptive only; result mapping uses the grading scale (see [Assessment and performance levels](../workflows/assessment-and-performance-levels.md)). |
| Max Score | `max_score` | Float | | Descriptive only. |

## Tables on Education Settings

These child tables are stored on the Students tab of [Education Settings](../getting-started/education-settings.md). The app saves them but does not read them.

| DocType | Parent field | Fields |
|---|---|---|
| CBC Program Level Mapping | `kenya_default_cbc_level_by_program` | **Program** (Link → Program, required), **CBC Level** (Link → CBC Level, required). The mapping the app actually uses is the **CBC Level** field on the Program. |
| CBC Special Needs Category | `kenya_special_needs_categories` | **Category** (Data, required). |
| CBC Boarding Type | `kenya_boarding_types` | **Boarding Type** (Data, required). |

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Report, Export, Print, Email, Share |
| Academic Admin | Yes | Yes | Yes | Yes | Report, Export, Print, Email, Share |
| Instructor | Yes | | | | |

This applies to Learning Area, Strand, Sub Strand and Learning Outcome. The child tables take their parent's permissions.

## Related

- [CBC curriculum setup](../workflows/cbc-curriculum-setup.md)
- [CBC Level](cbc-level.md)
- [Custom fields added to stock DocTypes](custom-fields.md)
