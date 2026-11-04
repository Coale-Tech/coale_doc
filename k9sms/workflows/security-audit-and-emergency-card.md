---
title: Security, audit and emergency card
order: 80
---

The API layer of the app records security-relevant events in the **K9 Security Audit Log** and applies rate limits. The emergency card gives first responders a dog's identification and medical summary. References: [K9 Security Audit Log](../reference/k9-security-audit-log.md).

## Audit log

The K9 Security Audit Log (auto-increment name) has fields **Event Type**, **User**, **IP Address**, **Timestamp**, **Status** (Success, Failed, Warning) and **Details** (JSON). Event types: `rate_limit_exceeded`, `authentication_failed`, `guest_access_denied`, `mobile_auth_failed`, `validation_failed`, `emergency_card_access`, `permission_denied`, `suspicious_activity`, `dashboard_access`, `unit_readiness_access`, `feeding_log_created`, `deployment_started`, `deployment_ended`, `k9_access_denied`, `permission_check_error`, `emergency_card_medical_access`. Rows are written by the API functions through `log_security_event`; only K9 Auditor (read) and K9 System Manager (read, delete) besides System Manager can open the list.

![Audit log list](../images/security-audit-and-emergency-card-01-audit-log-list.png)

## Rate limits

Enforced in memory per user by the `rate_limit` decorator:

| Limit type | Requests per hour | Used by |
|------------|-------------------|---------|
| default | 100 | Dashboard data, unit readiness |
| emergency_card | 10 | `get_k9_emergency_card` |
| mobile_api | 200 | `log_feeding`, `start_deployment`, `end_deployment` |
| sensitive | 30 | Defined, available for sensitive endpoints |

The store is a process-local dictionary: limits reset when a worker restarts and are not shared between workers.

## Emergency card API

`GET /api/method/k9sms.k9_management.api.get_k9_emergency_card?k9_id=<microchip or call name>`

1. The caller must be authenticated.
2. The access attempt is audit-logged as `emergency_card_access` before any data is read.
3. The dog is looked up by Microchip ID, then by Call Name (`K9 not found` otherwise).
4. `validate_k9_access` requires the caller to be the dog's current handler or hold a K9 role ([Roles](../getting-started/roles-and-permissions.md)).
5. The handler's cell number is returned only when the caller can read Employee records. Diagnosis and medications from the most recent **submitted** Medical Record are returned only when the caller can read that record, and that access is logged as `emergency_card_medical_access`.

Response keys: `k9_name`, `registered_name`, `sex`, `color_markings`, `handler`, `emergency_contact`, `medical_conditions`, `current_medications`, `last_updated`. On the sandbox the call for a dog returned the first three plus an empty emergency contact (the handler Employee had no cell number) and the audit log gained one `emergency_card_access` row per request.

> The code reads the Medical Record fields `treatment` and `medications` although the DocType uses `treatment_notes` and a medications table; on the sandbox the medical sections of the response stayed empty.

## Emergency card page and print format

The page **K9 Emergency Medical Card** (K9 Management) and the print format **K9 Emergency Medical Card** on K9 Profile present the same information. On the sandbox the print format failed with `Unknown column 'medication' in 'SELECT'` and the page did not load data; use the API response or the profile's Health tab until fixed.

## Troubleshooting

| Symptom | Cause |
|---------|-------|
| `You do not have permission to access this K9 Profile` | The user is neither the dog's handler nor holds a listed K9 role; logged as `k9_access_denied` |
| Request refused after several calls | The emergency card limit of 10 per hour |
| Empty `emergency_contact` | The Employee has no cell number or the caller cannot read Employees |
