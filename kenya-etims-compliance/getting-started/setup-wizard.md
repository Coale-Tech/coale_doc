---
title: Setup Wizard
order: 20
---

# Setup Wizard

The eTIMS Setup Wizard takes a new site through the eight steps needed before invoices can be sent to KRA. It is a Frappe page (`etims-setup-wizard`, open it at `/app/etims-setup-wizard`) backed by whitelisted methods in `kenya_etims_compliance/custom_methods/setup_wizard.py`. When it opens, it calls `get_setup_status` to work out which steps are already done, and marks those steps complete.

![eTIMS Setup Wizard on a configured site: steps 1 to 6 complete, step 7 active](../images/setup-wizard-01-step1.png)

**Permission:** every wizard method begins with the same check. If the session user has neither `System Manager` nor `eTIMS Administrator`, it throws `Not permitted` (a `frappe.PermissionError`).

## Overview of steps

| Step | Server method | What it does |
|---|---|---|
| 1 Company | `step1_validate_company(company)` | Checks that the company has a `Tax ID` (KRA PIN) in the right format |
| 2 Environment | `step2_test_connectivity(api_mode)` | Sends a test `selectCodeList` request through `KRAClient` |
| 3 Device | `step3_initialize_device(company, branch_id, serial_number, api_mode)` | Creates `Tax Branch Office` and `TIS Device Initialization`, then calls KRA device initialisation |
| 4 Branch | `step4_assign_branch(branch_id)` | Gives the current user a default `User Permission` on the branch |
| 5 Classifications | `step5_fetch_classifications()` | Fetches KRA item classifications (`selectItemClsList`) into `eTIMS Item Classification` |
| 6 Tax Templates | `step6_create_tax_templates(company)` | Creates five `Item Tax Template` records for KRA codes A–E |
| 7 Items | `step7_bulk_register_items(limit=50)` | Registers up to 50 unregistered items with KRA |
| 8 Verify | `step8_verify_setup()` | Runs seven readiness checks |

### How the wizard decides a step is already done

`get_setup_status` reports these facts. The wizard uses them to mark steps complete:

| Status key | How it is computed |
|---|---|
| `company`, `pin` | The first `Company` that has `tax_id` set |
| `device_initialized` | The first active `TIS Device Initialization` has a `communication_key` |
| `branch_configured` | At least one `Tax Branch Office` exists |
| `tax_templates_exist` | At least five `Item Tax Template` records have `custom_code` in A–E |

## Step 1: Company

Choose the ERPNext company that is registered with KRA. `step1_validate_company` reads `Company.tax_id`:

- If it is empty, the step returns status `error` with the message `Company has no Tax ID (KRA PIN) configured`.
- If it does not match `^[A-Z]\d{9}$` (one capital letter followed by nine digits), the step returns status `warning` with the message `PIN format may be incorrect: <tax_id>. Expected: letter + 9 digits`.
- Otherwise it returns `success` with the PIN.

Before you start, enter the KRA PIN in the **Tax ID** field of the Company.

## Step 2: Environment

Choose **Sandbox** or **Production**. `step2_test_connectivity`:

1. Works out the URL for the chosen mode with `get_api_url(api_mode)`. The URL comes from [eTIMS Settings](etims-settings.md), or the built-in default if Settings leaves it blank. This URL is only **displayed** in the result.
2. Posts `{"lastReqDt": "20200101000000"}` to `selectCodeList` through `KRAClient()`. `KRAClient` ignores the mode chosen here. It sends the request to the URL for the `api_mode` of the active `TIS Device Initialization` for the user's branch, or to Sandbox if there is no such device.
3. Returns `success` (`Connected to <api_mode> API`) if the response has a `Success` value **or** is not marked `Retryable`. Returns `error` if the response is retryable, or if a `requests` connection, timeout or HTTP error is raised.

> **Known issue:** on a new site, before step 3 has created a device, `KRAClient` cannot build its authentication headers. It returns a non-retryable `Error` without contacting KRA, so step 2 reports `Connected to ... API` even though no network call was made. Step 2 only really tests connectivity after a device exists. See [Sandbox and Production](sandbox-and-production.md).

Default URLs (from `get_api_url` in `etims_settings.py`):

- Sandbox: `https://etims-api-sbx.kra.go.ke/etims-api/`
- Production: `https://etims-api.kra.go.ke/etims-api/`

## Step 3: Device

Enter the **Branch ID** (the KRA branch code, for example `00` for the head office) and the device **Serial Number** issued by KRA. `step3_initialize_device`:

