---
title: Device Status
order: 40
---

# Device Status

The `device_status.py` module exposes two whitelisted API functions used by the Desk UI to check OSCU/VSCU connectivity and manage copy receipts.

## `check_connection`

**Endpoint:** `kenya_etims_compliance.custom_methods.device_status.check_connection`

**Used by:** The **Test Connection** button in eTIMS Settings.

**Parameters:**

| Parameter | Type | Required | Description |
|---|---|---|---|
| `branch_id` | string | No | Tax Branch Office ID to test. If omitted, `KRAClient` resolves the branch from the current user's default User Permission or the sole active TIS Device Initialization. |

**How it works:**
1. Instantiates `KRAClient(branch_id)`.
2. Checks `client.headers`: if empty (no active `TIS Device Initialization` for the branch), returns `{connected: False, response_time_ms: 0, error: "No active TIS Device Initialization found for this branch"}` immediately without calling KRA.
3. Calls `client.check_status()`, which calls `selectOrgUsrInfo` (TIS Spec §21.7.8) and measures round-trip time.
4. Returns `{connected: bool, response_time_ms: int, error: str}`.

**Return shape:**

```json
{
  "connected": true,
  "response_time_ms": 142,
  "error": ""
}
```

Or on failure:

```json
{
  "connected": false,
  "response_time_ms": 0,
  "error": "No active TIS Device Initialization found for this branch"
}
```

**Exception handling:** `requests.ConnectionError`, `requests.Timeout`, and `requests.HTTPError` are caught and returned as `connected: False`. Any other exception propagates to the Frappe error handler and is shown as a dialog to the user.

## `increment_copy_count`

**Endpoint:** `kenya_etims_compliance.custom_methods.device_status.increment_copy_count`

**Used by:** The Copy Receipt button on the Sales Invoice form (via `custom_methods/sales_invoice.js`).

**Parameters:**

| Parameter | Type | Required | Description |
|---|---|---|---|
| `invoice_name` | string | Yes | The name of the Sales Invoice to increment |

**How it works:**
1. Reads `custom_receipt_copy_count` from the Sales Invoice (defaults to 0 if null).
2. Increments by 1 and writes back via `frappe.db.set_value` with `update_modified=False` (does not bump the document's `modified` timestamp).
3. Returns `{count: int}` with the new value.

**TIS Spec reference:** Copy receipts (CS/CC receipt labels) are required under TIS Spec §4.1.2. A copy receipt must carry the original invoice number and a copy counter.

## Checking device status from the CLI

To test connectivity outside the Desk, you can call the status check directly:

```bash
bench --site <site> execute kenya_etims_compliance.custom_methods.device_status.check_connection \
  --kwargs '{"branch_id": "00"}'
```

Or to check all active branches:

```python
import frappe
from kenya_etims_compliance.utils.kra_client import KRAClient
devices = frappe.db.get_all("TIS Device Initialization", filters={"active": 1}, fields=["branch_id"])
for d in devices:
    result = KRAClient(branch_id=d.branch_id).check_status()
    print(d.branch_id, result)
```

## Related pages

- [TIS Device Initialization](../reference/tis-device-initialization.md)
- [KRA Client](../developer/kra-client.md)
- [Troubleshooting](troubleshooting.md)
