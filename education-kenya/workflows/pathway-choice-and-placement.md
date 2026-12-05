---
title: Pathway choice and placement
order: 50
---

Grade 9 learners choose a Senior School pathway and subject combination for Grade 10. This page follows one choice from start to finish. The school first publishes the combinations it offers. A guardian grants Data Sharing consent, and the family saves and submits a first and second choice on the guardian portal. The **Academic Admin** approves or rejects it, then places the learner in a combination, within its capacity. The **Head Teacher** can override the rules with a written reason. The record is a [Student Pathway Choice](../reference/student-pathway-choice.md) and moves through the native Workflow **CBC Pathway Placement**:

| From | Action | To | Who |
|---|---|---|---|
| Draft | Submit Choice | Submitted | The learner or a linked guardian |
| Submitted | Approve / Reject | Approved / Rejected | Academic Admin |
| Approved | Place | Placed | Academic Admin |
| Approved or Rejected | Override Place | Placed | Head Teacher, with a reason |

## Before you start

- Set **Current Academic Year** in [Education Settings](../getting-started/education-settings.md). Every new choice is for that year.
- The learner's **KJSEA Score** should be on the Student record, so reviewers can see it. Only Academic Admin, Head Teacher and Education Manager can enter it. See [Learner identifiers and profiles](learner-identifiers-and-profiles.md).
- The learner must have at least one Guardian in the **Guardians** table of the Student. For the portal, the guardian needs a website user with the **Guardian** role, linked in the Guardian's **User** field (or, if the Guardian has no user, an e-mail address that matches the user's login).
- Roles: **Academic Admin** to set up combinations, review and place; **Head Teacher** for overrides. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Steps

### 1. Confirm the tracks the school offers (Academic Admin)

Go to **Education > Student Management > CBC Pathway** and open each pathway (STEM, Social Sciences, Arts and Sports). The app installs the three pathways with draft track labels. In the **Tracks** table, tick **School-confirmed Label** on every track the school has checked against current Ministry guidance, then save. Learners can only choose combinations on confirmed tracks. See [CBC Pathway](../reference/cbc-pathway.md).

![CBC Pathway STEM with its Tracks table, Pure Sciences and Applied Sciences confirmed](../images/cbc-pathway-01-form.png)

### 2. Create the subject combinations (Academic Admin)

Go to **Education > Student Management > CBC Subject Combination** and click **+ Add CBC Subject Combination**. Fill in:

- **Combination Name**, for example `STEM Pure Sciences A`;
- **Pathway** and **Track**;
- **Capacity per Academic Year**, the number of places for the year;
- the **Subjects** table: core and elective courses.

Tick **Available for Choices** and save. Repeat for each combination you offer. A combination on an unconfirmed track can be saved, but only with **Available for Choices** unticked. See [CBC Subject Combination](../reference/cbc-subject-combination.md).

![A combination on the unconfirmed Arts track, saved with Available for Choices unticked](../images/pathway-choice-and-placement-02-draft-track-combination.png)

### 3. Grant Data Sharing consent (guardian, on the portal)

The guardian signs in, opens `/guardian`, picks the learner and opens the **Consent** tab. They choose Purpose **Data Sharing** and Decision **Grant consent**, then click **Record consent decision**. The page shows `Consent decision recorded.` A choice cannot be submitted, approved or placed until a linked guardian's latest Data Sharing decision is Granted. Full details are in [Parent portal and consent](parent-portal-and-consent.md).

![Guardian portal Consent tab after granting Messaging and Data Sharing consent](../images/parent-portal-and-consent-05-consent-recorded.png)

### 4. Save a draft choice (guardian or learner, on the portal)

On the **Pathways** tab, choose a **First choice** and, optionally, a **Second choice** from the combinations that are available for choices. Add a **Rationale** and click **Save draft choice**.

![Pathways tab of the guardian portal with First choice, Second choice and Rationale](../images/pathway-choice-and-placement-07-portal-pathway-form.png)

The page shows `Pathway choice saved as Draft. Submit it using the workflow after guardian consent.` The family can change and save the draft as often as they like.

![Saved draft pathway choice with status Draft and the submit confirmation](../images/pathway-choice-and-placement-08-portal-draft-saved.png)

A guardian or learner with Desk access can also use **+ Add Student Pathway Choice** in Desk. Until a linked guardian has granted Data Sharing consent, the new form shows `A linked guardian must grant Data Sharing consent before Submit Choice.`

![New Student Pathway Choice form in Desk with the Data Sharing consent reminder](../images/pathway-choice-and-placement-03-new-choice-intro.png)

### 5. Submit the choice (guardian or learner)

On the **Pathways** tab, tick **I confirm that this saved draft is ready for submission.** and click **Submit saved pathway choice**. The page shows `Pathway choice submitted for approval.` After that the family can no longer edit the choice. The tab then reads `Your choice is with the academic office. Contact them for changes or placement information.` In Desk, the same step is **Actions > Submit Choice**.

