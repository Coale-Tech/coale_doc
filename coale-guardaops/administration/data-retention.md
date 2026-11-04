---
title: Data retention
order: 50
---

Face recognition data is personal biometric data, and the app enforces retention rules for it in one daily job, `coale_guardaops.api.retention.run_data_retention`, plus two withdrawal paths. This page states exactly what the code deletes, what it only flags, and what remains.

## What the daily job does

The job runs three steps in order and commits after each.

| Step | Rule | Action |
|---|---|---|
| 1. Expired verification logs | [Face Verification Log](../reference/face-verification-log.md) rows with `timestamp` older than **12 months** (`add_months(today, -12)`) | Deleted with `frappe.delete_doc(..., force=True)`. The count is written to the server log as `Data retention: purged <n> verification logs older than <date>`. |
| 2. Failure snapshots | Face Verification Log rows with `verified = 0`, `timestamp` older than **30 days** and a **Failure Snapshot** attached | The `failure_snapshot` field is set to empty. The count is logged as `Data retention: purged <n> failure snapshots older than <date>`. |
| 3. Terminated employees | [Guard Face Enrollment](../reference/guard-face-enrollment.md) rows with status `Active` whose employee status is `Left`, `Inactive` or missing | Enrollment status set to `Revoked`; one info line per enrollment (`Data retention: revoked enrollment <name> for terminated employee <employee>`). |

Limits that follow from the code:

- Step 2 only clears the link in the log row. It does not delete the File record or the image on disk. [Unverified: whether the attached image remains in the File list was not tested; Frappe normally keeps a File row until it is deleted separately.] Use **File** list filtered by attached-to DocType `Face Verification Log` to remove leftovers.
- Step 3 changes only the status. The `face_template` and `template_hash` stay on the revoked enrollment record, even though the docstring says templates are deleted. To erase a template use `handle_consent_withdrawal` (below) or delete the enrollment record.
- Enrollment status `Expired` exists in the DocType but nothing in the app sets it.
- The job does not delete Guard Face Enrollments or Biometric Consents themselves.

## Consent withdrawal paths

| Path | Who calls it | Effect |
|---|---|---|
| `coale_guardaops.api.mobile.withdraw_biometric_consent` | The guard, from the app (Profile) | Marks the caller's consent withdrawn (with time) and sets the Active enrollment to `Revoked`. **The template data is kept** on the revoked record. |
| `coale_guardaops.api.retention.handle_consent_withdrawal(employee)` | An administrator or integration, by API (no Desk button) | For the employee: every Active enrollment becomes `Revoked` with **`face_template` and `template_hash` cleared**, and every non-withdrawn consent is marked withdrawn. Writes `Consent withdrawal processed for <employee>: <n> enrollments revoked` to the server log. |

Neither path removes the templates already copied to phones; the phone cache is purged by the template sync, which drops templates of guards who are no longer rostered (see [Mobile app administration](mobile-app-administration.md)).

A consent can also be ticked **Withdrawn** by hand on the [Biometric Consent](../reference/biometric-consent.md) form; that alone does not revoke the enrollment. Revoke the enrollment as well.

## Administrator checklist

- Confirm the scheduler runs (see [Scheduled jobs](scheduled-jobs.md)); retention runs only there.
- After a staff member leaves, set the Employee status to `Left`; the next daily run revokes the enrollment. To erase the template immediately call `handle_consent_withdrawal`.
- Periodically list Face Verification Logs older than 12 months to confirm they are gone.
- Keep paper consents (`Consented Via = Paper`) with the signed document attached to the consent record.

## Related

- [Biometric Consent](../reference/biometric-consent.md), [Guard Face Enrollment](../reference/guard-face-enrollment.md), [Face Verification Log](../reference/face-verification-log.md)
- [API reference](api-reference.md)
