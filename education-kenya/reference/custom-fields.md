---
title: Custom fields added to stock DocTypes
order: 120
---

Education Kenya adds its fields to standard Frappe, ERPNext and Education DocTypes as **Custom Fields**, so you see them on the forms you already know. The install creates them and every database migration re-creates any that are missing. Fieldnames start with `kenya_` or `cbc_` unless stated.

Open **Customize Form** on any DocType below to see them, or search **Custom Field** for `kenya_`. Do not delete them: the app expects them to exist.

## Student

The section **Kenya Education Details** follows the student email field. The restricted identifiers (permission level 1) can be changed only by Academic Admin, Head Teacher, Education Manager or Administrator; see [Learner identifiers and profiles](../workflows/learner-identifiers-and-profiles.md).

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| **Kenya Education Details** | `kenya_section` | *section break* | |
| UPIN (Unique Personal Identifier) | `kenya_upin` | Data | Saved upper case, spaces trimmed. Missing value raises an alert when **Require UPIN** is on. |
| NEMIS Number | `kenya_nemis_number` | Data | Spaces trimmed. Missing value raises an alert when **Require NEMIS Number** is on. |
| Birth Certificate Number | `kenya_birth_certificate_no` | Data | |
| CBC Level | `kenya_cbc_level` | Link | Links to CBC Level. |
| Special Needs Category | `kenya_special_needs_category` | Select | Options: None, Physical Disability, Visual Impairment, Hearing Impairment, Intellectual Disability, Autism Spectrum, Multiple Disabilities, Learning Difficulty, Speech and Language Disorder. |
| Orphan Status | `kenya_orphan_status` | Select | Options: Not Applicable, Partial Orphan (One parent deceased), Total Orphan (Both parents deceased). |
| Boarder Status | `kenya_boarder_status` | Select | Options: Day Scholar, Boarder, Quarter Boarder, Weekly Boarder. Names match the Student Category records used to bill boarding fees. |
| County of Residence | `kenya_county` | Link | Links to Kenya County. |
| Sub-County | `kenya_sub_county` | Link | Links to Kenya Sub County. |
| Ward | `kenya_ward` | Data | |
| **Transport & Meals** | `kenya_section_transport` | *section break* | |
| Transport Route | `kenya_transport_route` | Link | Links to Transport Route. |
| Enrolled in Meal Programme | `kenya_meal_programme` | Check | |
| Dietary Requirements | `kenya_dietary_requirements` | Text | |
| KEMIS Unique Learner ID | `kenya_kemis_uli` | Data | Permission level 1. Unique. |
| SHA Number | `kenya_sha_number` | Data | Permission level 1. |
| KJSEA Year | `kenya_kjsea_year` | Int | Permission level 1. Whole number 1000 to 9999. |
| KJSEA Assessment Number | `kenya_kjsea_assessment_no` | Data | Permission level 1. |
| KJSEA Score | `kenya_kjsea_score` | Int | Permission level 1. Whole number 0 to 500. |

## Education Settings

59 fields in four tabs (School, Students, Finance, Communications). They are documented one by one, with what the app does with each, on [Education Settings](../getting-started/education-settings.md).

## Assessment Plan

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| **CBC Curriculum** | `cbc_section` | *section break* | |
| CBC Level | `cbc_level` | Link | Links to CBC Level. |
| CBC Learning Area | `cbc_learning_area` | Link | Links to CBC Learning Area. |
| CBC Strand | `cbc_strand` | Link | Links to CBC Strand. |
| CBC Sub-Strand | `cbc_sub_strand` | Link | Links to CBC Sub Strand. |
| Assessment Method | `cbc_assessment_method` | Select | Options: Observation, Oral/Aural, Written, Practical, Project, Portfolio. |

## Assessment Result

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| CBC Performance Level | `cbc_performance_level` | Select | Options: PL1 - Exceeds Expectations, PL2 - Meets Expectations, PL3 - Approaches Expectations, PL4 - Below Expectations. Set on every save from the score and the CBC Performance Levels grading scale. |
| Competence Statement | `cbc_competence_statement` | Text | |
| Guardian Published | `kenya_guardian_published` | Check | Default `0`. Permission level 1. Allowed on submitted documents. Releases the result to the portal. |

## Topic

The strand and sub-strand pickers narrow to the chosen level and strand, and saving rejects a mismatch (see [CBC curriculum setup](../workflows/cbc-curriculum-setup.md)).

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| **CBC Curriculum** | `cbc_section` | *section break* | |
| CBC Level | `cbc_level` | Link | Links to CBC Level. |
| CBC Strand | `cbc_strand` | Link | Links to CBC Strand. Shown when `doc.cbc_level`. |
| CBC Sub-Strand | `cbc_sub_strand` | Link | Links to CBC Sub Strand. Shown when `doc.cbc_strand`. |

## Program and Course

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| CBC Level | `cbc_level_mapping` | Link | Links to CBC Level. The level used for the Student default and for automatic transitions. |

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| CBC Learning Area | `cbc_learning_area` | Link | Links to CBC Learning Area. The learning area the course delivers. |

## Fee Structure

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| **Kenya Fee Details** | `kenya_fee_section` | *section break* | |
| CBC Level | `kenya_cbc_level` | Link | Links to CBC Level. The level the structure applies to. Needed when **Is Government Regulated** is ticked. |
| Fee Category | `kenya_fee_category` | Select | Options: Tuition Fee, Activity Fee, Examination Fee, Development Fund, Maintenance Fee, Library Fee, Laboratory Fee, Sports Fee, Computer/ICT Fee, Transport Fee, Meals Fee, Boarding Fee, Other. Classifies the fee for your own reports. The app does not act on it. |
| Is Government Regulated | `kenya_is_government_regulated` | Check | When ticked and **CBC Level** is blank, an orange alert says `Government-regulated fee structures should specify a CBC Level for MoE reporting.` |

## Payment Entry

The three links connect a payment to the pledge, bursary award or collection it relates to. See [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md) and [Electronic collections](../workflows/electronic-collections.md).

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| Fee Pledge | `fee_pledge` | Link | Links to Fee Pledge. The pledge this payment settles. |
| Bursary Award | `bursary_award` | Link | Links to Bursary Award. Read-only. The award this payment funds. |
| Electronic Collection | `electronic_collection` | Link | Links to Electronic Collection. Read-only. The collection that created this payment. |

## Course Schedule

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| Timetable Run | `timetable_run` | Link | Links to Timetable Run. Read-only. Set when a published Timetable Run creates the schedule. |

## Article

Library catalogue details; see [Library circulation](../workflows/library-circulation.md).

| Field label | Fieldname | Type | Details |
|---|---|---|--- |
| ISBN | `kenya_isbn` | Data | |
| Call Number | `kenya_call_number` | Data | |
| Publisher | `kenya_publisher` | Data | |
| Edition | `kenya_edition` | Data | |

## Related

- [Installation](../getting-started/installation.md)
- [Upgrades and patches](../administration/upgrades-and-patches.md)
- [Hooks and events](../developer/hooks-and-events.md)
