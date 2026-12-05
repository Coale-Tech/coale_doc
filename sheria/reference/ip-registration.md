---
title: IP Registration
order: 140
---

An **IP Registration** tracks a trademark, patent, copyright or industrial design from filing to renewal. The workflow and the renewal reminder are in [Investigations and intellectual property](../workflows/investigations-and-ip.md).

![IP Registration form](../images/investigations-and-ip-02-ip-registration.png)

The daily job `send_renewal_reminders` emails the *Assigned Lawyer* and raises the realtime event `ip_renewal_reminder` for registrations with status **Registered** whose *Renewal Reminder Date* is today or earlier.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| IP Type | `ip_type` | Select | Yes | Options: `Trademark`, `Patent`, `Copyright`, `Industrial Design`. |
| Title | `title` | Data | Yes |  |
| Status | `status` | Select |  | Options: `Draft`, `Filed`, `Under Examination`, `Registered`, `Rejected`, `Renewed`, `Expired`. Default: `Draft`. |
| Applicant | `applicant` | Data |  | Rights holder name (free-text — applicants may be third parties) |
| Assigned Lawyer | `assigned_lawyer` | Link |  | Links to `User`. |
| Legal Case | `legal_case` | Link |  | Links to `Legal Case`. |
| Jurisdiction | `jurisdiction` | Data |  | Default: `Kenya`. |
| Application Number | `application_number` | Data |  |  |
| Filing Date | `filing_date` | Date |  |  |
| Registration Number | `registration_number` | Data |  |  |
| Registration Date | `registration_date` | Date |  |  |
| Nice Classes | `nice_classes_table` | Table |  | Links to `IP Registration Class`. |
| Expiry Date | `expiry_date` | Date |  |  |
| Renewal Reminder Date | `renewal_reminder_date` | Date |  |  |
| Notes | `notes` | Text Editor |  |  |

## Naming and type

- DocType: `IP Registration` (module Legal Practice), standard.
- Naming: `IPR-.YYYY.-.#####`.
- Linked DocTypes: `User`, `Legal Case`, `IP Registration Class`.
- Track changes: yes.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes | Yes |  |  |
| Legal Assistant | Yes | Yes | Yes |  |  |

## Child table: IP Registration Class

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Class Number | `class_number` | Int | Yes |  |
| Description | `description` | Data |  |  |
