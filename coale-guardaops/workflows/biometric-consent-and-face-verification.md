---
title: Biometric consent and face verification
order: 110
---

Face verification at check-in is optional and consent-based. A guard must have an active **Biometric Consent** before a face template can be enrolled; each verification attempt is logged; withdrawing consent revokes the enrollment and deletes the stored template.

## Goal

Capture consent, enroll a face on the phone, verify at check-in, and withdraw consent.

## Prerequisites

- The Android app (face capture is native; the web app has no camera flow) ([Web app and mobile app](../getting-started/web-app-and-mobile-app.md)).
- An Employee linked to the guard's user.
- Role: HR/Admin records consent in Desk; the guard can also consent in the app.

## Steps

1. **Consent.** Create a **Biometric Consent** in Desk (`/app/biometric-consent`): **Employee**, **Consent Type** (`Face Recognition`), **Purpose** (default `Shift attendance verification`), **Consented At**, **Consented Via** (`In-App` or `Paper`) and **Digital Signature**. In the app, Profile asks for consent (`grant_biometric_consent`) when none exists.
2. **Enroll.** In the app open **Profile > Enroll Face**. The phone checks consent (`check_biometric_consent`); if there is none it offers the consent dialog. The enrollment captures three angles (front, left, right) with liveness checks, encrypts the templates and returns them to the activity.
3. **Server record.** `enroll_face(employee, face_template, template_hash, device_id)` creates a **Guard Face Enrollment** (`GFE-YYYY-#####`) with status `Active`. It throws `No active biometric consent found for <employee>` without consent, and revokes any earlier active enrollment first.
4. **Verify at check-in.** The phone loads the day's templates (`get_face_templates`), runs liveness, compares the face (cosine threshold 0.75 on the phone), allows two retries, then offers **Supervisor PIN** or **Manual GPS** override. Each attempt is saved with `log_verification_attempt` as a **Face Verification Log**. The result goes to `check_in` as `face_verified`, `face_confidence` and `override_method`.
5. **Withdraw.** `withdraw_biometric_consent` ticks **Withdrawn** on the consent, revokes active enrollments (status `Revoked`, template erased) and returns the count.

![Biometric Consent form](../images/biometric-consent-01-form.png)

![Consent list](../images/biometric-consent-02-list.png)

![Guard Face Enrollment](../images/guard-face-enrollment-01-form.png)

![Face Verification Log](../images/face-verification-log-01-form.png)

![Verification logs](../images/face-verification-log-02-list.png)

Field details: [Biometric Consent](../reference/biometric-consent.md), [Guard Face Enrollment](../reference/guard-face-enrollment.md), [Face Verification Log](../reference/face-verification-log.md).

## What the system does

- Consent validation: one active (not withdrawn) consent per employee and type; **Withdrawn At** is stamped when withdrawn.
- Enrollment validation: consent must exist, belong to the employee and not be withdrawn, and only one active enrollment per employee is allowed (`Active enrollment already exists: <name>. Revoke it first.`).
- `verify_supervisor_pin(client_site, pin)` checks the site's **Supervisor PIN** for the override.
- `check_in` stores `face_verified`/confidence on the deployment and on the HRMS Attendance custom field **Face Verified**.
- The daily `run_data_retention` job enforces retention ([Data retention](../administration/data-retention.md)).

> **Unverified:** the Android activity returns the encrypted templates to its caller; the source shows no code that sends them to `enroll_face`, so enrollment completes on the server only through direct API calls or a path outside this repository ([Troubleshooting, known issue 11](../administration/troubleshooting.md#known-issues)). Some sandbox Face Verification Log fields (four) exist in the source but not in the sandbox database.

## Verify

1. Consent record present and not withdrawn.
2. **Guard Face Enrollment** list shows an `Active` row for the guard (sandbox examples GFE-2026-00002 and 00003).
3. After a check-in, a Face Verification Log shows the attempt, confidence and override method.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| `No active biometric consent found for <employee>` | Consent missing or withdrawn | Record consent |
| `Active enrollment already exists` | Duplicate enrollment | Revoke the old one |
| Check-in falls back to manual/PIN | No enrollment, templates not synced, or low confidence | Enroll again; check sync |
