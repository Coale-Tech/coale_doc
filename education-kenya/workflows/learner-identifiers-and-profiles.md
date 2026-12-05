---
title: Learner identifiers and profiles
order: 30
---

This workflow records the Kenya-specific facts about each learner on the **Student** form: national identifiers (UPIN, NEMIS number, KEMIS learner ID, SHA number, KJSEA details), CBC level, boarding status, special needs, orphan status, county of residence, and transport and meal details. The Registrar or Academic Admin enters them; the Head Teacher and Academic Admin protect the restricted ones.

## Goal

Each Student carries the identifiers the Ministry of Education asks for, in a consistent format, with restricted identifiers changed only by authorised staff.

## Before you start

| Need | Detail |
|---|---|
| Roles | **Academic Admin**, **Education Manager** or **Head Teacher** for the restricted identifiers; any role that can edit Students for the rest. See [Roles and permissions](../getting-started/roles-and-permissions.md). |
| Settings | **Require UPIN** and **Require NEMIS Number** on [Education Settings](../getting-started/education-settings.md) decide whether a missing identifier raises an alert. |
| Masters | [CBC Levels](../reference/cbc-level.md) and [Kenya Counties](../reference/kenya-county.md). |

## Steps

### 1. Open the Kenya Education Details section

Open a **Student** (**Education → Student**). Scroll to **Kenya Education Details** and expand it.

![Kenya Education Details on the Student form](../images/learner-identifiers-and-profiles-01-student-kenya-details.png)

| Field | Use |
|---|---|
| **UPIN (Unique Personal Identifier)** | NEMIS Unique Personal Identification Number. Saved in upper case with surrounding spaces removed. |
| **NEMIS Number** | The learner's NEMIS number. Surrounding spaces are removed on save. |
| **Birth Certificate Number** | Free text. |
| **CBC Level** | The learner's current level. Choosing a **Program** on a Student with no level fills it from the Program. |
| **Special Needs Category** | None, Physical Disability, Visual Impairment, Hearing Impairment, Intellectual Disability, Autism Spectrum, Multiple Disabilities, Learning Difficulty, Speech and Language Disorder. |
| **Orphan Status** | Not Applicable, Partial Orphan (One parent deceased), Total Orphan (Both parents deceased). |
| **Boarder Status** | Day Scholar, Boarder, Quarter Boarder, Weekly Boarder. Fee billing and transport rules read it (see [Fees and billing](fees-and-billing.md) and [Transport](transport.md)). |
| **County of Residence**, **Sub-County**, **Ward** | Location of the home. County and sub-county link to [Kenya County](../reference/kenya-county.md). |

### 2. Add the restricted identifiers

Below the section above you see a block of fields that only the authorised roles can edit. For everyone else they are hidden or read only.

| Field | Rule |
|---|---|
| **KEMIS Unique Learner ID** | Unique across students; Frappe rejects a duplicate with its standard duplicate-value message. |
| **SHA Number** | Social Health Authority number. Free text. |
| **KJSEA Year** | Whole number from 1000 to 9999. |
| **KJSEA Assessment Number** | Free text. |
| **KJSEA Score** | Whole number from 0 to 500. |

![The restricted identifier fields](../images/learner-identifiers-and-profiles-04-restricted-identifiers.png)

If someone without the right role changes any of them and saves, the save is rejected with:

`Only Academic Admin, Head Teacher or Education Manager may change Kenyan learner identifiers.`

If a year or score is out of range or not a whole number, the message is:

`{label} must be a whole number in its allowed range (year: 1000–9999; score: 0–500).`

Administrator is also allowed. The range check applies to every user. Text identifiers are saved with leading and trailing spaces removed, and an empty value is stored as blank.

### 3. Save and read the alerts

Saving a Student without a UPIN shows an orange alert, `UPIN (Unique Personal Identifier) is recommended for {student} per Kenya MoE requirements.` A missing NEMIS number gives `NEMIS number is recommended for {student} per Kenya MoE requirements.` Both are alerts only. The save succeeds so you can admit a learner before the identifiers arrive.

Every week the scheduler logs a list of students with missing identifiers to the Error Log under the title **Incomplete NEMIS data for students**. See [Scheduled jobs](../administration/scheduled-jobs.md).

### 4. Use the Kenya menu

On a saved Student, the **Kenya** button group offers:

| Button | Opens |
|---|---|
| **View CBC History** | Assessment Results filtered to the student. |
| **Student Transition** | Student Transitions filtered to the student. |
| **Transport Subscription** | Shown when **Enable Transport Module** is ticked. Transport Subscriptions for the student. |
| **Meal Subscription** | Shown when **Enable Meals Module** is ticked. Student Meal Subscriptions for the student. |

![The Kenya menu on the Student form](../images/learner-identifiers-and-profiles-03-kenya-menu.png)

### 5. Transport and meals section

**Transport & Meals** holds **Transport Route**, **Enrolled in Meal Programme** and **Dietary Requirements**. They describe the learner; billing and subscriptions are created on the Transport and Meals documents (see [Transport](transport.md) and [Meals and feeding](meals-and-feeding.md)).

### 6. Link guardians

The **Relations** tab (standard Education) holds the guardians. The parent portal links a guardian to a student through this table (see [Parent portal and consent](parent-portal-and-consent.md)).

![Student Relations tab with guardians](../images/learner-identifiers-and-profiles-02-student-relations-tab.png)

## Result

The Student record carries the Kenyan identifiers in a clean format, the restricted ones are protected, and the weekly completeness check can report the gaps.

## Related

- [Custom fields added to stock DocTypes](../reference/custom-fields.md)
- [Student transitions](student-transitions.md)
- [Education Settings](../getting-started/education-settings.md)
