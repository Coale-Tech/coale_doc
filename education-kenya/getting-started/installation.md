---
title: Installation
order: 10
---

Education Kenya (app `frappe_education_kenya`) is an extension of Frappe Education. It adds Kenya-specific learner identifiers, the CBC level structure, fee billing by boarding category, transport, school meals, Ministry of Education (MoE) return tracking, bursaries, a guardian portal and teaching tools. This page lists what the app needs and what it creates on your site when you install it.

## Requirements

| Requirement | Detail |
|---|---|
| Apps | `frappe`, `erpnext` and `education`. The app declares them in `required_apps` and in `[tool.bench.frappe-dependencies]` (all `>=15.0.0,<17.0.0`). |
| Education installed first | Before install, the app checks that the module **Education** exists. If it does not, installation stops with `Frappe Education app is required but not installed. Please install it first: bench get-app education && bench --site [site] install-app education`. |
| Python | 3.10 or later. |

## Install

Run these commands on the bench server:

```bash
bench get-app education
bench get-app <repository URL of frappe_education_kenya>
bench --site <your-site> install-app frappe_education_kenya
bench --site <your-site> migrate
```

To remove the app:

```bash
bench --site <your-site> uninstall-app frappe_education_kenya
```

## What installation creates

The install hook runs these steps in order and rolls everything back if one step raises an error (the failure is written to the Error Log):

| Step | Result |
|---|---|
| Custom fields | `kenya_*` fields on **Student**, **Assessment Result**, **Fee Structure**, **Assessment Plan**, **Course**, **Topic**, **Program** and the four Kenya tabs on **Education Settings**. See [Custom fields](../reference/custom-fields.md). |
| Grading scale | The **Grading Scale** `CBC Performance Levels` with the bands PL1 to PL4. See [Assessment and performance levels](../workflows/assessment-and-performance-levels.md). |
| Meal types | Five **Meal Type** records: Breakfast, Mid-Morning Snack, Lunch, Evening Tea, Dinner. |
| Student categories | **Student Category** records Day Scholar, Boarder, Quarter Boarder, Weekly Boarder. |
| Roles | Nine roles with desk access. See [Roles and permissions](roles-and-permissions.md). |
| CBC levels | 14 [CBC Level](../reference/cbc-level.md) records from pre-primary 1 to grade 12. |
| Counties | 47 [Kenya County](../reference/kenya-county.md) records. |
| MoE templates | 10 standard [MoE Return Template](../reference/moe-return-template.md) records (EMIS-001 to EMIS-010). |
| Default settings | On a first install only, the Kenya settings on **Education Settings** get their defaults (school name `Your School Name`, school code `SCH001`, school type `Public (Day)`, currency `KES`). |
| Operations setup | Permission grants for the Kenya roles, the learner-identifier, library, timetable, parent, bursary, collection, pathway, teaching and messaging setup. This step is repeated on every `bench migrate`, so it is safe to run again. |
| Education Home | The Kenya number cards, charts, shortcuts and link cards are merged into the **Education** workspace. |

A migration patch also loads 50 [CBC Learning Area](../reference/cbc-curriculum.md) records.

The install does **not** create CBC strands, sub-strands or learning outcomes, and it does not create Kenya sub-counties. Add them yourself; see [CBC curriculum setup](../workflows/cbc-curriculum-setup.md).

## Where the app appears

The app has no tile of its own on the desk home screen and no separate sidebar. The Kenya menu groups are added to the **Education** sidebar:

| Sidebar group | Contents |
|---|---|
| Student Management (added to Education's own group) | Student Transition, Student Pathway Choice, CBC Pathway, CBC Track, CBC Subject Combination |
| CBC Curriculum | CBC Level, CBC Learning Area, CBC Strand, CBC Sub Strand, CBC Learning Outcome |
| Transport | Transport Route, Transport Vehicle, Transport Subscription |
| Meals & Feeding | Meal Programme, Daily Meal Record, Student Meal Subscription |
| MoE Compliance | MoE Return Template, MoE Return Submission |
| Library | Library Copy, Library Circulation, Library Settings |
| Timetabling | Timetable Period, Timetable Requirement, Timetable Availability, Timetable Run |
| Teaching Preparation | Scheme of Work, Lesson Plan, Exam Paper |
| Bursaries & Collections | Bursary Sponsor, Fee Pledge, Bursary Award, Payment Channel, Electronic Collection |
| Parents | Guardian Consent, Scheduled Message, Parent Login Log |
| Kenya Setup | Kenya County, Kenya Sub County |

![Education Home with Kenya cards and the Education sidebar](../images/quick-start-01-education-home.png)

## Next steps

1. Open [Education Settings](education-settings.md) and fill in the school details.
2. Check who gets which role in [Roles and permissions](roles-and-permissions.md).
3. Follow the [Quick start](quick-start.md) checklist.
