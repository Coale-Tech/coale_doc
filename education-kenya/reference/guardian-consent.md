---
title: Guardian Consent
order: 400
---

A **Guardian Consent** is one consent decision by a Guardian for one Student and one purpose (Messaging, Photo, Trip or Data Sharing). Records are append-only: a guardian changes their mind by recording a new decision, and the newest decision for a guardian, student and purpose is the one in force. Messaging consent gates every SMS sent by [Scheduled Messages](scheduled-message.md) and pledge reminders; Data Sharing consent is required before a [Student Pathway Choice](student-pathway-choice.md) can be submitted or placed. Consent is captured on the guardian portal or keyed in from paper by a System Manager; see [Parent portal and consent](../workflows/parent-portal-and-consent.md).

![Guardian Consent list with Granted (blue) and Revoked (red) decisions for several guardians and purposes](../images/guardian-consent-01-list.png)

![New Guardian Consent form with Guardian, Student, Purpose, Status and Captured Via](../images/parent-portal-and-consent-04-paper-consent-new.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Guardian | `guardian` | Link → Guardian | Yes | Must be in the Student's guardians table. List column. |
| Student | `student` | Link → Student | Yes | List column. |
| Purpose | `purpose` | Select | Yes | `Messaging`, `Photo`, `Trip`, `Data Sharing`. List column. |
| Status | `status` | Select | Yes | `Granted` or `Revoked`. List indicator: Granted blue, Revoked red. List column. |
| Captured On | `captured_on` | Datetime |  | Set by the server to the time of saving. Read-only. |
| Captured Via | `captured_via` | Select | Yes | `Portal`, `Paper` or `USSD`. A new form defaults to `Portal`. Guardians must use Portal; staff entering a signed form use Paper. USSD is rejected until an aggregator is configured. |
| Revoked On | `revoked_on` | Datetime |  | Set to **Captured On** when Status is Revoked, otherwise empty. Read-only. |

## Naming and type

- Named by random hash. Not submittable. Changes are tracked. Sorted by creation.
- Saved records open read-only (the form script disables the form for existing records).
- Links to Guardian and Student. Linked from [Student Pathway Choice](student-pathway-choice.md) (`guardian_consent_record`).

## Permissions

DocType permissions:

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Report, Export |
| Guardian | Yes | Yes | Yes |  | Report, Export |
| Bursar | Yes |  |  |  | Report, Export |
| Head Teacher | Yes |  |  |  | Report, Export |
| Academic Admin | Yes |  |  |  | Report, Export |

These are narrowed by `parent_ops.consent_permission` and the list filter `parent_ops.consent_query`:

- **System Manager** (and Administrator): full access to every record.
- **Bursar**, **Head Teacher**, **Academic Admin**: read, report, export, print only, for every record. They cannot record consent, even from paper.
- **Guardian** (any other user): only records where the guardian is one of their own Guardian records (the Guardian's **User** is them, or the Guardian has no user and its e-mail matches theirs) and that guardian is linked to the student. Other users see nothing.

Nobody can delete a consent record.

## Controller behaviour

`validate_consent` (`parent_ops.py`) on every save:

| Rule | Message |
|---|---|
| Saving an existing record | `Consent history cannot be edited. Create a new consent decision.` |
| Purpose or status outside the allowed values | `Invalid consent decision.` |
| Guardian not in the Student's guardians table | `Guardian is not linked to this student.` |
| A non-System-Manager recording consent for someone else's child | `You may only record consent for your linked children.` |
| A non-System-Manager using Paper or USSD | `Guardians must record consent through the portal.` |
| Captured Via is USSD | `USSD consent is unavailable until an aggregator is configured.` |

It then sets **Captured On** to now and **Revoked On** for revocations. `on_trash` always refuses: `Consent history cannot be deleted. Record a revoked decision instead.`

### How the latest decision is used

| Consumer | Rule |
|---|---|
| Scheduled messages and pledge reminders (`has_messaging_consent`) | The newest Messaging decision (by Captured On, then creation) for that guardian and student must be Granted. Checked again immediately before each SMS. |
| Pathway choice (`active_guardian_consent`) | For each guardian currently linked to the student, take their newest Data Sharing decision; consent is active if any of those is Granted. |
| Guardian portal **Consent** tab | Shows the newest decision per purpose, or `Not granted` when none exists. |
| [Guardian Consent Coverage report](../reports/guardian-consent-coverage.md) | Shows the newest decision per guardian, student and purpose, or `Missing`. |

Photo and Trip decisions are stored and reported, but no code in the app acts on them automatically.

## Related pages

- [Parent portal and consent](../workflows/parent-portal-and-consent.md)
- [Scheduled messages](../workflows/scheduled-messages.md)
- [Pathway choice and placement](../workflows/pathway-choice-and-placement.md)
- [Guardian Consent Coverage report](../reports/guardian-consent-coverage.md)
