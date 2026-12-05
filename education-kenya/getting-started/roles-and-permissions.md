---
title: Roles and permissions
order: 30
---

Education Kenya creates nine roles on install and adds permission rows for them to its own DocTypes and to a few stock ones. On top of the usual DocType permissions, several DocTypes have row-level rules that decide which individual records a user can open. This page lists the roles, the permission matrix, and those extra rules.

## The nine roles

All nine are created with desk access by the install hook if they do not exist yet.

| Role | Typical user | Main areas |
|---|---|---|
| Education Manager | School administrator | Edits [Education Settings](education-settings.md) (including the Finance and School links). |
| Head Teacher | Head teacher, deputy | Almost everything for read and write: students, curriculum, assessment, transitions, MoE returns, transport, meals, pledges, pathways. Publishes results to guardians. |
| Academic Admin | Director of studies, registrar | Curriculum, assessments, student transitions, timetable, pathways and teaching preparation. Changes learner identifiers. Publishes results to guardians. |
| Bursar | Accounts clerk | Fee pledges, bursary awards and sponsors, electronic collections, payment channels, Payment Entry, and read access to Fees, Sales Invoice, Account, Cost Center and Mode of Payment. Creates transport invoices. |
| Transport Manager | Transport officer | Transport routes, vehicles and subscriptions. |
| Catering Manager | Cook-in-charge, caterer | Meal programmes, daily meal records and meal subscriptions. |
| Kitchen Staff | Kitchen assistant | Meal records (see the matrix and the [Meal Programme](../reference/meal-programme.md) page). |
| MoE Reporter | Records officer | MoE return templates and submissions. |
| Librarian | School librarian | Library settings, copies and circulation. |

