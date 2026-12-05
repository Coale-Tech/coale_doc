---
title: Student Pathway Choice
order: 450
---

A **Student Pathway Choice** records one learner's Senior School subject-combination preferences for an academic year (a first and an optional second [CBC Subject Combination](cbc-subject-combination.md) with a rationale), and then the school's review and final placement. It runs through the native Workflow **CBC Pathway Placement** (Draft, Submitted, Approved, Rejected, Placed). A choice in state **Placed** is the authoritative placement record and can no longer be edited. The step-by-step process is in [Pathway choice and placement](../workflows/pathway-choice-and-placement.md).

![Student Pathway Choice list with one choice in each of the Placed, Draft, Rejected and Submitted states](../images/student-pathway-choice-01-list.png)

![Submitted pathway choice for Imani Chebet: choices read-only, Verified Guardian Consent ticked with its consent evidence, KJSEA Score Basis 368](../images/student-pathway-choice-02-submitted-form.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Student | `student` | Link → Student | Yes | Set once. Read-only after Draft. List column. |
| Academic Year | `academic_year` | Link → Academic Year | Yes | Set once. A new form fills it with **Current Academic Year** from Education Settings; the server also defaults it. New and Draft choices must use the current academic year. List column. |
| Workflow State | `workflow_state` | Link → Workflow State |  | Default `Draft`. Read-only; changed only by workflow actions. List column, colour-coded (Draft grey, Submitted orange, Approved blue, Rejected red, Placed green). |
| First Choice | `first_choice` | Link → CBC Subject Combination | Yes | Picker shows only combinations with **Available for Choices** ticked. Read-only after Draft. List column. |
| Second Choice | `second_choice` | Link → CBC Subject Combination |  | Must differ from the first choice. Read-only after Draft. |
| Rationale | `rationale` | Small Text |  | The family's reason for the choice. Read-only after Draft. |
| Verified Guardian Consent | `guardian_consent` | Check |  | Computed on every save from the latest active Data Sharing consent of a guardian linked to this student. A checkbox alone cannot grant consent. Default `0`. Read-only. |
| Consent Evidence | `guardian_consent_record` | Link → Guardian Consent |  | The [Guardian Consent](guardian-consent.md) record that satisfied the check. Read-only. |
| **Academic Review** section | | | | |
| KJSEA Score Basis | `kjsea_basis` | Int |  | Server-derived from the protected **KJSEA Score** on the Student (`kenya_kjsea_score`); copied on every Draft save and frozen once the choice leaves Draft. Read-only. Permission level 1: visible to Academic Admin and Head Teacher only. |
| Placement | `placement` | Link → CBC Subject Combination |  | The combination the learner is placed in. Editable only in Approved or Rejected. Save the selection before using **Place** or **Override Place**. Permission level 1. List column. |
| Approved By | `approved_by` | Link → User |  | Set by the server to the user who ran **Approve**. Read-only. |
| Placed By | `placed_by` | Link → User |  | Set by the server to the user who placed the learner. Read-only. |
| **Head Teacher Override** section | | | | |
| Override Reason | `override_reason` | Small Text |  | Required for every Head Teacher override; also permits a full or non-preferred combination. Editable only in Approved or Rejected. Save before **Override Place**. Permission level 2: Head Teacher only. |
| Overridden By | `override_by` | Link → User |  | Set by the server when a placement used the Head Teacher override. Read-only. |
| Active Student-Year Key | `active_key` | Data |  | Hidden, unique. A hash of student and academic year, set while the choice is not Rejected; the unique index enforces one active choice per learner per year at database level. |

## Naming and type

- Naming: `format:EDK-PCH-{YYYY}-{#####}` (for example `EDK-PCH-2026-00055`). Title field: **Student**.
- Not submittable: every workflow state keeps document status 0 (draft). Changes are tracked.
- Links to Student, Academic Year, [CBC Subject Combination](cbc-subject-combination.md) (three fields), [Guardian Consent](guardian-consent.md) and User.

## Workflow: CBC Pathway Placement

Shipped as `fixtures/cbc_pathways_workflow.json` (active, no e-mail alerts, action confirmation on). The workflow state field is `workflow_state`.

| State | Doc status | Who may edit (Workflow "allow edit") |
|---|---|---|
| Draft | 0 | All |
| Submitted | 0 | All |
| Approved | 0 | All |
| Rejected | 0 | All |
| Placed | 0 | Academic Admin |

| From | Action | To | Allowed role |
|---|---|---|---|
| Draft | Submit Choice | Submitted | Guardian, Student |
| Submitted | Approve | Approved | Academic Admin |
| Submitted | Reject | Rejected | Academic Admin |
| Approved | Place | Placed | Academic Admin |
| Approved | Override Place | Placed | Head Teacher |
| Rejected | Override Place | Placed | Head Teacher |

The controller enforces the same transition table on every save (including REST and portal saves), so a transition cannot be forced by writing `workflow_state` directly: `You cannot perform this pathway workflow transition.` Even though the Workflow allows Academic Admin edits in Placed, the permission hook refuses every write to a Placed choice.

## Permissions

DocType permissions:

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Guardian | Yes | Yes | Yes |  |  |
| Student | Yes | Yes | Yes |  |  |
| Academic Admin | Yes | Yes |  |  | Report, Print |
| Head Teacher | Yes | Yes |  |  | Report, Print |
| Instructor | Yes |  |  |  | Report |
| Academic Admin (level 1) | Yes | Yes |  |  |  |
| Head Teacher (level 1) | Yes | Yes |  |  |  |
| Head Teacher (level 2) | Yes | Yes |  |  |  |

These are narrowed per record by `pathways.choice_has_permission` and the list filter `pathways.choice_query_conditions` (registered in `hooks.py`):

| Action | Who |
|---|---|
| Read, list, print, report | Academic Admin, Head Teacher and Instructor see every choice. A Guardian or Student sees only choices of a student linked to them (the Student's **User** is them, or one of their Guardian records is in the Student's guardians table). |
| Create | Only a user with the Guardian or Student role, and only for a linked student. Staff cannot create a choice on a learner's behalf. |
| Write | Nobody once the stored state is **Placed** (except Administrator). Academic Admin and Head Teacher in any other state. A linked Guardian or Student only while the stored state is **Draft**. |
| Delete | Not granted to any role. |

Permission levels mean guardians and students never see **KJSEA Score Basis** or **Placement**, and only the Head Teacher can see and fill **Override Reason**.

## Controller behaviour

`validate_choice` in `pathways.py` runs on every save. In order:

1. Defaults **Academic Year** to the current academic year (`Set the Current Academic Year in Education Settings first.` if none is set) and **Workflow State** to Draft.
2. Checks the transition. A new choice must start in Draft (`New pathway choices must start in Draft.`). A Placed choice cannot be saved (`A placed choice is the authoritative placement and cannot be edited.`). The state change must be in the transition table for one of the user's roles.
3. While the stored state is Draft, only the student or a linked guardian can save it: `Only the student or a linked guardian may edit or submit this choice.` (this also blocks staff). After Draft, any change to student, academic year, first choice, second choice or rationale is rejected: `Student choices cannot be changed after submission.`
4. Student and academic year cannot change after creation (`Student and academic year cannot be changed.`); a new or Draft choice must be for the current year (`New or draft choices must use the current academic year.`).
5. Copies the Student's **KJSEA Score** into **KJSEA Score Basis** while in Draft; afterwards the basis is frozen (`KJSEA basis is protected.`).
6. **Approved By**, **Placed By** and **Overridden By** cannot be set by hand: `Approval and placement audit fields are server managed.`
7. Only one non-Rejected choice per student and academic year: `Only one active pathway choice is allowed per student and academic year.` A Rejected choice frees the slot, so a new Draft can be created.
8. First choice required (`A first-choice combination is required.`), choices must differ (`First and second choices must be different combinations.`), and each must be available (`The selected subject combination is not available.`) on a confirmed track (`The combination must use a confirmed track in its pathway.`).
9. Looks up the latest Data Sharing consent of each guardian linked to the student and fills **Verified Guardian Consent** and **Consent Evidence**. Moving to Submitted, Approved or Placed without an active consent is rejected: `A linked guardian's active Data Sharing consent is required before submission or placement.` A new Draft without consent shows the form intro `A linked guardian must grant Data Sharing consent before Submit Choice.`
10. On **Approve**, sets **Approved By** to the current user.
11. Before placement, **Placement** and **Override Reason** may be filled only after review (Approved or Rejected) by Academic Admin or Head Teacher (`Only reviewers may prepare placement details after review.`), and **Override Reason** only by the Head Teacher (`Only the Head Teacher may give a placement override reason.`).
12. On placement: **Placement** is required (`Select a placement combination first.`) and must be an available combination on a confirmed track. The combination row is locked while placed learners for that year are counted. A placement is an **override** when the user has the Head Teacher role and the override reason is not blank. Without the Academic Admin role, an override is mandatory (`Head Teacher override placement requires a reason.`). An override is also mandatory when the choice was Rejected, the combination is already at capacity for the year, or the placement is neither the first nor the second choice: `This placement requires a Head Teacher override with a reason.` The server then sets **Placed By**, and **Overridden By** for overrides.

The whitelisted method `frappe_education_kenya.pathways.get_current_academic_year` (GET) returns the current academic year to users who can read CBC Subject Combination; the form uses it to pre-fill **Academic Year**. `frappe_education_kenya.pathways.choose_pathway` (POST, Guardian or Student only) creates or updates the learner's Draft choice; it is what the guardian portal calls (see [Parent portal and consent](../workflows/parent-portal-and-consent.md)).

## Related pages

- [Pathway choice and placement](../workflows/pathway-choice-and-placement.md)
- [CBC Subject Combination](cbc-subject-combination.md)
- [CBC Pathway](cbc-pathway.md)
- [Guardian Consent](guardian-consent.md)
- [Pathway Placement by Combination report](../reports/pathway-placement-by-combination.md)
- [Learner identifiers and profiles](../workflows/learner-identifiers-and-profiles.md) (KJSEA score on the Student)
