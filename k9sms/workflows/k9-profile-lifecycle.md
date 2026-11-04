---
title: K9 profile and asset lifecycle
order: 10
---

The **K9 Profile** is the master record for one dog. Every other DocType (assignments, deployments, medical records, training, feeding) links to it, and the profile carries the summary values those documents keep up to date. This page follows one dog from registration to retirement. Field-by-field detail is in the [K9 Profile reference](../reference/k9-profile.md).

## Lifecycle at a glance

```mermaid
stateDiagram-v2
    [*] --> Active: create profile
    Active --> InTraining
    InTraining --> Active
    Active --> MedicalLeave
    MedicalLeave --> Active
    Active --> LightDuty
    LightDuty --> Active
    Active --> Retired
    Active --> Deceased
    Active --> Transferred
```

The status field is a free Select: any value of `Active`, `In Training`, `Medical Leave`, `Light Duty`, `Retired`, `Deceased`, `Transferred` can be chosen at any time. The code does not restrict which status may follow which, it only demands a reason for five of them (below).

## 1. Register the dog

Open **K9 Management** > **Profiles** > **K9 Profile** > **New** (`/desk/k9-profile/new`). The form is organised in eight tabs: Identity, Lifecycle, Assignment, Health, Training, Documents, Statistics and Status History.

![New K9 Profile form](../images/k9-profile-lifecycle-09-new-profile.png)

Required fields: **K9 Name** (`k9_name`, the official registered name), **Call Name**, **Breed** (link to K9 Breed), **Sex**, **Microchip ID**, **Date of Birth**, **Date Acquired**, **Department**. The naming series is `K9-.YYYY.-.#####` and the document title shown in lists is the call name.

![Identity tab of a saved profile](../images/k9-profile-lifecycle-02-tab-identity.png)

Checks performed on every save:

| Rule | Message |
|------|---------|
| Microchip must be exactly 15 digits | `Microchip ID must be exactly 15 digits (ISO 11784/11785 format)` |
| Microchip must be unique across profiles | `This Microchip ID is already registered to another K9` |
| Date Acquired not before Date of Birth | `Date Acquired cannot be before Date of Birth` |

Computed on save (`before_save`): **Current Age** (for example `4 years, 7 months`) from the date of birth, and **Total Service Days** (days since Date Acquired).

## 2. Lifecycle tab: status, retirement, adoption

![Lifecycle tab](../images/k9-profile-lifecycle-03-tab-lifecycle.png)

Changing **Status** to `Medical Leave`, `Light Duty`, `Retired`, `Deceased` or `Transferred` requires a reason. In the Desk, selecting one of those values opens a dialog titled `Status Change: <old> → <new>` with **Reason for Status Change** (mandatory) and **Additional Context**; the values go into `status_change_reason` and `status_change_context`. If the reason is missing the server stops the save:

`Reason is required when changing status to '<status>'. Please provide a reason in the Status History tab.`

When a save changes the status the app does the following, in this order:

1. Sets **Status Changed On** (today) and **Status Changed By** (the user).
2. Adds a Comment on the profile: `Status changed from '<old>' to '<new>'. Reason: ...`.
3. Writes an **Activity Log** entry (`K9 Status Changed: <name> (<call name>)`) and an **Error Log** entry titled `K9 Status Change Audit: <profile>` that records user, time, reason and context. The Error Log is used only as an audit trail here.
4. Appends a row to the **Status History** child table (From Status, To Status, Changed By, Changed On, Reason, Context, IP address, User Role) and then clears the reason and context fields.
5. Notifies the current handler, backup handler, the department manager, and every user holding K9 System Manager or K9 Unit Commander through a Notification Log. For `Deceased`, `Retired`, `Medical Leave` and `Transferred` it additionally sends an email to those recipients with an address.

The profile form shows an indicator `<status> (since <date>)` and a **Status History** > **Status Statistics** button once at least one history row exists.

Retirement fields on the Lifecycle tab: **Projected Retirement Date** (always shown), and, when the status is `Retired`, **Actual Retirement Date**, **Retirement Reason** (Age, Health, Performance, Handler Retirement, Other), **Adoption Status** (With Handler, With Family, With Organization, Deceased) and **Adopter Info**.

![A retired profile](../images/k9-profile-lifecycle-10-retired-profile.png)

Effects of status on other processes:

| Status | Effect |
|--------|--------|
| Medical Leave | A new Deployment is rejected: `K9 is on Medical Leave and cannot be deployed. Please create a new deployment after medical clearance.` |
| Retired, Deceased | A new Deployment is rejected (`K9 is Retired and cannot be deployed.` / `K9 is Deceased and cannot be deployed.`) and a new Handler Assignment is rejected |
| Transferred | A new Handler Assignment is rejected |
| Active | The only status the daily vaccination reminder job checks |

The profile status is also set by other documents: submitting a **K9 Medical Leave** sets it to `Medical Leave`, and submitting a **K9 Certification** copies the certification status into the profile's Certification Status.

## 3. Assignment tab

Holds **Current Handler**, **Backup Handler** (Employee links), **Home Kennel**, **Assigned Vehicle**, **Primary Specialization** and the **Specializations** table (Specialization, Proficiency Level, Certified, Certification Date, Expiry). The Current Handler is written by an approved Primary Handler Assignment, so do not edit it by hand (see [Handler assignment and kennels](handler-assignment-and-kennels.md)).

![Assignment tab](../images/k9-profile-lifecycle-04-tab-assignment.png)

## 4. Health, Training, Documents and Statistics tabs

These tabs are mostly read-only summaries fed by other documents.

| Tab | Content | Fed by |
|-----|---------|--------|
| Health | Current Weight, Ideal Weight, Weight Status, Height at Withers, Temperament Score and Notes, Health Status (Healthy, Monitoring, Treatment, Critical), Health Alert Level, Last Vet Visit, Next Vaccination Due, Dietary Restrictions, Medical Notes | [Weight Log](health-welfare-and-veterinary-records.md), [Medical Record](health-welfare-and-veterinary-records.md) |
| Training | Total Training Hours, Hours This Month, Current Training Program, program dates and progress, enrollments | [Training Log](training-programs-and-certification.md) |
| Documents | Pedigree papers, DNA profile, paw prints, additional photos, QR code, emergency card URL | Uploaded manually |
| Statistics | Total Service Days, Total Deployments, Total Positive Alerts, Total Apprehensions, Success Rate | [Deployments](deployments-and-readiness.md) |

![Health tab](../images/k9-profile-lifecycle-05-tab-health.png)

![Training tab](../images/k9-profile-lifecycle-06-tab-training.png)

![Documents tab](../images/k9-profile-lifecycle-07-tab-documents.png)

![Statistics tab](../images/k9-profile-lifecycle-08-tab-statistics.png)

## 5. Lists and filters

The list view is titled by call name and tracks changes (document versions). Use the status and breed filters in the standard sidebar, or the `K9 Unit Readiness` report for a readiness count ([Deployments and readiness](deployments-and-readiness.md)).

![K9 Profile list](../images/k9-profile-lifecycle-01-list.png)

## Troubleshooting

| Symptom | Cause |
|---------|-------|
| Cannot save: reason required | Status moved to one of the five reason statuses without `status_change_reason`. Use the dialog or fill the field on the Status History tab |
| `This Microchip ID is already registered to another K9` | Duplicate chip number, check the other profile |
| Age shows blank | Date of Birth missing; the age is computed only on save |
| Notification email not received | The email step runs only for four statuses and only for recipients with a user email; failures are written to the Error Log as `Failed to send K9 status change notification: <profile>` |
