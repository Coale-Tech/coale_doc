---
title: eTIMS Code Information
order: 90
---

# eTIMS Code Information

`eTIMS Code Information` is a search form with three buttons that pull KRA reference data into ERPNext:

- **Search Code** loads KRA standard codes into code classifications, packing units, quantity units and countries.
- **Search Customer** looks up a taxpayer by PIN.
- **Search Notice** fetches KRA notices.

It is an ordinary (non-single) DocType: each record is one search sheet, named by hash. This site has two records.

![eTIMS Code Information list with two hash-named records](../images/etims-code-information-01-list.png)

![eTIMS Code Information form with the Code Search, Customer Search and Notice Search sections](../images/etims-code-information-02-form.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Kenya Etims Compliance |
| Single / child table / submittable | No / No / No |
| Naming | No `autoname`, so Frappe's default hash name |
| Allow Rename | Yes |
| Track Changes | Yes |
| Sort | `modified` |

## Fields

| Section | Label | Fieldname | Type | Notes |
|---|---|---|---|---|
| 1. Code Search | Last Search Date and Time | `last_search_date_and_time` | Datetime | Read-only. Set in memory after a successful code search (see controller) |
| | Start Search From | `code_request_datetime` | Datetime | Sent to KRA as `lastReqDt` (`YYYYMMDDHHMMSS`). **Required in practice:** the controller parses it with `strptime`, so leaving it empty raises an error |
| | Search Code | `search_code` | Button | Calls `codeSearchReq` |
| | View Search Response | `code_response_url` | Button | Opens the **eTIMS Code Classification** list. It does not show a raw response |
| 2. Customer Search | Customer TIN | `customer_tin` | Data | Sent as `custmTin` |
| | Search Customer | `search_customer` | Button | Calls `custSearchReq` |
| | Customer Details | `customer_details` | Table → [eTIMS Customer](etims-customer.md) | Filled by the customer search |
| 3. Notice Search | Last Search Date and Time | `last_request_date` | Datetime | Read-only. Set after a notice search |
| | Start Search From | `notice_date_and_time` | Datetime | Sent as `lastReqDt`. Required in practice, as for codes |
| | Search Notice | `search_notice` | Button | Calls `noticeSearchReq` |
| | Notices | `notices` | Table → [eTIMS Notice Item](etims-notice-item.md) | Filled by the notice search |

## Permissions

DocType JSON rows:

| Role | Read | Write | Create | Delete | Print | Email | Share | Export | Report |
|---|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |
| Sales User | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | No |

`installation/etims_roles.add_etims_role_permissions` also lists this DocType for eTIMS Administrator, Manager, Operator, the three clerk roles and Auditor. See [Roles and Permissions](../getting-started/roles-and-permissions.md#what-before_install-adds) for when those rows actually get added.

**Runtime check:** every search method first calls `can_sync_to_etims`. Users without `eTIMS Administrator`, `eTIMS Manager` or `eTIMS Operator` get `Permission Denied: you do not have permission to sync to eTIMS.`, even if they are System Managers.

## Controller behaviour (`etims_code_information.py`)

All three searches call KRA through `KRAClient().post(...)`, which uses the active device of the user's branch (see [Sandbox and Production](../getting-started/sandbox-and-production.md)). The form script shows the returned `{key: message}` in a dialog, using the key as the title and a green indicator, even for `Error`.

### `codeSearchReq()` (Search Code)

1. Posts `{"lastReqDt": <code_request_datetime>}` to `selectCodeList`.
2. `process_code_information`: for every entry in `clsList` whose `cdCls` is not already an `eTIMS Code Classification.code_class`, it inserts a classification and its `dtlList` rows into [eTIMS Code Classification](etims-code-classification.md). Existing classifications are **not** updated. If `clsList` is empty, it throws `No code data found for this period please try an earlier date!`.
3. `create_quantity_units`: for the class named `Quantity Unit`, it inserts each detail whose `cdNm` is not already an `eTIMS Quantity Unit.etims_code_name`. See [eTIMS Quantity Unit](etims-quantity-unit.md).
4. `create_packing_units`: the same for the class `Packing Unit` into [eTIMS Packing Unit](etims-packing-unit.md).
5. `create_country_code`: for the class `Country`, it inserts each `cd`/`cdNm` not already in [eTIMS Country](etims-country.md) (`code_name`/`country_name`).
6. Sets `last_search_date_and_time = code_request_datetime` and returns `{"Success": "Code search completed"}`. The method does not save the document afterwards.

If KRA returns an error, the dialog shows it. `ValidationError` and `DoesNotExistError` are logged as **eTIMS: Code Search failed** and return `Oops Bad Request!`.

> **Known issue:** if KRA returns result code `001` (no data), `KRAClient` returns `{"Success": None}`. Step 2 then calls `.get` on `None`, which raises an unhandled `AttributeError`, so the user sees a server error instead of the "No code data found" message.

### `custSearchReq()` (Search Customer)

1. Clears `customer_details` and saves.
2. Posts `{"custmTin": customer_tin}` to `selectCustomer`.
3. For each entry in `custList`:
   - `create_erp_customer` inserts an ERPNext **Customer** if none exists with that `customer_name` (`taxprNm`). It sets `custom_customer_pin = tin`, `custom_used_yn = Y`, `custom_customer_name`, `customer_type = Company` and `customer_group = Individual`.
   - It then appends an `eTIMS Customer` row (PIN, name, status code, county, sub-county, locality, location description) and saves.
4. Returns `{"Success": "Customer search completed"}`.

> **Note:** a successful customer search **creates ERPNext Customer records**. The hard-coded customer group `Individual` must exist, otherwise the insert fails.

> **Known issue:** the `eTIMS Customer` row is appended only when `check_customer_exists(tin)` returns false. That helper looks the PIN up in the `eTIMS Customer` table itself, so a PIN found by an earlier search will not appear in the table again.

### `noticeSearchReq()` (Search Notice)

1. Clears `notices` and saves.
2. Posts `{"lastReqDt": <notice_date_and_time>}` to `selectNoticeList`.
3. For each notice, `create_notice_record` creates or updates an [eTIMS Notice](etims-notice.md) by `notice_number`. If the notice is not already listed in a notice table, it is appended to `notices` and the document is saved.
4. Sets `last_request_date` and returns `{"Success": "Notice search completed"}`.

The daily scheduled job `tasks.fetch_kra_notices` also pulls notices. See [Scheduled Jobs](../administration/scheduled-jobs.md).

### `noticeInfoReq(notice_no)`

This whitelisted method has no button on this form. It calls `eTIMS.selectNoticeInfo(notice_no)` and returns `{"Success": ...}`, or logs the error with `eTIMS.log_errors("Notice Info", ...)` and returns `{"Error": ...}`.

## Related pages

- [eTIMS Code Classification](etims-code-classification.md), [eTIMS Packing Unit](etims-packing-unit.md), [eTIMS Quantity Unit](etims-quantity-unit.md), [eTIMS Country](etims-country.md)
- [eTIMS Customer](etims-customer.md), [eTIMS Notice](etims-notice.md)
- [Item Registration](../workflows/item-registration.md): items need the codes loaded here
