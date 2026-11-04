---
title: Training programs and certification
order: 70
---

The K9 Training module defines what a dog can be certified for, plans multi-week programs from templates, logs each session, records certifications with expiry, and reports compliance against the hours required by [K9 System Settings](../getting-started/system-settings.md). References: [K9 Specialization](../reference/k9-specialization.md), [K9 Training Program Template](../reference/k9-training-program-template.md), [K9 Training Program](../reference/k9-training-program.md), [K9 Training Log](../reference/k9-training-log.md), [K9 Certification](../reference/k9-certification.md), [K9 Monthly Training Record](../reference/k9-monthly-training-record.md), [K9 Training Compliance Report](../reference/k9-training-compliance-report.md).

## 1. Specializations and templates

A **K9 Specialization** (Specialization Name as document name, Code, Category: Detection, Patrol, Tracking, Search & Rescue, Protection, Other; Certifying Body, Certification Validity in months default 12, initial and monthly maintenance hours, Minimum Proficiency Score default 80 percent, recertification requirements, a training aids table). Five are shipped.

A **K9 Training Program Template** defines the syllabus: Program Name, Program Category, optional Specialization, **Duration (weeks)** (default 5), **Sessions Per Week** (default 6) and a **Program Sessions** table (Week Number, Day Number Day 1 to Day 6 or REST, Session Subject, Methodology, Duration minutes default 60, equipment and scent types). Total Sessions is calculated as weeks times sessions per week; more session rows than that produce a warning, and session week numbers are renumbered on update from the row position. The form has **Generate Sessions**, **Duplicate Template** and **View Schedule** buttons. Three templates are shipped.

![Template list](../images/training-programs-and-certification-01-template-list.png)

![Template form](../images/training-programs-and-certification-02-template-form.png)

## 2. Enrol dogs in a program

Create a **K9 Training Program** (`program_name` is the document name): choose the **Program Template**, **Start Date** and add the dogs to **Enrolled K9s** (K9 Profile, Handler, Enrollment Status Active, On Hold, Completed, Withdrawn; Current Week, sessions completed and attended, Progress, dates, Withdrawal Reason shown when Withdrawn). On save the End Date is Start Date plus weeks times 7 minus 1 day; the program rejects the same dog twice (`K9 <name> is enrolled more than once in this program.`) and active enrolments of Deceased, Retired or Lost dogs. Status: Scheduled, In Progress, Completed, Cancelled.

![Program form](../images/training-programs-and-certification-03-program-form.png)

> The K9 Training Program DocType is not submittable, so the code that would copy the current program onto the dogs' profiles on submit never runs; the profile's Current Training Program stays empty (observed on the sandbox).

## 3. Log a training session

Open **K9 Training Log** > **New** (`TRN-.YYYY.-.#####`, submittable). Required: **K9 Profile**, **Training Date**, **Training Type** (Obedience, Agility, Detection, Tracking, Patrol, Search & Rescue, Protection, Physical Conditioning, Other), **Start Time**, **End Time**. Optional: Specialization, Training Program, Program Session, Enrollment, Location, Weather, **Trainer** (Employee), Assistant Trainers, Notes, and tables **Response Times** (Trial Number, Response Time seconds, Result Success, Fail, False Alert) and **Training Aids** used.

On save: **Duration** = end minus start in minutes; trials conducted, trials successful, **Performance Score** (successes / trials, percent) and **Average Response Time** are computed from the Response Times rows. On submit the profile's **Total Training Hours** and **Training Hours This Month** are recomputed from all submitted logs; cancelling recomputes them. Before submit, a dog whose status is Deceased, Retired or Lost is rejected (`Cannot submit training log for K9 with status <status>`), and Medical Leave produces a yellow warning. After submit, if a Training Program is chosen, the enrolment's sessions completed, progress percent and current week are advanced and the enrolment becomes Completed when all template sessions are done.

![Training log form](../images/training-programs-and-certification-05-training-log-form.png)

![Training log list](../images/training-programs-and-certification-04-training-log-list.png)

## 4. Certify

Open **K9 Certification** > **New** (`CERT-.YYYY.-.#####`, submittable). Required: K9 Profile, Specialization, Certification Date (default today), **Expiry Date**, Certifying Body. Optional: Certificate Number, Instructor Name, Training Hours Completed, Proficiency Score, Notes. On validate, an expiry before the certification date is rejected (`Expiry date cannot be before certification date`). On save, **Days Until Expiry** and **Status** are set: expired before today is **Expired**, 30 days or fewer **Expiring Soon**, otherwise **Valid**. Submitting copies the status to the profile's Certification Status. The daily job `check_certification_expiry` (06:00) refreshes the status of submitted certifications; the fixture notification **K9 Certification Expiring** fires 30 days before expiry.

![Certification form](../images/training-programs-and-certification-07-certification-form.png)

![Certification list](../images/training-programs-and-certification-06-certification-list.png)

The print format **K9 Training Certificate** produces a certificate of training for a certification.

![Training certificate](../images/training-programs-and-certification-08-training-certificate-print.png)

## 5. Monthly record and compliance

A **K9 Monthly Training Record** (K9 Profile, Handler, Training Month and Year, a **Daily Records** table with Day Number, Trained, Duration minutes and activities, a scent detection summary, assessments and an Overall Assessment: Excellent, Good, Satisfactory, Needs Improvement) summarises the month.

![Monthly record](../images/training-programs-and-certification-09-monthly-record-form.png)

The **K9 Training Compliance Report** lists every dog's sessions, hours and compliance percentage against `Required Training Hours Per Period`, with previous-period comparison and a delivery status. It is generated monthly (06:00 on the 1st) by `generate_training_compliance_report`, which delivers it according to the Report Delivery Method setting. On the sandbox that job failed with `unsupported operand type(s) for -: 'str' and 'str'` while creating the report document (recorded in the Error Log); the report shown below was created by hand.

![Compliance report](../images/training-programs-and-certification-10-compliance-report-form.png)

## Troubleshooting

| Symptom | Cause |
|---------|-------|
| Program progress does not move | The Training Log has no Training Program, or is a draft |
| Certification still Valid after expiry | Status is recalculated only when saved or by the daily job |
| Program and template editable only by System Manager | The roles `K9 Manager` and `K9 Trainer` named in their permissions do not exist unless created ([Roles](../getting-started/roles-and-permissions.md)) |
