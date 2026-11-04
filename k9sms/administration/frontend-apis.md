---
title: Frontend APIs
order: 30
---

The Vue frontend (`/k9sms`) and mobile clients call these `@frappe.whitelist()` methods with a logged-in session (cookie or token). Responses are JSON under `message`. The full signature list for developers is in [API reference](../developer/api-reference.md); this page covers the operational behaviour: rate limits, auditing and known failures.

## Security wrapper (`k9sms/security.py`)

| Mechanism | Behaviour |
|---|---|
| `@rate_limit(type)` | In-memory sliding window per `user:ip:type` key: `default` 100/hour, `emergency_card` 10/hour, `mobile_api` 200/hour, `sensitive` 30/hour. Exceeding it throws `Rate limit exceeded. Please try again later.` (title `Rate Limit Exceeded`) and logs `rate_limit_exceeded`. |
| `validate_authenticated()` | Rejects missing user (`Authentication required. Please log in.`) and Guest (`Guest access is not permitted for this endpoint.`). |
| `validate_mobile_auth()` | Requires one of K9 Handler, K9 Unit Commander, K9 Training Supervisor, K9 System Manager, Administrator, System Manager; else `You do not have permission to access mobile endpoints.`. |
| `sanitize_input(data, schema)` | Validates required, type, length, range, allowed values, e-mail and date format per field. |
| `validate_k9_access(profile, access_type)` | Allowed when the user's id equals the K9's `current_handler`, or the user has one of K9 System Manager, K9 Unit Commander, K9 Training Supervisor, K9 Veterinarian, K9 Quartermaster, K9 Handler; denial is logged as `k9_access_denied`. `current_handler` stores an Employee id, so the first test rarely matches; in practice the role list decides. K9 Kennel Technician, K9 Legal and K9 Auditor are not in the list. |
| `log_security_event` | Writes an Error Log (title `K9SMS Security Audit`) and a [K9 Security Audit Log](../reference/k9-security-audit-log.md) row. |

The rate-limit store is a process-local dict (`_rate_limit_store`): each worker keeps its own counters and a restart clears them. The source comment suggests Redis for production.

## Endpoints with security wrapper (`k9sms.k9_management.api`)

| Method | HTTP | Limit | Purpose |
|---|---|---|---|
| `get_k9_dashboard_data` | any | default | Dashboard data for K9 management. |
| `log_feeding` | any | mobile_api | Creates **and submits** a K9 Feeding Log (`k9_profile`, `feeding_date`, `food_item`, `actual_amount_grams`, optional `notes`). |
| `start_deployment` | POST | mobile_api | Creates a K9 Deployment; requires K9 status Active or Light Duty, else `K9 is not available for deployment`. |
| `end_deployment` | POST | mobile_api | Closes a deployment (`deployment`, `outcome`, `incident_details`, `use_of_force`, `bite_incident`). |
| `get_k9_emergency_card` | any | emergency_card | Emergency medical card by microchip id or call name (`k9_id`). Every access is audit-logged before data is read. |
| `get_unit_readiness_dashboard` | any | default | Counts: total / active / ready K9s, certifications valid / expiring / expired, active vehicles and maintenance due within 30 days. |

`log_feeding`, `start_deployment` and `end_deployment` read the JSON body (`validate_json_input`), so send `Content-Type: application/json`.

## Dashboard endpoints used by the Vue pages

These carry no rate limit. Observed by calling them on the sample site:

| Method | Result |
|---|---|
| `k9sms.api.home.get_dashboard_stats` | Works: `total_k9s`, `active_k9s`, `active_handlers`, `medical_records_this_month`, `feedings_today`, `active_vehicles`, `deployments_this_month`, `incidents_this_month`, `training_hours_this_month`, ... |
| `k9sms.api.logistics.get_logistics_stats` | Works (`success: true`, `stats`). |
| `k9sms.api.health.get_health_stats` | Returns `{success: false, error: "(1054, \"Unknown column 'status' in 'WHERE'\")"}` |
| `k9sms.api.operations.get_operations_stats` | Same error (unknown column `status`). |
| `k9sms.api.management.get_management_stats` | Returns `success: false`, error 1146, a table that does not exist (`tabK9 handler`). |
| `k9sms.api.training.get_training_stats` | Returns `success: false`, error 1146 (`tabK9 monthly record` does not exist). |
| `k9sms.api.k9_health.get_dashboard_stats` | HTTP 500, `OperationalError` unknown column `status`. |
| `k9sms.k9_training.dashboard.get_training_compliance_rate` | HTTP 500, `ProgrammingError` 1146 (`tabK9 training schedule`). |
| `k9sms.api.get_context_for_dev` | HTTP 500, `AttributeError: boot_info` (development helper only; do not call in production). |

The `success: false` responses are returned with HTTP 200, so the dashboard shows empty tiles rather than an error. These are code defects in the queries (wrong DocType/field names), not configuration problems.

The frontend also uses the generic `frappe.client.get_list`, `insert`, `delete`, `set_value` and `call` methods, `k9sms.api.workflow.get_workflow_actions` / `apply_workflow_action` and `k9sms.api.training.use_program_template`.

## Related pages

- [API reference](../developer/api-reference.md)
- [Error messages](./error-messages.md)
- [Administration index](./README.md)
