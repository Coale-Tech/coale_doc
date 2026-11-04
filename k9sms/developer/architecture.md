---
title: Architecture
order: 10
---

## Modules

`modules.txt` lists five modules, each a folder under `k9sms/` with `doctype/`, `report/`, `api.py`, `dashboard.py`, `number_card/`, `dashboard_chart/`, `workflow/` and `print_format/` as needed:

| Module | DocTypes | Reports |
|---|---|---|
| K9 Management | K9 Profile, K9 Profile Specialization, K9 Status History, K9 Breed, K9 Specialization (+ K9 Specialization Item), K9 Scent Type, K9 Handler Assignment, K9 Kennel Facility, K9 System Settings (single), K9 Security Audit Log | K9 Unit Readiness |
| K9 Health | K9 Medical Record, K9 Medication Item, K9 Medical Cost Item, K9 Medical Leave, K9 Weight Log, K9 Vaccine Type, Veterinary Provider | K9 Health Summary |
| K9 Logistics | K9 Diet Plan, K9 Diet Supplement Item, K9 Feeding Log, K9 Vehicle | - |
| K9 Operations | K9 Deployment, K9 Detection Item, K9 Incident Report, K9 Incident Party / Injury / Witness / Action | K9 Court Pack Generator, K9 Deployment Statistics, K9 Service Statistics |
| K9 Training | K9 Certification, K9 Training Log, K9 Response Time Item, K9 Training Aid Log Item, K9 Training Aid Item, K9 Training Program, K9 Training Program Enrollment, K9 Training Program Session, K9 Training Program Template, K9 Monthly Training Record, K9 Monthly Training Day, K9 Scent Detection Item, K9 Equipment Item, K9 Training Compliance Report, K9 Training Compliance Item | K9 Certification Status, K9 Monthly Training Summary, K9 Training Compliance Report, K9 Training Program Progress |

44 DocTypes in total; see [Reference](../reference/README.md) for the field-level pages.

## Layers

```
Desk forms (DocType JSON + *.js)      Vue frontend (/k9sms)         Mobile / external clients
        |                                      |                              |
        |   frappe.client.*  +  k9sms.api.*  (whitelisted, session auth)      |
        v                                      v                              v
 DocType controllers (validate / on_submit)  <-  hooks.doc_events (k9sms/events/*.py)
        |                                                                     
        v                                                                     
 MariaDB tabK9 ...     Scheduler (k9sms/tasks.py)      Notifications / Workflows (fixtures)
```

- **Controllers** (`k9sms/<module>/doctype/<name>/<name>.py`) hold the business rules: validations and cross-document updates. Most of the behaviour lives here.
- **`k9sms/events/`** holds the functions bound in `hooks.doc_events`. Several are empty stubs (`pass`): `events.certification.update_status`, `update_profile_status`, `events.feeding_log.prefill_from_diet_plan`, `calculate_variance`, `create_stock_entry`, `events.training_log.validate_k9_availability`. The controllers implement the equivalent logic (for example the Feeding Log controller does the prefill, variance and stock entry itself). Do not rely on those hooks for behaviour.
- **`k9sms/api/` and `<module>/api.py`** are the whitelisted endpoints for the frontend (see [API reference](./api-reference.md)). The functions in `k9_management/api.py` wrap `security.py` (rate limit, auth, sanitising, audit log).
- **`tasks.py`** holds the six scheduler tasks ([Scheduled jobs](../administration/scheduled-jobs.md)).
- **`config/constants.py`** holds thresholds imported by `tasks.py`.

## Core data flow

1. A **K9 Profile** is the hub; nearly every other DocType links to it through `k9_profile`.
2. A submitted **K9 Handler Assignment** of type Primary writes `K9 Profile.current_handler`; cancelling reverts to the previous Primary handler. Validation prevents overlaps and enforces the per-handler capacity.
3. **K9 Medical Leave** submit sets the profile status to Medical Leave; **K9 Medical Record** submit updates `last_vet_visit`/health data; **K9 Weight Log** submit updates `current_weight_kg` and weight status.
4. **K9 Deployment** validation blocks deployment of K9s on Medical Leave, Retired or Deceased (the readiness guard), computes duration and sets `incident_report_required` from use of force / bite; on submit it updates profile deployment totals.
5. **K9 Training Log** submit updates profile training hours and, through `events.training_program.update_program_progress`, enrolment progress. **K9 Training Program** submit initialises enrolments and sets `current_training_program` on each K9.
6. **K9 Feeding Log** submit tries to create a Stock Entry (Material Consumption) for the food item.
7. Status transitions on **K9 Profile** write a **K9 Status History** row and notify (see the controller page [K9 Profile](../reference/k9-profile.md)).

## Auxiliary files

| Path | Purpose |
|---|---|
| `install.py` | `before_install`, `after_install` (message), `import_scent_types()`, training template import helpers. |
| `setup.py` | `setup_wizard_complete` (no-op). |
| `security.py` | Rate limit, auth validators, input sanitising, audit logging. |
| `utils.py` | `check_app_permission()` for the apps screen. |
| `www/k9sms.py`, `www/k9sms.html` | Serves the built SPA; `get_context` sets `no_cache` and `boot_info`. |
| `workspace/`, `workspace_sidebar/`, `desktop_icon/` | Desk workspaces per module (K9 Health, K9 Logistics, K9 Management, K9 Operations, K9 Training), sidebar and desktop icons. |
| `patches/create_k9_roles.py` | Creates roles; listed under `[pre_model_sync]` in `patches.txt`. |
| `demo/setup_demo_data.py` | Demo data generator. |
| `mobile_app_config.json` | Config for the mobile client. |

## Related pages

- [Hooks and configuration](./hooks-and-configuration.md)
- [Reference index](../reference/README.md)
- [Developer index](./README.md)