1. Inserts a `Tax Branch Office` with this `branch_id` if one does not already exist.
2. Loads the `TIS Device Initialization` for this `branch_id`, or creates a new one. It sets `company`, `pin` (from `Company.tax_id`), `branch_id`, `device_serial_number`, `api_mode` and `active = 1`, then saves.
3. Calls `doc.deviceVerificationReq()`, which is the KRA device initialisation call on the device record. See [TIS Device Initialization](../reference/tis-device-initialization.md).
4. Runs `frappe.db.commit()`, so the device record is saved even if a later step fails.
5. If the result contains `Success`, assigns the branch to the current user (the same logic as step 4) and returns `success` with KRA's message. Otherwise it returns `error` with KRA's `Error` text, or `Device initialization failed`.

Running step 3 again for a branch that already has a device **updates** that device instead of creating a second one.

## Step 4: Branch

`step4_assign_branch` calls `_assign_branch_to_user(branch_id)`. If the current user has no `User Permission` with `allow = Tax Branch Office` and `for_value = <branch_id>`, it creates one with `is_default = 1`. It returns `Branch <branch_id> assigned to <user>`.

Other users need their own branch permission. See [Branches](branches.md).

## Step 5: Classifications

`step5_fetch_classifications` posts `{"lastReqDt": "20200101000000"}` to `selectItemClsList`. For each entry in `itemClsList` whose `itemClsCd` is not already an `eTIMS Item Classification` name, it inserts a record with these fields:

| KRA field | DocType field |
|---|---|
| `itemClsCd` | `item_class_code` (also the record name) |
| `itemClsNm` | `item_class_name` |
| `itemClsLvl` | `item_class_level` |
| `taxTyCd` | `taxation_type_code` |
| `useYn` (default `Y`) | `usedunused` |

The result reports `created` (new records) and `total` (all classification records). There is no explicit commit: if any insert fails, the whole step rolls back. See [eTIMS Item Classification](../reference/etims-item-classification.md).

## Step 6: Tax Templates

`step6_create_tax_templates` creates one `Item Tax Template` for each KRA tax code:

| `custom_code` | `custom_code_name` | Tax rate used |
|---|---|---|
| A | VAT 16% | 16 |
| B | Zero Rated | 0 |
| C | Exempt | 0 |
| D | Non-VAT | 0 |
| E | Excise Duty | 0 |

- The template title is `KRA <code> - <name>`, for example `KRA A - VAT 16%`.
- If the company has a non-group `Account` with `account_type = Tax`, the first one found is added as the tax row with the rate above. If there is none, the template is created with no tax row.
- Codes that already have an `Item Tax Template` with that `custom_code` are skipped.

> **Unverified:** whether KRA's own tax type labels for codes B–E match the names the wizard uses. The names above are the wizard's labels from code, not KRA's.

## Step 7: Items

`step7_bulk_register_items(limit=50)` selects up to 50 `Item` records with `custom_registered_in_tims = 0`, `custom_item_classification_code` set and `disabled = 0`, then passes them to `custom_methods.bulk_operations.bulk_register_items`. If no item matches, it returns `All items already registered`.

Items that have no classification code are **not selected**, so they never appear in the result. Run the step again to process the next 50. See [Item Registration](../workflows/item-registration.md) and [Bulk Operations](../workflows/bulk-operations.md).

## Step 8: Verify

`step8_verify_setup` returns a list of checks. Its overall status is `success` only if every check passes; otherwise it is `warning`.

| Check label | Passes when |
|---|---|
| Company KRA PIN | Any `Company` has `tax_id` set |
| Device Initialized | An active `TIS Device Initialization` has `communication_key` set |
| Branch Configured | At least one `Tax Branch Office` exists |
| User Branch Permission | `eTIMS.get_user_branch_id()` returns a branch for the current user. This is a default `User Permission` on `Tax Branch Office`, or the only active device if there is just one |
| Item Classifications (n) | `n > 0` |
| Tax Templates (n/5) | `n >= 5` |
| Scheduler Active | `frappe.utils.scheduler.is_scheduler_inactive()` is `False` |

## After the wizard

1. Give your team the right [roles](roles-and-permissions.md) and [branches](branches.md).
2. Review [eTIMS Settings](etims-settings.md) for retry and queue behaviour.
3. Register any items the wizard skipped. See [Item Registration](../workflows/item-registration.md).
4. Submit a test Sales Invoice on Sandbox and check the receipt. See [Sales Invoice Sync](../workflows/sales-invoice-sync.md) and [Receipts and QR Codes](../workflows/receipts-and-qr-codes.md).
