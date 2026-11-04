---
title: Biometric Consent
order: 190
---

A **Biometric Consent** records that a guard agreed to face recognition for shift attendance (and, if they later change their mind, that they withdrew). A guard cannot be enrolled in [Guard Face Enrollment](guard-face-enrollment.md) without an active consent, which makes this DocType the legal basis for the biometric data the app stores.

![Biometric Consent form](../images/biometric-consent-01-form.png)

![Biometric Consent list view](../images/biometric-consent-02-list.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Series** | `naming_series` | Select |  | Options: `BC-.YYYY.-.#####`. |
| **Employee** | `employee` | Link | Yes | Guard giving consent. |
| **Employee Name** | `employee_name` | Data |  | Read-only. Fetched from `employee.employee_name`. |
| **Consent Type** | `consent_type` | Select | Yes | Only `Face Recognition` exists today. Default `Face Recognition`. Options: `Face Recognition`. Default `Face Recognition`. |
| **Purpose** | `purpose` | Data |  | Read-only text, default `Shift attendance verification`. Default `Shift attendance verification`. Read-only. |
| **Consented At** | `consented_at` | Datetime | Yes | When consent was given. |
| **Consented Via** | `consented_via` | Select | Yes | `In-App` (guard accepted in the mobile app) or `Paper` (signed form captured by an administrator). Required; the first option is not preselected by the JSON but Frappe preselects `In-App` on a new form. Options: `In-App`, `Paper`. |
| **Digital Signature** | `digital_signature` | Signature |  | Optional signature pad. No code reads it. |
| **Withdrawn** | `withdrawn` | Check |  | Tick when the guard withdraws consent. Withdrawal through the mobile app sets it for you. Default: unchecked. |
| **Withdrawn At** | `withdrawn_at` | Datetime |  | Shown only when **Withdrawn** is ticked. Filled with the current time on save if left empty. Shown only when `withdrawn`. |

Sections on the form, in order: **Withdrawal**.

## Naming, type and linked DocTypes

Naming series field `naming_series` with the single option `BC-.YYYY.-.#####` (for example `BC-2026-00001`). Submittable: no. Track changes: on. Title field: `employee_name`. Default sort: `consented_at` DESC.

Naming-series DocType. Referenced by [Guard Face Enrollment](guard-face-enrollment.md) (`consent_record`). Links to the stock **Employee**.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Site Supervisor | Yes | Yes | Yes |  |  |  |  |  |  |
| GuardForce Ops Manager | Yes | Yes | Yes | Yes |  |  |  |  |  |
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**Validations.** `validate` runs `validate_no_duplicate_active` for every record that is not withdrawn: if another consent of the same employee and consent type exists with `withdrawn = 0`, it throws `Active consent already exists for {0}: {1}` (employee, existing record). A withdrawn record is therefore always saved; the check does not stop a second withdrawn record. `before_save` sets **Withdrawn At** to now when **Withdrawn** is ticked and the time is empty.

**What withdrawal does.** Ticking **Withdrawn** in Desk only changes this record: it does **not** revoke the guard's enrollment. The enrollment is revoked by the mobile call `withdraw_biometric_consent` (marks the active consent withdrawn and sets the active enrollment to `Revoked`) and by `api.retention.handle_consent_withdrawal(employee)` (revokes all active enrollments and clears `face_template` and `template_hash`). `handle_consent_withdrawal` is whitelisted but nothing in the app calls it; after withdrawing a consent in Desk, revoke the enrollment by hand. See [Data retention](../administration/data-retention.md).

**Creating consent.** The mobile call `grant_biometric_consent` returns the existing consent (`already_existed: true`) or creates one with `consented_via = In-App` and the current time. `check_biometric_consent` returns whether an active consent exists.

**Retention.** Biometric Consent records are not purged by the retention job.

## Related pages

- [Guard Face Enrollment](guard-face-enrollment.md)
- [Face Verification Log](face-verification-log.md)
- [Biometric consent and face verification](../workflows/biometric-consent-and-face-verification.md)
- [Data retention](../administration/data-retention.md)
