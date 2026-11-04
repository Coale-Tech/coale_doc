---
title: Extending
order: 50
---

## Deployment readiness guard

`K9Deployment.validate()` calls `validate_k9_availability()` (`k9_operations/doctype/k9_deployment/k9_deployment.py`). It reads `K9 Profile.status` and throws:

- `Medical Leave` -> `K9 is on Medical Leave and cannot be deployed. Please create a new deployment after medical clearance.`
- `Retired` -> `K9 is Retired and cannot be deployed.`
- `Deceased` -> `K9 is Deceased and cannot be deployed.`

Status values `Light Duty`, `In Training`, `Transferred` are not blocked by the DocType; the mobile API `start_deployment` is stricter and accepts only Active and Light Duty (`K9 is not available for deployment`). To add a rule (for example block `In Training`), add another branch in `validate_k9_availability`, or add a `validate` doc event in your own app:

```python
# hooks.py of your app
doc_events = {"K9 Deployment": {"validate": "my_app.k9.block_in_training"}}

# my_app/k9.py
import frappe
def block_in_training(doc, method=None):
    if frappe.db.get_value("K9 Profile", doc.k9_profile, "status") == "In Training":
        frappe.throw("K9 is In Training and cannot be deployed.")
```

Screens: [Deployments and readiness](../workflows/deployments-and-readiness.md) shows the guard errors.

## Handler assignment capacity

`K9HandlerAssignment.validate_handler_capacity()` counts the handler's active submitted Primary assignments and compares to `get_max_k9s_per_handler()`: the Custom Field `k9_max_per_handler` on System Settings if set, otherwise 3. Warns when approaching the limit and throws `Handler Capacity Exceeded` at it. `k9_max_per_handler` is not created by the app on the sandbox (no such Custom Field exists), so the default of 3 applies unless you add a Custom Field `k9_max_per_handler` (Int) to **System Settings**.

## Court pack

Implemented as the Script Report [K9 Court Pack Generator](../reports/k9-court-pack-generator.md) plus the print format `K9 Court Pack` (Jinja, K9 Profile). To add a block, append rows in `get_court_pack_data` in `k9_operations/report/k9_court_pack_generator/k9_court_pack_generator.py` (each row is `{"section": ..., "detail": ...}`) and mirror it in the print format.

## Stock integration (Feeding Log)

`K9FeedingLog.on_submit` -> `create_stock_entry_with_retry()`:

1. Without a Warehouse on the log nothing happens (no stock entry, no error). Without a Food Item the failure `Food Item not specified. Cannot create stock entry.` is recorded. If the Item does not exist the controller tries `auto_create_item` (see `item_creation_utils`); otherwise the failure is recorded (see [K9 Feeding Log](../reference/k9-feeding-log.md) for the exact messages).
2. Reads `k9_stock_entry_max_retries` (default 3) and `k9_stock_entry_retry_delay` (default 2 s) from System Settings custom fields.
3. Creates and submits a Stock Entry of type `Material Consumption`, quantity `actual_amount_grams / 1000` kg from the log's warehouse, company from `frappe.defaults`.
4. Retries only when the error text contains `deadlock`, `lock wait timeout`, `connection`, `timeout`, `temporarily unavailable` or `try again` (case-insensitive); each retry is logged under the Error Log title `K9 Feeding Log Stock Entry Retry`.
5. On success sets `stock_entry`, `stock_entry_created = 1`; on failure sets `stock_entry_creation_failed = 1` and `stock_entry_error_message` (Error Log title `K9 Feeding Log Stock Entry`). With `stock_entry_mandatory` on, a `Stock Entry Required` validation error aborts the submit; otherwise a yellow warning is shown and the submit proceeds. `retry_stock_entry_creation` re-runs the creation for a submitted log.

See [K9 Feeding Log](../reference/k9-feeding-log.md) and [Logistics and feeding](../workflows/logistics-and-feeding.md).

## Adding fields to K9 DocTypes

Use Custom Fields or the Customize Form tool from your own app's fixtures; avoid editing the DocType JSON in `k9sms`. For list/form behaviour add a client script keyed on the DocType name. Existing client scripts: K9 Profile (status reason prompt, status statistics button), K9 Deployment (indicators, **Create Incident Report** button), K9 Vehicle (maintenance indicators), K9 Training Program (**Enroll K9s**), K9 Training Program Template (**Generate Sessions**, **Duplicate Template**, **View Schedule**), K9 Medical Leave, K9 Medical Record, K9 Weight Log, K9 Diet Plan.

## Adding a report

Create `k9_<module>/report/<name>/<name>.json` (and `.py` for a Script Report) in the module, set `ref_doctype` and `roles`, and test it with a user that holds only the intended role. Declare the filters in the report JSON **or** a `.js` file; `get_filters()` in the Python file is not read by Desk (see [K9 Certification Status](../reports/k9-certification-status.md)).

## Testing

Test files exist next to some controllers (`test_k9_profile_audit.py`, `test_stock_entry_improvements.py`). Run with `bench --site <site> run-tests --app k9sms`.

> **Unverified:** the test suite was not run during documentation.

## Related pages

- [Hooks and configuration](./hooks-and-configuration.md)
- [K9 Deployment](../reference/k9-deployment.md)
- [Developer index](./README.md)
