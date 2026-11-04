---
title: Hooks and configuration
order: 20
---

## hooks.py

| Hook | Value |
|---|---|
| `app_name` / `app_title` | `k9sms` / `K9 Management System` |
| `app_publisher`, `app_license` | CoaleTech, MIT |
| `required_apps` | `frappe`, `erpnext`, `hrms` |
| `app_home` | `/desk/k9-management` |
| `add_to_apps_screen` | route `/desk/k9-management`, permission `k9sms.utils.check_app_permission` |
| `website_route_rules` | `/k9sms/<path:app_path>` -> `k9sms` (the SPA) |
| `before_install` / `after_install` | `k9sms.install.before_install` / `after_install` |
| `setup_wizard_complete` | `k9sms.setup.setup_wizard_complete` (no-op) |

## doc_events

| DocType | Event | Function | Behaviour |
|---|---|---|---|
| K9 Training Log | validate | `events.training_log.validate_k9_availability` | Stub (`pass`). |
| K9 Training Log | before_submit | `events.training_program.validate_k9_status_for_training` | Throws `Cannot submit training log for K9 with status {status}. ...` for unavailable statuses. |
| K9 Training Log | after_submit | `events.training_program.update_program_progress` | Recalculates the enrolment progress. |
| K9 Certification | before_save, on_submit | `events.certification.update_status`, `update_profile_status` | Stubs; the controller computes status and updates the profile. |
| K9 Feeding Log | before_insert, before_save, on_submit | `events.feeding_log.*` | Stubs; the controller does the work. |
| K9 Medical Record | before_save | `events.medical_record.calculate_costs` | Sums `cost_items.amount` into `total_cost`. |
| K9 Medical Record | on_submit | `events.medical_record.update_profile` | Sets `K9 Profile.last_vet_visit` from `visit_date`. |
| K9 Medical Leave | on_submit | `events.medical_leave.update_k9_status` | Sets K9 Profile status to Medical Leave. |
| K9 Profile | before_save | `events.k9_profile.calculate_age` | Fills `current_age` as `<n> years, <m> months`. |
| K9 Training Program | on_submit | `events.training_program.initialize_program` | Sets `current_training_program`, dates and progress on enrolled K9s of status Active. |
| K9 Training Program | on_cancel | `events.training_program.cancel_program` | Clears the current program on enrolled K9s. |

Doc event functions run **in addition** to the controller methods of the same name; both fire for a given event.

## scheduler_events

See [Scheduled jobs](../administration/scheduled-jobs.md): daily (`check_certification_expiry`, `send_vaccination_reminders`, `check_stock_levels`, `update_medical_leave_status`), weekly (`analyze_weight_trends`), monthly (`generate_training_compliance_report`).

## fixtures

Role (`K9%`), Workflow, K9 Scent Type, K9 System Settings, K9 Training Program Template (three categories). See [Workflows, notifications and fixtures](../administration/workflows-and-fixtures.md).

## Patches

`patches.txt`, `[pre_model_sync]`: `k9sms.patches.create_k9_roles`. `[post_model_sync]` is empty. The feeding log folder also contains `migrate_stock_entry_improvements.py` (`execute()`), which creates Custom Fields on **System Settings**: `k9_stock_entry_max_retries_section`, `k9_stock_entry_max_retries` (Int, default 3) and `k9_stock_entry_retry_delay` (Int, default 2 seconds). It is not listed in `patches.txt`; the two fields exist as Custom Fields on the sandbox. See [Custom fields](../reference/custom-fields.md).

## config/constants.py

| Constant | Value | Used by |
|---|---|---|
| `WEIGHT_ALERT_KG` | 2 | `analyze_weight_trends` |
| `WEIGHT_CHANGE_PERCENT_ALERT` / `_MODERATE` | 10 / 5 | Weight logic |
| `CERTIFICATION_EXPIRY_WARNING_DAYS` / `_CRITICAL_DAYS` | 30 / 7 | `check_certification_expiry` |
| `VACCINATION_REMINDER_DAYS` | 7 | `send_vaccination_reminders` |
| `WEIGHT_TREND_MIN_LOGS` / `WEIGHT_TREND_DAYS` | 3 / 7 | `analyze_weight_trends` |
| `TRAINING_COMPLIANCE_DAYS` | 30 | Compliance reporting |
| `BCS_UNDERWEIGHT_THRESHOLD` / `BCS_OVERWEIGHT_THRESHOLD` | 4 / 6 | Body condition score |
| `STOCK_CHECK_ITEM_GROUP_PATTERNS` | `["K9", "K-9", "Canine", "Dog"]` | `check_stock_levels` |
| `STOCK_CHECK_AUTO_MATERIAL_REQUEST` | True | `check_stock_levels` |
| `STOCK_CHECK_NOTIFICATION_ENABLED` | True | `check_stock_levels` |
| `STOCK_CHECK_DEFAULT_LEAD_TIME_DAYS` | 7 | Material Request `schedule_date` |

Constants are plain Python values; changing them needs a code change and a restart. The `K9 System Settings` single overrides the training report and some thresholds only where the code reads it (currently the compliance report task; see [K9 System Settings](../reference/k9-system-settings.md)).

## Related pages

- [Architecture](./architecture.md)
- [Developer index](./README.md)
