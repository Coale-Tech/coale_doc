---
title: Investigations and intellectual property
order: 70
---

Two specialist registers sit beside the case file: **Investigation** (criminal and fact-finding matters, with suspects and an evidence log) and **IP Registration** (trademarks, patents, copyright and industrial designs with renewal reminders).

## 1. Investigations

An [Investigation](../reference/investigation.md) is always tied to a Legal Case (**Legal Case** is required). Open **Legal Practice > Investigation > New**.

![Investigation](../images/investigations-and-ip-01-investigation.png)

| Part | What you record |
|---|---|
| Header | *Legal Case*, *Lead Investigator* (a user), *Status* (Open, Active, Closed), *Opened On*, *Closed On*. |
| Findings | A rich-text summary of what the investigation established. |
| Suspects | One row per person: *Full Name*, *ID Number*, *Status* (Suspect, Accused, Charged, Acquitted, Convicted), *Arrest Date*, *Arrest Location* and *Notes*. |
| Evidence | One row per item: *Item Description*, *Evidence Type* (Physical, Digital, Document, Testimony), *Collected Date*, *Collected By*, *Storage Location*, *Status* (Collected, In Custody, Released, Destroyed) and a *Custody Log*. |

Saving an investigation whose *Closed On* is earlier than *Opened On* stops with `Closed On cannot be before Opened On`.

**Who can see it.** Legal Admin and System Manager see every investigation. Other roles (Lawyer) see only investigations of cases they are scoped to, as for hearings and fees. An investigation with no case is hidden from them.

**Good practice.** Keep the custody log of each evidence row up to date as items change hands, and change *Status* rather than deleting rows, so the chain of custody stays readable.

## 2. IP registrations

An [IP Registration](../reference/ip-registration.md) tracks one application or grant. Names follow `IPR-.YYYY.-.#####`.

![IP Registration](../images/investigations-and-ip-02-ip-registration.png)

| Field | Notes |
|---|---|
| IP Type | Trademark, Patent, Copyright, Industrial Design. |
| Title | The mark, invention or work. |
| Status | Draft, Filed, Under Examination, Registered, Rejected, Renewed, Expired. |
| Applicant | The owner of the right. |
| Assigned Lawyer | A user; receives renewal reminders. |
| Legal Case | Optional link to a case. |
| Jurisdiction | Defaults to Kenya. |
| Application / Registration details | Application number and filing date; registration number and date. |
| Classes | The Nice classes table (*Class Number*, *Description*), for trademarks. |
| Expiry Date, Renewal Reminder Date | When protection ends and when to start renewing. |

### Renewal reminders

A daily job, `send_renewal_reminders`, looks for registrations with status **Registered** whose *Renewal Reminder Date* is today or earlier. For each it emails the Assigned Lawyer and raises the realtime event `ip_renewal_reminder` for open Desk sessions. Set the reminder date comfortably before the expiry date, and change the status to **Renewed** after renewing so the reminder stops. See [Scheduled jobs](../administration/scheduled-jobs.md).

**Who can see it.** Legal Admin and System Manager see all. Others see registrations with no case (firm-wide) and registrations whose case they are scoped to. Legal Assistants can also create and edit them.

## Related pages

- [Matter lifecycle](matter-lifecycle.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
