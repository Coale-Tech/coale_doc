---
title: Store and Customer Credit
order: 140
---

Coale POS has two mechanisms for applying credit at checkout: **Store Credit** (a POS-specific stored-value record issued during returns or by managers) and **Customer Overpayment Credit** (unallocated advance payments already in ERPNext's accounts module). Both appear in the payment dialog and allow the customer to pay with a credit balance instead of tendering cash.

## Store Credit vs. Customer Overpayment Credit

| | Store Credit | Customer Overpayment |
|---|---|---|
| DocType | `Store Credit` | ERPNext `Payment Entry` |
| Source | Return transactions, manual issuance | Payment Entries with `unallocated_amount > 0` |
| Identifier | 8-char code (e.g. `DOCSCRED1`) | Customer name (all unallocated PEs aggregated) |
| Transaction history | No child table | In the Payment Entry references |
| Expiry | Optional date | None (GL balance) |
| Application | `StoreCreditInput` component | `OverpaymentCredit` component |
| API | `store_credit.py` | `customer_credit.py` |

---

## Part A: Store Credit

### Issuing store credit (manager)

Store credit is typically issued when a customer returns an item and chooses credit over a cash refund. It can also be created manually by a manager.

**From Desk**: Navigate to **Coale POS > Store Credit > New**.

**Via API**: `coale_pos.api.store_credit.issue_store_credit(amount, customer, invoice_name, expiry_months)` is called by the POS return flow.

![Store Credit SC-2026-00001 issued to Wanjiku General Store for KES 750](../images/store-and-customer-credit-01-store-credit-form.png)

The sandbox record `SC-2026-00001` was created with:

| Field | Value |
|---|---|
| Credit Code | DOCSCRED1 |
| Customer | Wanjiku General Store |
| Balance | KES 750.00 |
| Original Amount | KES 750.00 |
| Issue Date | 2026-10-30 |
| Expiry Date | 2027-10-30 |
| Status | Active |

#### What the server does (`issue_store_credit`)

1. Validates `Store Credit` create permission.
2. Calls `_generate_credit_code()` — generates an 8-character uppercase alphanumeric code via `secrets.choice`, checks for uniqueness in a loop.
3. Sets `balance = original_amount = amount`.
4. Sets `expiry_date = add_months(nowdate(), expiry_months)`. Default 12 months.
5. Inserts the document.

### Redeeming store credit at checkout

1. Customer presents their credit code at the counter.
2. In the payment dialog, the cashier expands **Store Credit**, enters the code in `StoreCreditInput`, and clicks **Look Up**.

The `StoreCreditInput` component calls `coale_pos.api.store_credit.get_credit_balance(code)`:

- Looks up the `Store Credit` record by `code` (case-insensitive in input, stored uppercase).
- If `expiry_date < today`: marks `status = "Expired"` and returns an error.
- If `status != "Active"`: returns an error with the status.
- Returns `{ success: true, credit: { code, balance, customer, status, ... } }`.

The component sets `appliedAmount = min(credit.balance, amountDue)`.

#### Redemption API: `redeem_store_credit(code, amount, invoice_name)`

1. Validates `Store Credit` write permission.
2. Issues a raw SQL `SELECT balance FROM tabStore Credit WHERE name=%s FOR UPDATE` to lock the row. This prevents two concurrent redemptions from racing on the same credit balance.
3. Rejects if `amount > balance`.
4. Updates `balance` and `status` with `frappe.db.set_value` (no child table — unlike Gift Card).
5. Sets `status = "Fully Redeemed"` when `balance == 0`.

### Worked example

Cart total: KES 1,200.00. Customer has Store Credit `DOCSCRED1` with balance KES 750.00.

`appliedAmount = min(750, 1200) = 750.00`.

After redemption:
- `Store Credit.balance` = KES 750.00 − KES 750.00 = **KES 0.00**
- `Store Credit.status` = **Fully Redeemed**
- Remaining balance to collect from customer: KES 450.00 (via cash, M-PESA, etc.)

---

## Part B: Customer Overpayment Credit

When a customer has made an advance payment or overpaid a previous invoice, ERPNext records an unallocated amount in `Payment Entry`. Coale POS can apply this credit directly at checkout using the `OverpaymentCredit` component.

### How it works

The `OverpaymentCredit` component is shown in the payment dialog when a customer is selected. On load, it calls `coale_pos.api.customer_credit.get_customer_overpayment(customer, company)`:

1. Gates on `Customer` read permission.
2. Calls `erpnext.accounts.utils.get_balance_on(party_type="Customer", party=customer, company=company)` to get the GL balance.
3. `customer_credit = max(0, -gl_balance)` — a negative GL balance means the customer has credit.
4. Also fetches all `Payment Entry` rows where `party = customer`, `payment_type = "Receive"`, `docstatus = 1`, and `unallocated_amount > 0`, ordered by posting date.

If `customer_credit > 0`, the component offers the cashier the option to apply it.

### Applying the overpayment

`apply_overpayment_to_invoice(customer, invoice_name, amount, payment_entries)`:

1. Gates on `can_process_payment` POS Role Permission.
2. Validates `amount > 0` and `invoice.customer == customer`.
3. Caps `amount` at `invoice.outstanding_amount`.
4. Fetches unallocated Payment Entries in FIFO order (oldest first). If specific PE names are passed, uses those.
5. Iterates PEs, appending a `references` row to each PE doc for the target invoice, saving with `ignore_permissions=True`.
6. Returns the applied amount, remaining overpayment, and the updated invoice outstanding.

### Worked example

Customer **Wanjiku General Store** has two unallocated Payment Entries:

| PE | Posting Date | Unallocated |
|---|---|---|
| PE-2026-00010 | 2026-10-01 | KES 400.00 |
| PE-2026-00015 | 2026-10-15 | KES 300.00 |

Total available credit: KES 700.00.

Cart invoice total: KES 500.00.

`apply_overpayment_to_invoice(customer, "ACC-SINV-2026-00050", 500)`:

- Takes KES 400.00 from PE-2026-00010 (fully consumed; `unallocated_amount` becomes 0).
- Takes KES 100.00 from PE-2026-00015 (partially consumed; `unallocated_amount` becomes KES 200.00).
- Invoice outstanding becomes KES 0.00.
- Remaining overpayment in GL: KES 200.00.

---

## Errors and fixes

| Error | Cause | Fix |
|---|---|---|
| `Store credit not found` | Code doesn't match any record. | Check the code (uppercase, 8 characters). |
| `Store credit has expired` | Today > `expiry_date`. | Extend expiry in Desk or issue a new credit. |
| `Insufficient balance. Available: N` | Redemption amount > balance. | Reduce the amount or add cash for the remainder. |
| `No unallocated overpayments found` | No qualifying Payment Entries. | Verify the customer and company; check PE `docstatus = 1` and `unallocated_amount > 0`. |
| `Insufficient overpayment balance. Available: N` | Sum of unallocated PEs < requested amount. | Apply a smaller amount. |
| `Customer mismatch` | Invoice customer ≠ overpayment customer. | Ensure the correct customer is selected on the invoice. |
| `Invoice is already fully paid` | `outstanding_amount <= 0`. | No action needed; the invoice is paid. |
| `Permission denied` (apply) | Missing `can_process_payment`. | POS Manager grants the permission in POS Role Permission. |
