---
title: Fixtures and seed data
order: 20
---

Installing Education Kenya creates a set of reference records so the app works on day one: CBC levels, learning areas, counties, MoE return templates, roles and more. It does not create CBC strands, sub-strands, learning outcomes or sub-counties. This page lists what you get, what you must add yourself, and how to load it with Data Import.

## What installs

The records below are created when you run `bench --site <site> install-app frappe_education_kenya`, or by a patch during the first `bench migrate`.

| Record type | Count | Source | Detail |
|---|---|---|---|
| CBC Level | 14 | Install | `ECDE_PP1`, `ECDE_PP2`, `PRI_G1` to `PRI_G6`, `JSS_G7` to `JSS_G9`, `SSS_G10` to `SSS_G12`. See [CBC Level](../reference/cbc-level.md). |
| CBC Learning Area | 50 | Patch `seed_cbc_curriculum_data` | Spread over the 14 levels, flagged as standard. |
| Kenya County | 47 | Install | Named by the three-digit county code (`001` to `047`). See [Kenya County](../reference/kenya-county.md). |
| MoE Return Template | 10 | Install | `EMIS-001` to `EMIS-010`. See [MoE Return Template](../reference/moe-return-template.md). |
| Grading Scale | 1 | Install | `CBC Performance Levels`: PL1 from 80, PL2 from 65, PL3 from 50, PL4 from 0. |
| Meal Type | 5 | Install | Used by [Meals and feeding](../workflows/meals-and-feeding.md). |
| Student Category | 4 | Install | Day Scholar, Boarder, Quarter Boarder, Weekly Boarder. |
| Role | 9 | Install | Transport Manager, Catering Manager, MoE Reporter, Kitchen Staff, Academic Admin, Librarian, Bursar, Head Teacher, Education Manager. |
| CBC Pathway | 3 | Install | STEM (4 tracks), Social Sciences (2 tracks), Arts and Sports (2 tracks). The tracks are created unconfirmed; see [Pathway choice and placement](../workflows/pathway-choice-and-placement.md). |
| Workflow | 6 | Install and migrate | CBC Pathway Placement, Kenya Exam Paper Approval, Kenya Lesson Plan Approval, Kenya Scheme of Work Approval, Kenya Electronic Collection, Kenya Bursary Award. |
| Custom Sidebar | 1 | Fixture | `Education Kenya Navigation`, attached to the Education module. |
| Notification | 1 | Install | `Fee Payment SMS`, sent to the customer when a fee payment is received. It is a normal Notification record, so you can edit or disable it. |
| Custom Fields | many | Install and migrate | See [Custom fields](../reference/custom-fields.md). |
| Education Settings values | one set | First install only | Defaults for the Kenya fields. School name is `Your School Name`, school code `SCH001`, school type `Public (Day)` and currency `KES` until you change them. See [Education Settings](../getting-started/education-settings.md). |
| Education home | merged | Install and migrate | Number cards, charts and shortcuts are added to the Education workspace. |

Only the install steps that create the CBC levels, counties and MoE templates are limited to first install. Roles, custom fields, the grading scale, meal types, student categories, workflows and the Education home are checked again on every migrate and only fill in what is missing. See [Upgrades and patches](upgrades-and-patches.md).

## What does not install

