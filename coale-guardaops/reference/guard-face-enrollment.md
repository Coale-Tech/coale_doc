---
title: Guard Face Enrollment
order: 200
---

A **Guard Face Enrollment** stores the encrypted face template of one guard, bound to the Android device where it was captured, and points at the [Biometric Consent](biometric-consent.md) that allows it. Phones download the templates of guards rostered at their site and compare a live face against them offline.

![Guard Face Enrollment form](../images/guard-face-enrollment-01-form.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Series** | `naming_series` | Select |  | Options: `GFE-.YYYY.-.#####`. |
| **Employee** | `employee` | Link | Yes | Enrolled guard. |
| **Employee Name** | `employee_name` | Data |  | Read-only. Fetched from `employee.employee_name`. |
| **Status** | `status` | Select |  | `Active`, `Revoked` or `Expired`. Default `Active`. Only one `Active` enrollment per employee is allowed. Options: `Active`, `Revoked`, `Expired`. Default `Active`. |
| **Consent Record** | `consent_record` | Link | Yes | Required. The consent that authorises the enrollment; it must be the employee's own and not withdrawn. |
| **Enrolled By** | `enrolled_by` | Link | Yes | Employee who performed the enrollment (the guard or a supervisor). |
| **Enrolled At** | `enrolled_at` | Datetime | Yes | When the template was captured. |
| **Template Hash** | `template_hash` | Data |  | SHA-256 hash of the template. Phones compare it to decide whether to download the template again (delta sync). Read-only. |
| **Face Template (Encrypted)** | `face_template` | Long Text |  | The encrypted template. Hidden on the form and never shown in lists; `Long Text`. Do not copy or export it. Hidden on the form. |
| **Enrolled Device ID** | `enrolled_device_id` | Data |  | Android device id where the face was enrolled (device binding). Read-only. Field help text: “Android device ID where face was enrolled (device binding)”. |

Sections on the form, in order: **Face Template**.

## Naming, type and linked DocTypes

Naming series field `naming_series` with the single option `GFE-.YYYY.-.#####` (for example `GFE-2026-00001`). Submittable: no. Track changes: on. Title field: `employee_name`. Default sort: `enrolled_at` DESC.

Naming-series DocType. Links to [Biometric Consent](biometric-consent.md) and the stock **Employee**. Referenced from the mobile API `get_face_templates`. The section **Face Template** is collapsed on the form.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Site Supervisor | Yes | Yes | Yes |  |  |  |  |  |  |
| GuardForce Ops Manager | Yes | Yes | Yes | Yes |  |  |  |  |  |
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**Validations** (`validate`): `Biometric consent is required before face enrollment` when **Consent Record** is empty; `Consent has been withdrawn. Cannot enroll.` when the consent is withdrawn; `Consent does not belong to this employee`; `Active enrollment already exists: {0}. Revoke it first.` when another `Active` enrollment of the same employee exists (checked on every save, including saves of `Revoked` or `Expired` records).

**`revoke()`** sets the status to `Revoked`; not called by any other code of the app.

**Enrollment API** (`api.face.enroll_face(employee, face_template, template_hash, device_id)`, whitelisted). Requires an active, non-withdrawn consent of type `Face Recognition` (`No active biometric consent found for {0}`), sets any existing `Active` enrollment of the employee to `Revoked` with `frappe.db.set_value`, then inserts the new enrollment with `enrolled_by` taken from the caller's Employee (`No Employee record linked to your user account` otherwise).

**Template download** (`get_face_templates(site, from_date, to_date)`): returns `employee`, `template_hash` and `face_template` for every active enrollment of employees with a deployment at the site in the date range (default today to today + 2 days, excluding `No-Show` deployments).

**Retention.** The daily job `run_data_retention` sets `Active` enrollments of employees whose status is `Left`, `Inactive` or empty to `Revoked`; it does not clear the template data. See [Data retention](../administration/data-retention.md).

> **Security note:** the hidden template is stored in the database; it is not marked as a `Password` field. Restrict who can read this DocType (see Permissions) and do not give it to reporting roles.

## Related pages

- [Biometric Consent](biometric-consent.md)
- [Face Verification Log](face-verification-log.md)
- [Mobile Device](mobile-device.md)
- [Biometric consent and face verification](../workflows/biometric-consent-and-face-verification.md)
- [Data retention](../administration/data-retention.md)
