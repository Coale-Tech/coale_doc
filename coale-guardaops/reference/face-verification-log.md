---
title: Face Verification Log
order: 210
---

A **Face Verification Log** is the audit record of one face-verification attempt at check-in: who, against which deployment, whether it matched, the confidence score, the device, and any override used. It is the evidence supervisors review in the Attendance Review screen of the web app.

![Face Verification Log form](../images/face-verification-log-01-form.png)

![Face Verification Log list view](../images/face-verification-log-02-list.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Series** | `naming_series` | Select |  | Options: `FVL-.YYYY.-.#####`. |
| **Employee** | `employee` | Link | Yes | Guard who was verified. |
| **Employee Name** | `employee_name` | Data |  | Read-only. Fetched from `employee.employee_name`. |
| **Deployment** | `deployment` | Link |  | [Guard Deployment](guard-deployment.md) the attempt belongs to. |
| **Verified** | `verified` | Check |  | 1 when the attempt matched. Default: unchecked. |
| **Confidence Score** | `confidence_score` | Float |  | Similarity score from the phone (0 to 1). Precision 4. |
| **Device** | `device` | Link |  | [Mobile Device](mobile-device.md) the attempt came from. |
| **Timestamp** | `timestamp` | Datetime | Yes | Time of the attempt. Required; set by the API when the record is created by the app. |
| **Attempt #** | `attempt_number` | Int |  | Which attempt this was (1, 2 or 3 in the app). Default 1. Default `1`. |
| **Failure Reason** | `failure_reason` | Select |  | Why it failed: `low_confidence`, `liveness_failed`, `no_face_detected`, `template_missing` or `pin_override`. Options: (blank), `low_confidence`, `liveness_failed`, `no_face_detected`, `template_missing`, `pin_override`. |
| **Override Method** | `override_method` | Select |  | How a failed check was overridden: `Supervisor PIN`, `Supervisor Override` or `Manual GPS`. Options: (blank), `Supervisor PIN`, `Supervisor Override`, `Manual GPS`. |
| **Device ID** | `device_id` | Data |  | Read-only Android device id for audit. Read-only. |
| **Failure Snapshot** | `failure_snapshot` | Attach Image |  | Photo of a failed attempt (Attach Image). For unverified logs, the daily job clears the field after 30 days. |

Sections on the form, in order: **Failure Details**.

## Naming, type and linked DocTypes

Naming series field `naming_series` with the single option `FVL-.YYYY.-.#####` (for example `FVL-2026-00001`). Submittable: no. Track changes: on. Default sort: `timestamp` DESC.

Naming-series DocType. Links to [Guard Deployment](guard-deployment.md) and [Mobile Device](mobile-device.md) and to the stock **Employee**. Shown on the **Reference** connections of Guard Deployment.

> **Not visible in the sandbox:** the source defines `attempt_number`, `failure_reason`, `override_method`, `device_id` and `failure_snapshot`; the sandbox database was behind the source and its form lacks four of them. The table above is taken from the source JSON.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes |  |  | Yes | Yes | Yes |  |  |
| GuardForce Ops Manager | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Site Supervisor | Yes |  |  |  |  |  |  |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**Created by:**
- `api.mobile.check_in`: after a successful check-in it inserts a log with `verified`, `confidence_score`, the time and the employee, whenever `face_verified` is not `None` (the default `False` also qualifies, so a check-in without face data still logs `verified = 0`). Errors while creating the log are written to the Error Log and do not stop the check-in. This log does not carry attempt number, failure reason or device id.
- `api.face.log_verification_attempt(employee, deployment, verified, confidence, attempt_number, device_id, override_method, failure_reason)` (whitelisted): one record per attempt, filling the optional fields only when they are provided and only if the field exists in the installed DocType.

There is no controller logic (`class FaceVerificationLog(Document): pass`).

**Retention** (`api.retention.run_data_retention`, daily): `purge_expired_verification_logs` deletes logs whose **Timestamp** is older than 12 months (`force=True`); `purge_expired_snapshots` clears **Failure Snapshot** on unverified logs older than 30 days. See [Data retention](../administration/data-retention.md).

**Supervisor PIN.** The PIN itself is never logged: `override_method = Supervisor PIN` marks the use. The PIN is checked by `api.face.verify_supervisor_pin(client_site, pin)`, which returns `{"valid": false, "error": "No supervisor PIN configured for this site"}` or `{"valid": false, "error": "Invalid PIN"}` on failure.

## Related pages

- [Guard Face Enrollment](guard-face-enrollment.md)
- [Biometric Consent](biometric-consent.md)
- [Guard Deployment](guard-deployment.md)
- [Check-in and check-out](../workflows/check-in-and-check-out.md)
- [Data retention](../administration/data-retention.md)
