---
title: Testing
order: 60
---

# Testing

The app ships Frappe unit tests in two places. This page lists them, explains what each covers, and warns you about the one module that calls live KRA endpoints.

> **Unverified:** the suite was not run during this documentation pass. The test site's only active TIS device is in Production, and running tests is out of scope for documentation.

## Test modules

| File | Main class | Tests | Mocks KRA | Covers |
|---|---|---|---|---|
| `tests/test_etims_branch_user.py` | `TestBranchUserGuards` (FrappeTestCase) | 5 | patched | Branch-user guards |
| `tests/test_etims_bulk_operations.py` | `TestBulkUpdateAndRegister` (FrappeTestCase) | 3 | patched | `bulk_operations.py`: bulk item update and register |
| `tests/test_etims_custom_methods.py` | `TestItemCustomMethods` (FrappeTestCase) | 27 | patched | `custom_methods/item.py` and related helpers |
| `tests/test_etims_expense_compliance.py` | `TestEtimsExpenseCompliance` (FrappeTestCase) | 18 | no KRA use | Expense / purchase compliance rules |
| `tests/test_etims_pos_receipt_format.py` | `TestPosReceiptVatGating` (unittest.TestCase) | 9 | no KRA use | POS receipt VAT gating |
| `tests/test_etims_qr_code.py` | `TestCreateQrCode` (unittest.TestCase) | 6 | patched | QR code creation |
| `tests/test_etims_utils.py` | `TestETIMSDatetimeUtils` (FrappeTestCase) and others | 31 | patched (`requests` / `KRAClient`) | `utils/etims_utils.py` date helpers and API wrappers |
| `tests/test_etims_vat_obligation.py` | `TestEnforceVatObligation` (FrappeTestCase) | 9 | patched | VAT-obligation enforcement |
| `tests/test_etims_wait_before_print.py` | `TestEtimsWaitSettings` (FrappeTestCase) | 6 | patched | Wait-before-print settings |
| `kenya_etims_compliance/test_etims_api.py` | `TestETimsAPI` (FrappeTestCase) | 29 | **no** | `eTIMS.handle_api_response` plus real endpoint wrappers |

Test counts are the number of `def test_` functions in each file. "Patched" means the file uses `unittest.mock.patch`.

The DocType folders also contain 33 `test_<doctype>.py` files. Only two have test functions: `etims_purchase_order_tracking` and `etims_settings`. The rest are the empty stubs that Frappe generates.

## Live KRA calls in `test_etims_api.py`

The first part of `TestETimsAPI` tests `eTIMS.handle_api_response` with fixed response dicts, so it is safe. The later tests call real functions with no mocks, for example:

- `searchItemReq()`, `selectItemReq("TEST_ITEM_CODE")`
- `searchStockMoveReq()`
- `searchSalesTrnsReq()`, `selectSalesTrnsInfoReq("12345")`
- `searchPurchaseTrnsReq()`, `selectPurchaseTrnsInfoReq("12345")`
- `eTIMS.stockReleaseNoSaveReq(12345, 0, "11")`, `sync_stock_release_number(12345, 0, "11")`
- `search_stock_release_no()`, `get_stock_release_list()`, `get_org_user_info()`

These go through `KRAClient` to whatever TIS Device Initialization is active on the test site.

> **Warning:** never run `test_etims_api.py` on a site whose active device is in Production mode. The stock-release tests send write requests to KRA. Use a site with a sandbox device, or skip the module. This warning comes from reading the code, not from running it.

## Running the tests

Enable tests on the site once, then run by app, by module, or by DocType:

```bash
bench --site <test-site> set-config allow_tests true
bench --site <test-site> run-tests --app kenya_etims_compliance
bench --site <test-site> run-tests --module kenya_etims_compliance.tests.test_etims_utils
bench --site <test-site> run-tests --doctype "eTIMS Settings"
```

Use a dedicated test site. FrappeTestCase rolls back database changes after each test, but the live API tests can still change state on the KRA side.

## Writing new tests

- Put new tests in `tests/test_etims_<area>.py` and subclass `FrappeTestCase`.
- Patch `kenya_etims_compliance.utils.kra_client.KRAClient.post` (or the module-level import you call) so no test reaches KRA. `tests/test_etims_utils.py` and `tests/test_etims_custom_methods.py` show the pattern.
- To test error handling, feed response dicts with KRA `resultCd` values from `utils/error_codes.py` to `eTIMS.handle_api_response`. See [Error codes](../administration/error-codes.md).

## Related pages

- [KRA client](kra-client.md)
- [Extending](extending.md)
- [Sandbox and production](../getting-started/sandbox-and-production.md)
