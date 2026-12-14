---
title: API reference
order: 10
---

The Petty Cash page talks to whitelisted methods in `petty_cash.api`. Call them as `/api/method/petty_cash.api.<name>`. All follow the caller's permissions. The methods that change data accept POST only.

| Method | Verb | Purpose |
|---|---|---|
| `get_petty_cash_dashboard` | any | Balance, imprest, trigger, today's totals, templates, recent transactions for a float |
| `get_petty_cash_transactions` | any | GL rows of the petty cash account with date and type filters, limit 500 by default |
| `create_expense` | POST | Submit a Cash Entry from a template |
| `replenish_petty_cash` | POST | Submit a Bank Entry up to the imprest level |
| `get_petty_cash_settings` | any | Read a float and its templates |
| `save_petty_cash_settings` | POST | Create or update a float, replacing its templates |
| `get_supplier_details` | any | Payable account and outstanding invoices for a supplier |
| `get_purchase_invoice_details` | any | Items, taxes and payments of one Purchase Invoice |
| `get_recent_journal_entries` | any | Journal Entries touching the float's account |
| `get_recent_payment_entries` | any | Payment Entries to or from the float's account |
| `get_replenishment_requests` | any | Bank Entries debiting the float's account |
| `create_journal_entry` | POST | Submit a custom Journal Entry |
| `create_replenishment_request` | POST | Save a draft Bank Entry |
| `pay_supplier_with_references` | POST | Submit a Payment Entry with allocations |
| `item_picker.search_items` | any | One page of items with stock per warehouse (Add Multiple Items) |
| `customer_statement.get_statement` | any | The statement data (Customer Statement) |

`has_app_permission` is not whitelisted. It controls the apps-screen tile.

Main arguments (all take `petty_cash_float`, the float's name, unless noted):

| Method | Other arguments |
|---|---|
| `create_expense` | `template_name`, `amount`, `posting_date`, `description`, `receipt_reference`, `cost_center` |
| `replenish_petty_cash` | `amount`, `bank_account`, `posting_date`, `reference_no` |
| `get_petty_cash_transactions` | `from_date`, `to_date`, `transaction_type`, `limit` (500) |
| `pay_supplier_with_references` | `supplier`, `amount`, `mode_of_payment`, `posting_date`, `reference_no`, `reference_date`, `remarks`, `references` |
| `create_journal_entry` | `data` (voucher type, dates, title, `accounts` rows) |
| `create_replenishment_request` | `data` (`requested_amount`, `posting_date`, `reason`) |
| `save_petty_cash_settings` | `settings` (JSON), optional float name |

## Example

```bash
curl -X POST "$SITE/api/method/petty_cash.api.create_replenishment_request" \
  -H "Authorization: token $KEY:$SECRET" \
  -d 'petty_cash_float=<cost centre>' \
  -d 'data={"requested_amount": 1200, "reason": "Weekly top-up"}'
```
