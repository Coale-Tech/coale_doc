---
title: API reference
order: 30
---

All methods are `@frappe.whitelist()` and require a logged-in session unless noted. Call as `POST /api/method/<dotted path>` with form or JSON arguments; the result is under `message`. Methods in `k9_management/api.py` that take no arguments read `frappe.local.form_dict` or the JSON body. Rate limit types and security checks are described in [Frontend APIs](../administration/frontend-apis.md). Methods in the error table there are known to fail on the sample site.

## Secured endpoints (`k9sms.k9_management.api`)

| Method | HTTP | Limit | Arguments (body/form) | Returns |
|---|---|---|---|---|
| `get_k9_dashboard_data()` | any | default | - | Dashboard data. |
| `log_feeding()` | any | mobile_api | JSON: `k9_profile`, `feeding_date`, `food_item`, `actual_amount_grams` (0-50000), optional `notes` | `{success, name}` of the submitted Feeding Log. |
| `start_deployment()` | POST | mobile_api | JSON: `k9_profile`, `deployment_type`, `location`, optional `notes` | New deployment. |
| `end_deployment()` | POST | mobile_api | JSON: `deployment`, `outcome`, optional `incident_details`, `use_of_force`, `bite_incident` | Updated deployment. |
| `get_k9_emergency_card()` | any | emergency_card | `k9_id` (microchip id or call name) | Emergency card data. |
| `get_unit_readiness_dashboard()` | any | default | - | `k9_readiness`, `certifications`, `equipment`. |

## Management (`k9sms.k9_management.api`, no rate limit)

| Method | Arguments |
|---|---|
| `get_dashboard_stats()`, `get_status_distribution()`, `get_breed_distribution()`, `get_retirement_timeline()`, `get_new_k9s_this_month()`, `get_expiring_certifications()`, `get_upcoming_retirements()` | - |
| `create_k9_profile(data)`, `create_handler_assignment(data)`, `create_breed(data)`, `create_kennel_facility(data)`, `create_scent_type(data)` | `data`: JSON object of fields; the document is created with `doc.update(data); doc.save()` and returned as a dict. |
| `get_k9_handler_assignments(k9_profile)` | K9 Profile name. |
| `get_active_specializations(k9_profile=None)` | optional K9 Profile. |

## Health (`k9sms.k9_health.api`)

`get_dashboard_stats()`, `get_health_status_distribution()`, `get_visit_types_distribution()`, `get_weight_trend(k9_profile=None, months=6)`, `get_upcoming_vaccinations(limit=20)`, `get_k9_medical_history(k9_profile)`, `get_active_medical_leaves()`, `create_medical_record(data)`, `update_medical_record(name, data)`, `create_weight_log(data)`, `create_medical_leave(data)`, `get_emergency_providers()`, `get_k9_vaccination_summary(k9_profile)`. Throws `K9 Profile not found`, `Medical Record not found`.

`k9sms.k9_health.dashboard`: `get_upcoming_vaccinations_count()`, `get_weight_alerts_count()`, `get_weight_trend()` (number cards and charts).

## Logistics (`k9sms.k9_logistics.api`)

`get_dashboard_stats()`, `get_feeding_compliance()`, `get_vehicle_status()`, `get_diet_plan_distribution()`, `get_vehicles_needing_attention()`, `get_k9_feeding_schedule(k9_profile, date=None)`, `create_feeding_log(data)`, `create_diet_plan(data)`, `create_vehicle(data)`, `get_active_diet_plans()`, `get_feeding_summary(k9_profile, days=30)`, `get_vehicle_telematics(vehicle_id)` (throws `Vehicle not found`).

`k9sms.k9_logistics.dashboard`: `get_vehicle_utilization_count()`, `get_inventory_alerts_count()`, `get_feeding_compliance()`.

## Operations (`k9sms.k9_operations.api`)

`get_dashboard_stats()`, `get_deployment_trend()`, `get_deployment_type_distribution()`, `get_alert_rate_trend()`, `get_use_of_force_incidents()`, `get_deployment_by_k9(k9_profile, limit=20)`, `get_incidents_by_k9(k9_profile, limit=20)`, `get_deployment_stats_by_type(deployment_type)`.

`k9sms.k9_operations.dashboard`: `get_avg_deployment_duration()`, `get_positive_alert_rate()`.

## Training (`k9sms.k9_training.api`)

`get_dashboard_stats()`, `get_training_hours_trend()`, `get_training_type_distribution()`, `get_performance_trend()`, `get_expiring_certifications()`, `get_training_logs_by_k9(k9_profile, limit=20)`, `get_certifications_by_k9(k9_profile, limit=20)`, `get_training_stats_by_type(training_type)`, `get_monthly_training_summary(k9_profile, year=None)`.

