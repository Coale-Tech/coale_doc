---
title: Reference
order: 40
---

This section has one page for every DocType that Coale GuardaOps defines (24 in the `GuardForce Operations` module, including the child tables), plus a page for the fields and hooks the app adds to stock Frappe, ERPNext and HRMS DocTypes. Each page lists every field with its type, whether it is required, defaults and options, then the naming rule, linked DocTypes, the permission table taken from the DocType JSON, and the controller, form-script, API and scheduled-job behaviour read from the source.

Child tables have no list view and no permissions of their own; their rows are edited inside the parent form and follow the parent's permissions.

## Sites and posts

- [Client Site](client-site.md) - master record of a guarded location: customer, GPS point and geofence radius, contract, notification level, supervisor PIN.
- [Guard Post](guard-post.md) - child table of Client Site: the posts to fill, headcount and billing rate.
- [Site Contact](site-contact.md) - child table of Client Site: client contacts for incident e-mails and SOS.
- [Post Exclusion](post-exclusion.md) - child table defined in the source but not used by any DocType.

## Rostering and deployments

- [Roster Schedule](roster-schedule.md) - weekly plan of guards per post for a site.
- [Roster Line](roster-line.md) - child table of Roster Schedule: one guard, one post, weekday pattern.
- [Guard Deployment](guard-deployment.md) - one guard, one post, one shift, one day; check-in, check-out, hours, replacement tracking.
- [Guard Team](guard-team.md) - named group of guards for a site and shift.
- [Guard Team Member](guard-team-member.md) - child table of Guard Team.
- [Standby Pool](standby-pool.md) - on-call guards for a date, used to cover no-shows.
- [Standby Guard](standby-guard.md) - child table of Standby Pool.

## Incidents

- [Occurrence](occurrence.md) - incident report with assignment, escalation, resolution and client notification.
- [Occurrence Action Item](occurrence-action-item.md) - child table: follow-up tasks.
- [Occurrence Attachment](occurrence-attachment.md) - child table: evidence files.

## Uniform and equipment

- [Guard Kit](guard-kit.md) - template list of items issued to a new guard.
- [Kit Item](kit-item.md) - child table of Guard Kit.
- [Guard Asset Issue](guard-asset-issue.md) - equipment issued to one guard and its return status.
- [Issue Item](issue-item.md) - child table of Guard Asset Issue.

## Biometrics and mobile devices

- [Biometric Consent](biometric-consent.md) - a guard's consent to face recognition.
- [Guard Face Enrollment](guard-face-enrollment.md) - the encrypted face template, tied to a consent and a device.
- [Face Verification Log](face-verification-log.md) - audit record of each face-verification attempt.
- [Mobile Device](mobile-device.md) - registered Android phones.
- [Offline Sync Log](offline-sync-log.md) - actions queued offline and replayed to the server.

## System

- [Translation Failure Log](translation-failure-log.md) - machine-translation failures and retry count.
- [Custom fields on stock DocTypes](custom-fields-on-stock-doctypes.md) - GW Number, Guard Rank, Face Verified, roles, and the hooks on Employee and Attendance.

## Notes on this reference

- Field tables are generated from the DocType JSON of the installed source; behaviour text is from the controllers (`*.py`), form scripts (`*.js`), `hooks.py`, `tasks.py` and the `api/` modules.
- Where the sandbox database was behind the source (four fields of Face Verification Log, the Client Site translation fields, the Translation Failure Log and `GuardForce Settings` DocTypes), the page says so and is written from the source only.
- Known defects found while documenting are marked **Known issue** on the affected page and collected on [Troubleshooting](../administration/troubleshooting.md).
- Other sections: [Workflows](../workflows/README.md), [Reports](../reports/README.md), [Administration](../administration/README.md), [Developer](../developer/README.md).
