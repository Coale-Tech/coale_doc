---
title: Closing a Session
order: 230
---

Closing a session tallies all invoices created during the shift, compares the system's expected payment totals against the amounts the cashier physically counted, records any discrepancy, and produces a submitted `POS Closing Entry` that accounting can reconcile.

## Prerequisites

- An active session exists (a submitted `POS Opening Entry` in status **Open**).
- The cashier holds the `can_close_session` capability on their [POS Role Permission](../reference/pos-role-permission.md). Baseline **POS Cashier** cannot close without this capability; **POS Manager** and **System Manager** always can.
- If **Require Secret Key for Session Close** is enabled in [Coale POS Settings](../reference/coale-pos-settings.md), the cashier must authenticate first.

## Closing from the cashier UI

### 1. Open the closing dialog

In the POS nav rail click the **Close Session** icon (door icon). The `SessionClosingDialog` (`frontend/src/components/SessionClosingDialog.vue`) opens.

The dialog first calls:

1. `coale_pos.api.session_management.check_existing_closing_entry` — detects a duplicate draft entry from a previous failed attempt.
2. `coale_pos.api.session_management.get_variance_threshold` — reads the acceptable cash-variance percentage from the POS Profile (default 5 %).
3. `sessionStore.prepareClosingData()` → `coale_pos.api.session_management.get_closing_entry_data` — fetches session figures.

### 2. Review the summary cards

The top row shows four summary figures calculated by `get_session_figures()` (`session_management.py`):

| Card | Source |
|---|---|
| **Total Invoices** | Count of submitted Sales Invoices where `custom_pos_opening_entry = <opening_entry>` |
| **Gross Sales** | Sum of `grand_total` for non-return invoices |
| **Returns** | Sum of `ABS(grand_total)` for return invoices |
| **Net Sales** | Gross Sales − Returns |

### 3. Fill in the physical closing amounts

The **Payment Reconciliation** table has one row per payment method on the POS Profile:

| Column | Meaning |
|---|---|
| **Payment Method** | Mode of payment (Cash, Card, M-Pesa, …) |
| **Opening Amount** | Float entered when the session was opened |
| **Expected Amount** | Opening + all receipts via that mode during the session |
| **Closing Amount** | What you physically counted — **edit this field** |
| **Difference** | Closing Amount − Expected Amount |

Rows where `|difference| ≥ 0.01` are highlighted orange. Rows where the difference exceeds the variance threshold are highlighted red.

If **any** row has a discrepancy the **Notes** field becomes mandatory (the `canSubmit` computed property returns `false` without notes).

### 4. Click **Close Session**

The dialog calls `coale_pos.api.session_management.create_pos_closing_entry`:

**Back-end flow** (`session_management.py`, `create_pos_closing_entry`):

1. `require_pos_access(session=pos_opening_entry)` — verifies the caller owns this session.
2. `check_permission("can_close_session")` — enforces the role capability gate.
3. Re-reads the Opening Entry; aborts if it is already in status **Closed**.
4. If the Opening Entry is still a draft (`docstatus = 0`) it is auto-submitted first.
5. Deletes any orphaned draft Closing Entries from prior failed attempts.
6. Calls ERPNext's `make_closing_entry_from_opening(opening_doc)` to build the Closing Entry with all linked invoices in the `pos_transactions` child table.
7. **Overrides** the totals with the session-scoped figures from `get_session_figures()` so that invoices linked via `custom_pos_opening_entry` are included even if they lack the `is_created_using_pos` flag.
8. Sets `closing_amount` and `difference` on each payment reconciliation row from the amounts you entered.
9. Calls `closing_entry.insert()`.
10. If `auto_submit = 1` (no discrepancies): calls `closing_entry.submit()` and clears the Redis session cache. Returns status `"Submitted"`.
11. If `auto_submit = 0` (discrepancies present): saves as draft for supervisor review. Returns status `"Draft"`.
12. The `on_pos_closing_submit` handler calls `_create_variance_journal_entry()` when any `difference ≠ 0`, posting a Journal Entry that debits/credits the variance against a configurable account.

### 5. Confirmation

- No discrepancies: alert "Session closed and submitted" (green); the POS navigates back to `/coale-pos/pos/select-profile`.
- Discrepancies: alert "Session saved as Draft (review required)" (orange); a manager must open the Desk entry and submit it manually.

## Closing from the ERPNext Desk

Supervisors who need to close a session without the cashier UI:

1. Go to **Desk → POS Closing Entry → New**.
2. Link the **POS Opening Entry**.
3. Fill the **Payment Reconciliation** child table.
4. Save and **Submit**.

Alternatively, open an existing draft Closing Entry (created by the cashier dialog when discrepancies were found) and submit it after reviewing.

![POS Closing Entry list](../images/closing-a-session-01-pos-closing-list.png)

![POS Closing Entry form](../images/closing-a-session-02-pos-closing-form.png)

The `validate_pos_closing` doc event (`session_management.py`) checks that the closing user matches the opening user. The `on_pos_closing_submit` handler consolidates totals and, if any variance exists, calls `_create_variance_journal_entry`.

## What is consolidated

When the Closing Entry is submitted:

- The `POS Opening Entry` status becomes **Closed**.
- `custom_has_variance` is set to `1` on the Opening Entry if a variance journal exists.
- A Journal Entry (if variance) is created debiting/crediting the relevant payment accounts and a "POS Variance" account; `closing_entry.custom_has_variance` and `closing_entry.db_set('custom_has_variance', 1)` record this linkage.
- ERPNext's internal General Ledger entries for the invoices were already posted when each invoice was submitted; closing does **not** re-post them.

## Cancelling a Closing Entry

The `on_pos_closing_cancel` handler (`session_management.py`):

1. Finds the Opening Entry linked to the cancelled Closing Entry.
2. Sets the Opening Entry status back to **Open**.
3. Logs `"POS Session reopened: <opening_entry>"`.

This lets a supervisor cancel a mistaken close and continue the session.

## Verification

After closing:

- **Desk → POS Opening Entry → <entry>**: status is **Closed**.
- **Desk → POS Closing Entry → <entry>**: status is **Submitted** (or **Saved** if draft).
- **Desk → Journal Entry**: a variance journal exists if any `difference ≠ 0`.
- **Reports → [POS Session Reconciliation](../reports/pos-session-reconciliation.md)**: the session appears with its variance figures.

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `You can only close your own POS sessions` | A user tried to close another cashier's session from the Desk. | Only the session owner or a System Manager may close via the `create_pos_closing_entry` API; Desk submit respects this via `validate_pos_closing`. |
| `Session has already been closed` | The Opening Entry is no longer in status **Open** when the API is called (race condition if two tabs try to close simultaneously). | Refresh and check the Desk; the entry is already closed. |
| `Please provide notes explaining the discrepancy` | Notes are required when any payment method shows a difference. | Fill in the **Notes** field before clicking **Close Session**. |
| Duplicate entry warning | A draft Closing Entry exists from a previous failed attempt. | The dialog offers to submit or discard the existing draft. |
