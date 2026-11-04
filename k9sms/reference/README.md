---
title: Reference
order: 40
---

One page per DocType of the K9 Management System app (`k9sms`), 44 in total, followed by the custom fields the app adds to stock DocTypes. Each page gives the purpose, form screenshots, every non-layout field (type, required, default, options, notes), naming, permissions from the DocType JSON, linked DocTypes, controller behaviour and the exact validation messages.

The app is organised in five modules: **K9 Management** (core records), **K9 Health**, **K9 Logistics**, **K9 Operations** and **K9 Training**. Child tables are listed with their parent in the page text; they have no list view of their own.

## Core

- [K9 Profile](./k9-profile.md) - The master record for one working dog: identity, lifecycle, current status and handler, specializations, health summary, training totals and documents
- [K9 Profile Specialization](./k9-profile-specialization.md) (child table) - Child table of K9 Profile: the specializations a K9 is trained in with proficiency level and certification flag
- [K9 Status History](./k9-status-history.md) (child table) - Child table of K9 Profile: one row per status change (from, to, date, user, reason, context)
- [K9 System Settings](./k9-system-settings.md) (single) - Single DocType with site-wide thresholds: certification warning windows, weight monitoring, vaccination reminders, training compliance and report delivery

## Handler and kennel

- [K9 Handler Assignment](./k9-handler-assignment.md) - A submittable assignment of an Employee (handler) to a K9 for a period, as Primary, Backup, Temporary or Training
- [K9 Kennel Facility](./k9-kennel-facility.md) - A kennel, training ground, medical bay, quarantine or storage facility with capacity and status

## Master data

- [K9 Breed](./k9-breed.md) - Breed master: group, typical service years, physical averages and health notes
- [K9 Scent Type](./k9-scent-type.md) - Catalogue of detection scents (narcotics, explosives and so on) with category and hazard flag
- [K9 Specialization Item](./k9-specialization-item.md) (child table) - Child table row on K9 Specialization listing a standard training aid for that specialization

## Health and veterinary

- [K9 Medical Cost Item](./k9-medical-cost-item.md) (child table) - Child table row on K9 Medical Record that lists one billable item of a veterinary visit (an Item, quantity, rate and amount)
- [K9 Medical Leave](./k9-medical-leave.md) - A submittable record that puts a K9 on medical leave
- [K9 Medical Record](./k9-medical-record.md) - A submittable veterinary visit record: reason, vitals, diagnosis, treatment, medications and costs for one K9 on one date
- [K9 Medication Item](./k9-medication-item.md) (child table) - Child table row on K9 Medical Record describing one medication prescribed during the visit
- [K9 Vaccine Type](./k9-vaccine-type.md) - Master list of vaccines (code, category, validity in months, reminder lead time)
- [K9 Weight Log](./k9-weight-log.md) - A submittable weigh-in for a K9
- [Veterinary Provider](./veterinary-provider.md) - Directory of veterinary clinics, hospitals, mobile vets and specialists used in medical records and medical leave

## Logistics and feeding

- [K9 Diet Plan](./k9-diet-plan.md) - A submittable feeding plan for one K9: main food item, daily grams or calories, meals per day, date range and a supplements table
- [K9 Diet Supplement Item](./k9-diet-supplement-item.md) (child table) - Child table row on K9 Diet Plan: a supplement Item, daily amount, frequency and notes
- [K9 Feeding Log](./k9-feeding-log.md) - A submittable record of one meal
- [K9 Vehicle](./k9-vehicle.md) - A K9 transport vehicle: identity, assigned handler, K9 compartment safety features and optional telematics

## Operations

- [K9 Deployment](./k9-deployment.md) - A submittable record of a K9 deployment (type, location, start and end time, detections, outcome, use of force and bite flags)
- [K9 Detection Item](./k9-detection-item.md) (child table) - Child table of K9 Deployment: one row per scent detection (type, time, result)
- [K9 Incident Action](./k9-incident-action.md) (child table) - Child table of K9 Incident Report: follow-up actions with owner, due date and status
- [K9 Incident Injury](./k9-incident-injury.md) (child table) - Child table of K9 Incident Report: injuries to people or K9s
- [K9 Incident Party](./k9-incident-party.md) (child table) - Child table of K9 Incident Report: people and organisations involved
- [K9 Incident Report](./k9-incident-report.md) - A submittable incident record (use of force, bite incident, K9 injury, K9 death and so on) with parties, injuries, witnesses and actions, driven by the K9 Incident Report Workflow
- [K9 Incident Witness](./k9-incident-witness.md) (child table) - Child table of K9 Incident Report: witnesses and their statements

## Training and certification

- [K9 Certification](./k9-certification.md) - A submittable certification of a K9 for a specialization (certificate number, dates, certifying body, hours, proficiency)
- [K9 Equipment Item](./k9-equipment-item.md) (child table) - Child table on K9 Training Program Session: equipment needed for the session
- [K9 Monthly Training Day](./k9-monthly-training-day.md) (child table) - Child table of K9 Monthly Training Record: one row per calendar day with trained flag and minutes
- [K9 Monthly Training Record](./k9-monthly-training-record.md) - A monthly roll-up for one K9 and handler: a day grid (1 to 31), scent detection summary and an assessment
- [K9 Response Time Item](./k9-response-time-item.md) (child table) - Child table of K9 Training Log: one row per trial with response time in seconds and result
- [K9 Scent Detection Item](./k9-scent-detection-item.md) (child table) - Child table used by K9 Training Program Session and K9 Monthly Training Record: scent type with detection and false alert counts
- [K9 Specialization](./k9-specialization.md) - Specialization master (code, category, certifying body, validity, minimum proficiency, training hours and standard training aids)
- [K9 Training Aid Item](./k9-training-aid-item.md) (child table) - Child table: a training aid (name, type) attached to a K9 Specialization
- [K9 Training Aid Log Item](./k9-training-aid-log-item.md) (child table) - Child table of K9 Training Log: training aid used in the session (type, description, quantity or weight)
- [K9 Training Compliance Item](./k9-training-compliance-item.md) (child table) - Child table of K9 Training Compliance Report: per-K9 sessions, hours and compliance flag
- [K9 Training Compliance Report](./k9-training-compliance-report.md) - A report document generated by the monthly job generate_training_compliance_report (or created by hand): unit-wide totals, compliance rate, trend against the previous period and a per-K9 breakdown
- [K9 Training Log](./k9-training-log.md) - A submittable record of one training session: times, location, trainer, trial results and aids used
- [K9 Training Program](./k9-training-program.md) - A training program run from a template: enrolls K9s, tracks progress per enrolled K9 and has a status (Scheduled, In Progress, Completed and so on)
- [K9 Training Program Enrollment](./k9-training-program-enrollment.md) (child table) - Child table of K9 Training Program: one row per enrolled K9 with handler, status, current week, sessions and progress percentage
- [K9 Training Program Session](./k9-training-program-session.md) (child table) - Child table of K9 Training Program Template: one planned session (week, day, subject, methodology, minutes, equipment, scents)
- [K9 Training Program Template](./k9-training-program-template.md) - A reusable training curriculum (duration in weeks, sessions per week, specialization) with a table of planned sessions

## Security

- [K9 Security Audit Log](./k9-security-audit-log.md) - Read-only log of security-relevant events written by the API security layer (security.py::log_security_event): dashboard access, permission denials and similar

## Customisations of stock DocTypes

- [Custom fields](./custom-fields.md) - fields the app adds to stock Frappe DocTypes