`k9sms.k9_training.dashboard`: `get_training_compliance_rate()`, `get_certification_expiry_timeline()`. `k9sms.k9_management.dashboard`: `get_expiring_certifications_count()`, `get_upcoming_retirements_count()`, `get_retirement_timeline()`.

## Frontend aggregate APIs (`k9sms.api.*`)

| Method | Purpose |
|---|---|
| `k9sms.api.home.get_dashboard_stats()` | Home dashboard numbers. |
| `k9sms.api.health.get_health_stats()` / `management.get_management_stats()` / `operations.get_operations_stats()` / `training.get_training_stats()` / `logistics.get_logistics_stats()` | Hub statistics, returning `{success, stats}` or `{success: false, error}`. |
| `k9sms.api.k9_health.*`, `k9_management.*`, `k9_operations.*`, `k9_training.*` | Dashboard chart data: `get_dashboard_stats`, distributions and trends (names listed in the module). |
| `k9sms.api.workflow.get_workflow_actions(doctype, docname)` | `{success, actions: [...]}` for the document's active Workflow; the list is the transitions out of the current state. |
| `k9sms.api.workflow.apply_workflow_action(doctype, docname, action)` | Sets `doc.workflow_action` and saves; returns `{success, message, new_state, doc_name}`. |
| `k9sms.api.get_context_for_dev()` | Boot info for development (fails when `boot_info` is not set). |
| `k9sms.api.training.use_program_template` | Called by `ProgramTemplatesTab.vue` but **not defined** in `k9sms/api/training.py` (only `get_training_stats` is): the call fails with an `AttributeError`/not found. |

## Document-level methods

| Path | Signature |
|---|---|
| `k9sms.k9_management.doctype.k9_profile.k9_profile.get_k9_status_history` | `(k9_profile)` -> `{current_status, current_duration, history, statistics}`; throws `Not permitted` without read. |
| `k9sms.k9_management.doctype.k9_handler_assignment.k9_handler_assignment.get_active_handler` | `(k9_profile)` -> active Primary handler info or None. |
| `...k9_handler_assignment.get_handler_active_assignments` | `(handler)` |
| `...k9_handler_assignment.get_assignment_history` | `(k9_profile, limit=10)` |
| `...k9_handler_assignment.check_handler_capacity` | `(handler, exclude_assignment=None)` -> `{has_capacity, current_count, max_allowed, remaining_capacity}` |
| `...k9_logistics.doctype.k9_feeding_log.k9_feeding_log.K9FeedingLog.retry_stock_entry_creation` | doc method `()`; run via `run_doc_method`. Requires submitted log. |
| `...k9_diet_plan.K9DietPlan.check_and_create_all_items` | doc method `()`. |
| `...k9_vehicle.check_maintenance_due` | `()` |
| `k9sms.k9_logistics.item_creation_utils.check_and_create_item` | `(item_name, item_type='food', auto_create=True, valuation_rate=0, company=None)` |
| `...k9_training_program.enroll_k9s` | `(program_name, k9_list)`; needs write permission. |
| `...k9_training_program.get_program_schedule` | `(program_name)` |
| `...k9_training_program.update_program_status` | `(program_name, status)`; needs write permission. |
| `...k9_training_program_template.get_program_sessions` | `(template_name)` |
| `...k9_training_program_template.duplicate_template` | `(source_name, target_name)` |
| `...k9_monthly_training_record.get_monthly_summary` | `(k9_profile, year)` |
| `...k9_monthly_training_record.get_detection_statistics` | `(k9_profile, start_date=None, end_date=None)` |
| `k9sms.events.training_program.get_active_programs` | `(k9_profile=None)` |
| `k9sms.events.training_program.get_k9_program_summary` | `(k9_profile)` |
| `k9sms.events.training_program.check_program_completion` | `(program_name)` |
| `k9sms.events.training_program.send_program_notification` | `(program_name, notification_type, k9_list=None)` |

## Example

```
curl -b cookies.txt -H "Content-Type: application/json" \
  -X POST https://<site>/api/method/k9sms.k9_management.api.log_feeding \
  -d '{"k9_profile": "K9-2026-00001", "feeding_date": "2026-11-04", "food_item": "DOCS Joint Supplement", "actual_amount_grams": 400}'
```

> **Unverified:** the example request was not executed against the sandbox (it would create and submit a document).

## Related pages

- [Frontend APIs (operations)](../administration/frontend-apis.md)
- [Error messages](../administration/error-messages.md)
- [Developer index](./README.md)
