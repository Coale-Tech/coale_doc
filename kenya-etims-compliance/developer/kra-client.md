---
title: KRA Client
order: 30
---

# KRA Client

`utils/kra_client.py` provides `KRAClient`, the sole entry point for all outbound KRA eTIMS API calls. All business logic modules use `KRAClient` instead of calling `requests` directly.

## Instantiation

```python
from kenya_etims_compliance.utils.kra_client import KRAClient

client = KRAClient(branch_id="00")   # explicit branch
client = KRAClient()                  # auto-resolve from session user
```

`branch_id` is optional. When omitted, `_get_user_branch_id()` resolves it:
1. Looks for a `User Permission` record for the current user with `allow = Tax Branch Office, is_default = 1`.
2. Falls back to the sole active `TIS Device Initialization` if exactly one exists.
3. Returns `None` if no branch can be resolved (most calls will then return an error).

## Authentication headers

`_load_headers()` queries `TIS Device Initialization` for `branch_id = self.branch_id, active = 1` and returns:

```python
{
    "tin":    device.pin,          # Taxpayer Identification Number
    "bhfId":  device.branch_id,    # Branch ID (2 digits)
    "cmcKey": device.communication_key,  # Communication key from device initialization
}
```

These three headers are required by every KRA eTIMS API endpoint (except bootstrap endpoints called with `require_auth=False`).

## Base URL

`_get_base_url()` reads `api_mode` from the active `TIS Device Initialization` (`Sandbox` or `Production`) and calls `get_api_url(api_mode)` from `etims_settings.py` to return the base URL.

## `post(endpoint, payload, reference_doctype, reference_name, require_auth)`

The core method for all KRA API calls.

**Parameters:**

| Parameter | Type | Default | Description |
|---|---|---|---|
| `endpoint` | str | required | API endpoint name, e.g. `saveTrnsSalesOsdc` |
| `payload` | dict | required | JSON body to POST |
| `reference_doctype` | str | `None` | For audit trail; written to `Integration Request` |
| `reference_name` | str | `None` | For audit trail |
| `require_auth` | bool | `True` | Set `False` for bootstrap endpoints that do not need headers |

**Return value:**

```python
{"Success": <data>}    # resultCd == "000", data = response["data"]
{"Success": None, "Empty": True}  # resultCd == "001" (no results)
{"Error": "<message>", "Retryable": bool}  # any error
```

**Circuit breaker:**
- Checks Redis key `etims_circuit_breaker`. If ≥ 5, returns `{"Error": "eTIMS circuit breaker is open...", "Retryable": True}` immediately.
- `ConnectionError` or `Timeout` increments the counter (TTL 300 seconds).
- A successful call resets the counter (`frappe.cache.delete_value`).

**Retry loop:**
- Retries up to `max_retry_attempts` (from `eTIMS Settings`, default 3) when `enable_retry_logic` is set.
- Without `enable_retry_logic`, runs exactly once.
- Waits `retry_delay` seconds (default 2) between attempts.
- Only `ConnectionError` triggers a retry; `Timeout` increments the breaker and returns immediately.

**Timeout:**
- Per-request timeout from `eTIMS Settings.api_timeout` (default 30 seconds).
- Sent to `requests.post(timeout=timeout)`.

## Convenience methods

| Method | Endpoint |
|---|---|
| `save_sales(payload, ref_dt, ref_name)` | `saveTrnsSalesOsdc` |
| `insert_purchase(payload, ref_dt, ref_name)` | `insertTrnsPurchase` |
| `insert_stock_io(payload, ref_dt, ref_name)` | `insertStockIO` |
| `save_item(payload, ref_dt, ref_name)` | `saveItem` |
| `search_item(payload)` | `searchItem` |
| `search_stock_move(payload)` | `searchStockMove` |
| `search_trns(endpoint, payload)` | Arbitrary endpoint |
| `stock_release_no_save(payload, ref_dt, ref_name)` | `stockReleaseNoSaveReq` |
| `search_stock_release_no(payload)` | `searchStockReleaseNo` |
| `select_stock_release_no_list(payload)` | `selectStockReleaseNoList` |
| `select_item(payload)` | `selectItem` |
| `select_trns_sales_info(payload)` | `selectTrnsSalesInfo` |
| `select_trns_purchase_info(payload)` | `selectTrnsPurchaseInfo` |
| `select_notice_info(payload)` | `selectNoticeInfo` |
| `select_org_usr_info()` | `selectOrgUsrInfo` |
| `check_status()` | `selectOrgUsrInfo` (with timing) |

## `_handle_response(response_json, endpoint)`

Called after a successful HTTP response. Maps KRA `resultCd` to a return value:
- `000` → `{"Success": data}` and resets circuit breaker
- `001` → `{"Success": None, "Empty": True}` and resets circuit breaker
- Any other → looks up in `error_codes.KRA_ERROR_CODES`, builds error string, calls `_log_error`, returns `{"Error": ...}`
- If `wrnCd > 0` in the response, calls `frappe.msgprint` with the warning (orange indicator) but still returns the success or error result normally.

## Audit trail

`_log_api_call(endpoint, reference_doctype, reference_name, result_cd, result_msg, status)`:
- Only runs when `reference_doctype` is not `None`.
- Inserts an `Integration Request` record with `integration_request_service = "eTIMS"`.
- Never raises — logging failures are caught and logged via `frappe.log_error`.

## Error logging

`_log_error(title, description)`:
- Calls `frappe.log_error(title=f"KRA API: {title}"[:140], message=str(description)[:2000])`.
- Uses `frappe.log_error` (not a direct DB insert) for transaction safety.
- On failure, logs `eTIMS: KRA client logging fallback failed`.

## Exception handling

| Exception | Behaviour |
|---|---|
| `requests.JSONDecodeError` | Returns `{"Error": "KRA API returned invalid JSON", "Retryable": True}` |
| `requests.ConnectionError` | Increments circuit breaker; retries if attempts remain; else returns `{"Error": "KRA API unreachable after N attempts", "Retryable": True}` |
| `requests.Timeout` | Increments circuit breaker; returns `{"Error": "KRA API timed out after N seconds", "Retryable": True}` |
| Any other `Exception` | Returns `{"Error": "KRA API error: <str>", "Retryable": False}` |

## Related pages

- [Error Codes](../administration/error-codes.md)
- [Device Status](../administration/device-status.md)
- [Architecture](architecture.md)
