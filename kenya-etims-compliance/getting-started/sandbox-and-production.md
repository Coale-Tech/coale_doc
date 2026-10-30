---
title: Sandbox and Production
order: 50
---

# Sandbox and Production

KRA runs two eTIMS environments, **Sandbox** and **Production**. In this app the environment is chosen **per device**, not site-wide: every `TIS Device Initialization` record has an **API Mode** (`api_mode`, options `Sandbox` / `Production`), and each API call uses the mode of the active device for the user's branch.

## The two URLs

The URL for each mode comes from `get_api_url(api_mode)` in `etims_settings.py`:

```python
def get_api_url(api_mode):
    settings = get_etims_settings()
    if api_mode == "Production":
        return settings.get("production_api_url", "https://etims-api.kra.go.ke/etims-api/")
    else:
        return settings.get("sandbox_api_url", "https://etims-api-sbx.kra.go.ke/etims-api/")
```

| Mode | Settings field | Built-in default |
|---|---|---|
| Sandbox (also any value other than `Production`) | `sandbox_api_url` | `https://etims-api-sbx.kra.go.ke/etims-api/` |
| Production | `production_api_url` | `https://etims-api.kra.go.ke/etims-api/` |

Change these fields in [eTIMS Settings](etims-settings.md) if KRA publishes new endpoints. The endpoint name (for example `saveTrnsSalesOsdc`) is appended directly to the URL, so keep the trailing `/`.

## How a request picks its environment

There are two code paths that call KRA. Both resolve the environment the same way:

| Path | Used by | URL resolution | Headers |
|---|---|---|---|
| `KRAClient.post()` (`utils/kra_client.py`) | Most calls: sales, purchases, stock, code searches, wizard | `_get_base_url()` reads `api_mode` from the `TIS Device Initialization` with `branch_id = <client branch>` and `active = 1`. If there is none, it uses `Sandbox` | `tin`, `bhfId`, `cmcKey` from the same active device |
| `eTIMS.tims_base_url()` (`utils/etims_utils.py`) | Older direct `requests` calls, for example [eTIMS Branch User](../reference/etims-branch-user.md) registration | Same lookup on the user's branch. If there is no active device, it falls back to Sandbox | `eTIMS.get_headers()`, the same three keys |

The branch is the current user's default `User Permission` on `Tax Branch Office` (`eTIMS.get_user_branch_id()`). If the user has none and **exactly one** active device exists, that device's branch is used. See [Branches](branches.md).

So branches can run in different environments: one branch's device can be on Sandbox while another's is on Production.

### When there is no active device

`KRAClient.post()` with authentication (every endpoint except device initialisation) returns this error without contacting KRA:

```
No active TIS Device Initialization for branch '<branch_id>'. Cannot call KRA API without authentication headers (tin, bhfId, cmcKey).
```

The error is marked `Retryable: False`.

### Device initialisation is the exception

`TIS Device Initialization.deviceVerificationReq()` (the **Initialize Device** button, and wizard step 3) calls `selectInitOsdcInfo` with `require_auth=False`. It uses the URL for **that record's own** `api_mode`, not the user's branch device. This is how a new device gets its first communication key. See [TIS Device Initialization](../reference/tis-device-initialization.md).

## What KRA returns per device

`selectInitOsdcInfo` returns values that are saved on the device record:

| Field | Source in KRA response |
|---|---|
| `communication_key` | `info.cmcKey`, also copied to [TIS Communication Key](../reference/tis-communication-key.md) |
| `device_id` | `info.dvcId` |
| `sales_control_unit_id` | `info.sdcId` |
| `mrc_no` | `info.mrcNo` |

You provide `pin` (fetched from the Company's `tax_id`), `branch_id` and `device_serial_number`.

> **Unverified:** whether KRA issues different serial numbers and communication keys for Sandbox and Production for the same taxpayer. The app treats them as plain values on the device record and does not enforce either way.

## Moving a branch from Sandbox to Production

The app has no dedicated switch-over function. Based on how the code resolves the environment, these are the levers:

1. `api_mode` on the branch's active `TIS Device Initialization` decides where every authenticated call goes.
2. The `communication_key` on that record is sent as `cmcKey`. It must be the key KRA issued for that environment, so re-run **Initialize Device** after changing `api_mode` and the serial number.
3. Only devices with `active = 1` are used. `KRAClient` takes the **first** active device it finds for a branch, so leave only one active device per branch.
4. Wizard step 3 updates the existing device for a branch instead of creating a new one. Running the wizard again with **Production** therefore overwrites the Sandbox device record.
5. [eTIMS Settings](etims-settings.md) > **Training Mode** is separate from the environment. Turn it off for live trading (see below).

> **Unverified:** KRA-side requirements for production approval (certification, OSCU/VSCU sign-off). Follow KRA's onboarding instructions; the app does not check them.

## Training Mode is not Sandbox

| | API Mode = Sandbox | eTIMS Settings > Training Mode |
|---|---|---|
| Where set | `TIS Device Initialization.api_mode` | `eTIMS Settings.training_mode` |
| Effect in code | Requests go to the sandbox URL | `sales_invoice.py` sets `rcptTyCd = "T"` in the sales payload. The **Kenya Detailed Tax Invoice** and **Kenya eTIMS POS Receipt** print formats show a TRAINING watermark/banner with `THIS IS NOT AN OFFICIAL RECEIPT` |
| Endpoint | Sandbox | Whatever the device's `api_mode` points to |

The help text on the field reads: "When enabled, all receipts are marked as TRAINING and are not official fiscal documents. Receipt type code is set to 'T'. Disable for production use."

## Network requirements

The Frappe server, including its background workers (the scheduler retries queued invoices every 5 minutes), needs outbound HTTPS to the host of each URL in use:

- `etims-api-sbx.kra.go.ke` (Sandbox)
- `etims-api.kra.go.ke` (Production)

`KRAClient` uses the `api_timeout` setting (default 30 seconds) for each request. The direct `requests` calls made through `eTIMS.tims_base_url()` set no timeout.

To test connectivity, use **Initialize Device** on a device record, or any code search on [eTIMS Code Information](../reference/etims-code-information.md) once a device exists. Wizard step 2 does not test connectivity before a device exists (see [Setup Wizard](setup-wizard.md#step-2-environment)).

## Related pages

- [TIS Device Initialization](../reference/tis-device-initialization.md)
- [eTIMS Settings](etims-settings.md)
- [KRA client](../developer/kra-client.md)
- [Troubleshooting](../administration/troubleshooting.md)