When the choice is submitted, the system freezes the learner's KJSEA score into **KJSEA Score Basis** and records which consent was used in **Consent Evidence**.

### 6. Review the choice (Academic Admin)

Go to **Education > Student Management > Student Pathway Choice**. Filter by **Workflow State** = Submitted. Open a choice and check:

- the first and second choices and the rationale;
- **Verified Guardian Consent** and **Consent Evidence**;
- **KJSEA Score Basis** (visible only to Academic Admin and Head Teacher).

![Submitted choice with Verified Guardian Consent, Consent Evidence and KJSEA Score Basis](../images/student-pathway-choice-02-submitted-form.png)

Click **Actions > Approve** or **Actions > Reject** and confirm. **Approve** records you in **Approved By**. The choices themselves cannot be edited after submission. If the family needs a different choice, reject it. A rejected choice frees the learner's slot for the year, so the family can save a new draft.

![Approved choice for Jabari Owino, ready for placement](../images/pathway-choice-and-placement-04-approved.png)

### 7. Place the learner (Academic Admin)

On the Approved choice, select the **Placement** combination in the **Academic Review** section and click **Save**. Then click **Actions > Place**.

![Actions menu on an approved choice showing Place and Override Place](../images/pathway-choice-and-placement-05-place-actions.png)

A normal **Place** is allowed only if all of these are true:

- the choice is Approved;
- the placement is the learner's first or second choice;
- the combination still has room for the year (placed learners are fewer than **Capacity per Academic Year**).

The state becomes **Placed** and **Placed By** records you. A Placed choice is final and nobody can edit it.

![Placed choice showing Placement STEM Pure Sciences A, Approved By and Placed By](../images/pathway-choice-and-placement-09-placed-form.png)

### 8. Override when the rules do not fit (Head Teacher)

Use an override to place a rejected choice, to place a learner in a combination they did not choose, or to place them in a combination that is already full. Open the Approved or Rejected choice. Set **Placement**, write the **Override Reason** in the **Head Teacher Override** section, click **Save**, then **Actions > Override Place**. The choice becomes Placed. **Placed By** and **Overridden By** record the Head Teacher. Only users with the Head Teacher role see the Override Reason field.

![Rejected choice showing the empty Placement field and the Head Teacher Override section](../images/pathway-choice-and-placement-06-rejected-override-section.png)

## What happens in the background

- **Verified Guardian Consent** is recalculated on every save from the latest Data Sharing decision of each guardian currently linked to the learner. Ticking the box by hand has no effect.
- A learner can have only one active (not Rejected) choice per academic year. The database enforces this as well.
- When a placement is saved, the system locks the combination and counts its placed learners for the year, so two reviewers cannot both take the last place.
- Once a choice uses a combination and has been submitted, that combination's pathway, track and subjects can no longer be changed. Its capacity can be raised, but not lowered below the number already placed.
- Every state change is checked against the workflow table on the server, including changes made through the portal or the API.

## Check the result

- The **Student Pathway Choice** list shows each learner's state and placement.

  ![Student Pathway Choice list with Placed, Draft, Rejected and Submitted choices](../images/student-pathway-choice-01-list.png)

- The [Pathway Placement by Combination report](../reports/pathway-placement-by-combination.md) shows placed learners, capacity and remaining places per combination.

  ![Pathway Placement by Combination report showing one learner placed in STEM Pure Sciences A](../images/pathway-placement-by-combination-01-report.png)

## Common problems

| Message | Cause and fix |
|---|---|
| `A linked guardian's active Data Sharing consent is required before submission or placement.` | No linked guardian's latest Data Sharing decision is Granted. Ask the guardian to grant it on the portal, or have a System Manager record a signed paper form. |
| `Only one active pathway choice is allowed per student and academic year.` | The learner already has a choice that is not Rejected. Use that one, or reject it first. |
| `First and second choices must be different combinations.` | Pick two different combinations, or leave **Second choice** empty. |
| `The selected subject combination is not available.` | The combination has **Available for Choices** unticked. Choose another, or ask the Academic Admin to enable it. |
| `Only the student or a linked guardian may edit or submit this choice.` | Staff cannot create or edit a draft for a learner. The family must do it. |
| `Student choices cannot be changed after submission.` | Reviewers can only approve, reject or place. Reject the choice so the family can start again. |
| `Select a placement combination first.` | Set **Placement** and save before clicking **Place**. |
| `This placement requires a Head Teacher override with a reason.` | The choice was Rejected, the combination is full, or the placement was not one of the learner's choices. The Head Teacher must use **Override Place** with a reason. |
| `Your pathway choice has already been submitted and is read-only.` (portal) | The family tried to save after submitting. Contact the academic office. |
| `Subject combinations are not available yet. Contact the academic office.` (portal) | No combination has **Available for Choices** ticked. |