The roles **Guardian**, **Student** and **Instructor** are stock Education roles. The app grants them access to its own DocTypes where the matrix below shows it (for example guardians read their own children's pledges and results through the [guardian portal](../workflows/parent-portal-and-consent.md)).

The permission hooks for transport, meals and MoE records also accept a role named `Kenya System Administrator`. The app does not create that role. If you create it and assign it to a user, that user passes those three hooks.

## Permission matrix

Each cell lists the permission types the role holds at permission level 0: **R** read, **W** write, **C** create, **D** delete, **S** submit, **X** cancel, **sel** select only (the role can pick the record in a link field but not open it). An empty cell means the role has no permission row. DocTypes that are child tables have no rows of their own. System Manager rows follow the stock Frappe pattern.

| DocType | System Manager | Academic Admin | Head Teacher | Instructor | Bursar | Librarian | Transport Manager | Catering Manager | Kitchen Staff | MoE Reporter | Guardian | Student |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bursary Award |  |  | RW |  | RWC |  |  |  |  |  | R |  |
| Bursary Sponsor |  |  | R |  | RWC |  |  |  |  |  |  |  |
| CBC Learning Area | RWCD | RWCD |  | R |  |  |  |  |  |  |  |  |
| CBC Learning Outcome | RWCD | RWCD |  | R |  |  |  |  |  |  |  |  |
| CBC Level | RWCD | R |  | R |  |  |  |  |  |  |  |  |
| CBC Pathway |  | RWC | R | R |  |  |  |  |  |  | R | R |
| CBC Strand | RWCD | RWCD |  | R |  |  |  |  |  |  |  |  |
| CBC Sub Strand | RWCD | RWCD |  | R |  |  |  |  |  |  |  |  |
| CBC Subject Combination |  | RWC | R | R |  |  |  |  |  |  | R | R |
| Daily Meal Record | RWCD |  |  |  |  |  |  | RWCD | RWC |  |  |  |
| Electronic Collection | RWC |  | R |  | RWC |  |  |  |  |  |  |  |
| Exam Paper | RWCD | RWC | R | RWC |  |  |  |  |  |  | R | R |
| Fee Pledge |  |  | R |  | RWC |  |  |  |  |  | R |  |
| Guardian Consent | RWC | R | R |  | R |  |  |  |  |  | RWC |  |
| Kenya County | RWCD |  |  |  |  |  |  |  |  |  |  |  |
| Kenya Sub County | RWCD |  |  |  |  |  |  |  |  |  |  |  |
| Lesson Plan | RWCD | RW | R | RWC |  |  |  |  |  |  |  |  |
| Library Circulation |  | R | RW | R | RW | RWC |  |  |  |  | R | R |
| Library Copy |  | R | R | R | R | RWCD |  |  |  |  | R | R |
| Library Settings |  |  | RW |  |  | RW |  |  |  |  |  |  |
| Meal Programme | RWCD | R |  |  | R |  |  | RWCD | sel |  |  |  |
| Meal Type | RWCD | R |  |  | sel |  |  | RWC |  |  |  |  |
| MoE Return Submission | RWCD | RWC | R |  |  |  |  |  |  | RWCD |  |  |
| MoE Return Template | RWCD | R |  |  |  |  |  |  |  | R |  |  |
| Parent Login Log | R |  | R |  | R |  |  |  |  |  |  |  |
| Payment Channel | RWC |  |  |  | sel |  |  |  |  |  |  |  |
| Scheduled Message | RWC | RWC | RWC |  | RWC |  |  |  |  |  |  |  |
| Scheme of Work | RWCD | RW | RW | RWC |  |  |  |  |  |  |  |  |
| Student Meal Subscription | RWCD |  |  |  | RWC |  |  | RWCD |  |  |  |  |
| Student Pathway Choice |  | RW | RW | R |  |  |  |  |  |  | RWC | RWC |
| Student Transition | RWCDSX | RWCDSX |  | RWC |  |  |  |  |  |  |  |  |
| Timetable Availability |  | RWCD | R | RWCD |  |  |  |  |  |  |  |  |
| Timetable Period |  | RWCD | R | R |  |  |  |  |  |  |  |  |
| Timetable Requirement |  | RWCD | R | R |  |  |  |  |  |  |  |  |
| Timetable Run |  | RWCD | R | R |  |  |  |  |  |  |  |  |
| Transport Route | RWCD |  | RW |  | R |  | RWCD |  |  |  |  |  |
| Transport Subscription | RWCD |  | RW |  | RWC |  | RWCD |  |  |  |  |  |
| Transport Vehicle | RWCD | R | sel |  |  |  | RWCD |  |  |  |  |  |


Two DocTypes have fields at permission level 1. Only the roles named below can edit those fields.

| Permission level | DocType | Roles allowed to edit |
|---|---|---|
| 1 | Student: **KEMIS Unique Learner ID**, **SHA Number**, **KJSEA Year**, **KJSEA Assessment Number**, **KJSEA Score** | Academic Admin, Head Teacher, Education Manager (read and write). Any other user who changes one of these values receives `Only Academic Admin, Head Teacher or Education Manager may change Kenyan learner identifiers.` The UPIN, NEMIS number and birth certificate number are at level 0 and follow the normal Student permissions. |
| 1 | Assessment Result (**Published To Guardian**) | System Manager, Academic Admin, Head Teacher (read and write). The change is also checked in code: other users receive a permission error. |

## Row-level rules

These rules run in addition to the matrix. The user must pass both.

| DocType | Rule |
|---|---|
| Transport Route, Transport Vehicle | System Manager, Head Teacher, Transport Manager and the role `Kenya System Administrator` pass. Bursar passes for read, select, report and print only. |
| Daily Meal Record | System Manager, Head Teacher, Catering Manager and `Kenya System Administrator` pass. |
| MoE Return Submission | System Manager, Head Teacher, MoE Reporter and `Kenya System Administrator` pass. |
| Library Copy, Library Circulation | Librarian, Bursar, Head Teacher, Academic Admin and Instructor pass. A guardian or student can read, print and select only the loans of a linked student (and the copies on those loans). See [Library circulation](../workflows/library-circulation.md). |
| Guardian Consent | System Manager has full access. Bursar, Head Teacher and Academic Admin can read, report, export, print and select. A guardian sees and edits only the consents for their own linked children. See [Parent portal and consent](../workflows/parent-portal-and-consent.md). |
| Student Pathway Choice | Academic Admin, Head Teacher and Instructor can read. Guardians and students can create a choice for a linked student and edit it while it is a Draft. Academic Admin and Head Teacher can edit until it is Placed; a Placed choice cannot be edited. See [Pathway choice and placement](../workflows/pathway-choice-and-placement.md). |
| Scheme of Work, Lesson Plan, Exam Paper | Students and guardians have no access, except that they can read an Exam Paper once it is Released and its release time has passed. An instructor sees only their own records. Academic Admin, Head Teacher and System Manager manage all of them. Released records cannot be edited, and Locked records only by System Manager. See [Scheme, lesson and exam planning](../workflows/scheme-lesson-and-exam-planning.md). |
| Question, Quiz, File | Follow the access of the Exam Papers that use them; a question on an Approved, Locked or Released paper cannot be changed. |
| Fee Pledge, Bursary Award | System Manager, Bursar, Head Teacher, Accounts Manager and Accounts User have the normal access. Anyone else can only read, select and print the pledges and awards of students they are a guardian of. See [Fee pledges and bursaries](../workflows/fee-pledges-and-bursaries.md). |
| Timetable Availability | Academic Admin can edit any record. Everyone with matrix access can read. An instructor can edit only their own availability, matched through the Instructor's Employee user. See [Timetable generation](../workflows/timetable-generation.md). |

## Select permission on linked records

A link field only works if the user can select the target record. When the app is installed or migrated it adds the select permission that each role needs on the stock DocTypes its own forms link to. For example Academic Admin gets select on Academic Term, Academic Year, Course, Guardian, Instructor, Program, Question, Room and Student Group; Bursar gets select on Academic Term, Customer, Guardian and Student. Select exposes names and titles only. The rows are added without removing any permission you have set yourself.

## Assigning roles

1. Open **Users** > the user.
2. In **Roles**, tick the roles from the table above.
3. Save. The user must reload the desk for the new menus to show.

![The sandbox user with the Kenya roles](../images/roles-and-permissions-01-user-roles.png)

## Related pages

- [Troubleshooting](../administration/troubleshooting.md)
- [Education Settings](education-settings.md)
- [Hooks and events](../developer/hooks-and-events.md)
