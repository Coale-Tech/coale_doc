---
title: Extending
order: 50
---

# Extending

This page shows how to add behaviour to eTIMS from your own Frappe app without editing `kenya_etims_compliance`. Changes made inside the app are lost on the next update. Every extension point below exists in the code. Function paths are relative to the `kenya_etims_compliance` package.

## 1. Add document hooks in your own app

The app attaches its logic through `doc_events` in `hooks.py`. For example, Sales Invoice `before_validate` runs `custom_methods.sales_invoice.enforce_vat_obligation` and `before_save` runs `custom_methods.sales_invoice.validate`. The full table is on [Hooks](hooks.md). Frappe runs the hooks of every installed app, so add your own entries in your app's `hooks.py` instead of overriding these:

```python
# your_app/hooks.py
doc_events = {
    "Sales Invoice": {
        "on_submit": "your_app.etims_ext.after_etims_submit",
    }
}
```

Hooks from different apps run in app install order. Read eTIMS results only from fields that are set by the time your hook runs. On submit, the eTIMS call may still be queued (see section 3), so do not expect `custom_update_sales_to_etims` to be set yet.

## 2. Call KRA through `KRAClient`

Use `utils/kra_client.py` `KRAClient` for any new KRA endpoint. Do not call `requests` directly. The client resolves the branch's TIS Device Initialization and adds the auth headers. It also applies timeout, retry and the circuit breaker. See [KRA client](kra-client.md).

```python
from kenya_etims_compliance.utils.kra_client import KRAClient

result = KRAClient(branch_id="00").post(
    "selectNoticeList",
    {"lastReqDt": "20260101000000"},
    reference_doctype="eTIMS Code Information",
)
if result.get("Error"):
    frappe.throw(result["Error"])  # result also carries "Retryable": bool
data = result["Success"]
```

`post` returns `{"Success": <data>}` or `{"Error": "<message>", "Retryable": bool}`. It does not raise exceptions for KRA errors, so always check for `"Error"`.

> **Warning:** `KRAClient` sends requests to the device's api_mode, which can be Production. Test new endpoints on a site whose device is in Sandbox. See [Sandbox and production](../getting-started/sandbox-and-production.md).

## 3. Send through the invoice queue

To send a document asynchronously with the app's retry handling, call `custom_methods/queue_processor.py`:

```python
from kenya_etims_compliance.custom_methods.queue_processor import enqueue_invoice

queue_name = enqueue_invoice(doc, payload, api_endpoint="saveTrnsSalesOsdc", branch_id="00")
```

The function creates an **eTIMS Invoice Queue** record (`status = Queued`, with reference DocType and name, endpoint, the JSON payload, branch and `queued_at`), enqueues the background job, and returns the queue record's name. The processor writes the result back to the queue fields on the source document (`custom_etims_queue_status` and related fields, see [Custom fields](custom-fields.md)). Retries and the failed-entry handling are on [Invoice queue and retry](../workflows/invoice-queue-and-retry.md).

## 4. Listen to realtime events

| Event | Published by | Payload | Use |
|---|---|---|---|
| `etims_invoice_signed` | `queue_processor.py`, after a Sales Invoice is sent | `{"invoice", "status": "Sent", "qr_url"}`, site-wide, after commit | POS or custom UIs waiting for the signed receipt |
| `etims_bulk_progress` | `bulk_operations.py` (bulk item update/register loops) | `{"current", "total", "item"}` | Progress bars |

```javascript
frappe.realtime.on("etims_invoice_signed", (data) => {
    if (data.invoice === cur_frm?.doc.name) cur_frm.reload_doc();
});
```

`etims_invoice_signed` is broadcast to the whole site with no room or user, so filter on `invoice` yourself.

## 5. Reuse KRA error messages

`utils/error_codes.py` maps KRA `resultCd` values to readable messages (`KRA_ERROR_CODES`, `KRA_WARNING_CODES`, `get_error_message(result_cd)`, `get_warning_message(warning_cd)`). Use these so your messages match the app's. See [Error codes](../administration/error-codes.md).

## 6. Add scheduled work

Add your own `scheduler_events` in your app's `hooks.py`. The app's jobs (`tasks.py`) are listed on [Scheduled jobs](../administration/scheduled-jobs.md). Before adding a job, check that it does not duplicate one of them, for example the 15-minute purchase fetch.

## 7. Add custom fields

Create fields in your own app (fixtures or `create_custom_fields` in `after_migrate`). Do not give them module "Kenya Etims Compliance": the app's fixture filter would export them into this app. See [Custom fields](custom-fields.md).

## Related pages

- [Architecture](architecture.md)
- [Hooks](hooks.md)
- [KRA client](kra-client.md)
- [Testing](testing.md)