| Not included | What you do |
|---|---|
| CBC Strands | Add them yourself. See [Add the CBC curriculum](#add-the-cbc-curriculum). |
| CBC Sub-Strands | Add them yourself. |
| CBC Learning Outcomes | Add them yourself. |
| Kenya Sub Counties | Add them yourself. See [Add sub-counties](#add-sub-counties). |
| Fee structures, programs, student groups, instructors | These are ERPNext and Education records that belong to your school. |
| School logo, real school identity | Enter them in Education Settings. |

The `fixtures` list in the app also names strands, sub-strands, outcomes and sub-counties, but the app ships no files for them. On a new site those lists are empty until you load your own.

## How fixtures sync

A fixture is a JSON file that Frappe re-imports on every `bench migrate`. The app ships two:

| File | Record | Effect on your edits |
|---|---|---|
| `custom_sidebar.json` | Custom Sidebar `Education Kenya Navigation` | A migrate overwrites local changes to this sidebar. Make changes in a separate Custom Sidebar of your own. |
| `cbc_pathways_workflow.json` | Workflow `CBC Pathway Placement` | A migrate overwrites local changes to this workflow. Copy the workflow under a new name if you need a different one. |

The workflows for bursary awards, electronic collections, scheme of work, lesson plans and exam papers are loaded by the app's setup code on every migrate. They also replace local edits to the same workflow names.

## Add the CBC curriculum

Strands, sub-strands and outcomes form a chain. Create or import them in this order, because each one links to the one before:

| Order | DocType | Key field (becomes the record ID) | Required fields | Links to |
|---|---|---|---|---|
| 1 | CBC Learning Area (already seeded) | Learning Area Code | Name, Category, Applicable CBC Levels | CBC Level |
| 2 | CBC Strand | Strand Code | Strand Name, Learning Area, CBC Level | CBC Learning Area, CBC Level |
| 3 | CBC Sub Strand | Sub Strand Code | Sub Strand Name, Strand | CBC Strand |
| 4 | CBC Learning Outcome | Outcome Code | Outcome Description, Sub Strand | CBC Sub Strand |

Codes must be unique across the whole site, not only within one grade or learning area. A pattern that stays unique is `<level>-<area>-<strand>`, for example `G4-MATH-NUM` for a Grade 4 Mathematics strand called Numbers. In every import file, a link column holds the ID of the target record: the level code (`PRI_G4`), the learning area code, the strand code and so on.

System Manager and Academic Admin can create and edit these records. Instructors can read them. For the full field list see [CBC curriculum](../reference/cbc-curriculum.md), and for how teachers use the records see [CBC curriculum setup](../workflows/cbc-curriculum-setup.md).

## Add sub-counties

Sub-counties are optional. Students and guardians can link to one through the Student **Kenya** fields.

| Column | Required | Notes |
|---|---|---|
| Sub-County Name | Yes | |
| County | Yes | The county code from the Kenya County list, for example `047`. |
| Constituency | No | |
| Ward | No | |

A sub-county record gets a random ID, and nothing stops you from creating the same sub-county twice. Check the list before importing again.

## Load records with Data Import

Use the standard Frappe Data Import tool for any of the DocTypes above.

1. Open **Data Import** and choose **New**.
2. Set **Document Type** (for example `CBC Strand`) and **Import Type** to **Insert New Records**.
3. Choose **Download Template** (with or without example data) to get the exact column headings, fill the sheet in a spreadsheet and save it as CSV or XLSX.
4. Attach the file and choose **Start Import**. Run the import in the order of the table above.
5. Check **Import Log** for any rows that failed, correct them in the sheet and import again.

A **Table MultiSelect** column such as **Applicable CBC Levels** takes the level codes in the template's own format; download the template to see it. Run **Start Import** on a test copy first when you load a large curriculum.

To change records you imported earlier, use **Update Existing Records** with the `ID` column.

> **Unverified:** the exact column headings come from each DocType's labels as listed above. Download the template from your own site to confirm them before filling a large sheet.

## Check what you have

Open the list view of each DocType and read the count at the bottom, or call the API as a user with read permission:

```
curl -s -H "Authorization: token <api_key>:<api_secret>" \
  "https://<site>/api/method/frappe.client.get_count?doctype=CBC%20Strand"
```

On a new install you should see 14 CBC Levels, 50 Learning Areas, 47 Kenya Counties and 10 MoE Return Templates, and 0 Strands, Sub-Strands, Outcomes and Sub-Counties.

## Take your data to another site

The app does not export your curriculum for you. To move strands, sub-strands and outcomes to another site, export them with the **Export** option of the list view (or the Data Import template with data) and import the file on the target site.

> **Unverified:** running `bench export-fixtures` was not tested. The app's fixture list includes every Custom Field and Property Setter on the site, so do not run it on a shared bench without checking the output.

## Related pages

- [Scheduled jobs](scheduled-jobs.md)
- [Upgrades and patches](upgrades-and-patches.md)
- [Installation](../getting-started/installation.md)
- [Architecture](../developer/architecture.md)
