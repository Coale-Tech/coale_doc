---
title: Approvals
order: 260
---

The Approvals page at `/coale-pos/pos/approvals` is the manager's dashboard for reviewing and acting on three categories of POS requests that require authorisation before they can proceed: **returns**, **high-discount invoices**, and **offline sales with stock conflicts**.

## Who uses this

| Role | Access |
|---|---|
| POS Manager | Full access — view, approve, reject all categories. |
| System Manager | Full access. |
| POS Cashier | No access to the approvals page. Cashiers see a "pending approval" state in the POS after submitting a request. |

The `_profile_filter` helper in `approvals.py` scopes the list to POS Profiles the manager is assigned to. System Managers see all profiles.

## Navigating to the approvals page

In the POS nav rail click the **Approvals** icon (check-mark icon) or navigate directly to `/coale-pos/pos/approvals`.

![Approvals page](../images/approvals-01-approvals-page.png)

The page (`frontend/src/pages/pos/Approvals.vue`) has three tabs:

| Tab | Content |
|---|---|
| **Returns** | POS return invoices (`is_return = 1`) not yet processed. |
| **Discounts** | Draft invoices whose discount exceeds the threshold. |
| **Stock Conflicts** | Offline sales in the sync queue that would result in negative stock. |

The top Statistics panel shows the count in each category and a total pending figure.

## Returns

All POS returns require manager approval (`approvals.py`, `get_pending_approvals`, `approval_type = "return"`).

When a cashier processes a return in the POS, the return invoice is saved in draft (`docstatus = 0`). It appears in the **Returns** tab.

### Approve a return

1. Find the return in the **Returns** tab.
2. Click **Approve**.
3. The call goes to `coale_pos.api.approvals.approve_request(invoice_name, approval_type="return")`:
   - Marks the invoice as approved (`custom_approval_status = "Approved"`).
   - Submits the return invoice.
   - Logs the approval via `log_approval_activity`.
4. The return is posted and the original invoice's paid amounts are adjusted.

### Reject a return

Click **Reject**. The call goes to `reject_request(invoice_name, ...)`:
- Sets `custom_approval_status = "Rejected"`.
- Saves the invoice with the rejection note.
- Notifies the cashier via realtime.

## High-discount invoices

An invoice requires approval when its discount exceeds `DISCOUNT_APPROVAL_THRESHOLD = 5.0` percent (defined in `approvals.py`).

The percentage is calculated by `calculate_discount_percentage(invoice)`:

```python
discount_pct = (additional_discount_amount / net_total) * 100  # line-level
# OR
additional_discount_percentage (header-level field)
```

The higher of the two values is used.

Approving a high-discount invoice follows the same `approve_request` path as a return. Rejecting it notifies the cashier who can then adjust the discount.

## Offline stock conflicts

When the cashier was offline and sold an item, the sale is queued in the browser's IndexedDB. On reconnection `offline_sync.py` tries to sync the sale. If the sale would drive any item's stock negative and the POS Profile does not allow negative stock, the sale lands in the **Stock Conflicts** tab.

The `get_pending_approvals(approval_type="negative_stock")` call queries `Offline Sync Log` entries with `status = "Needs Approval"`.

### Approve an offline stock conflict

A manager who has verified that the physical stock exists clicks **Approve**:

1. `coale_pos.api.offline_sync.approve_offline_sale_with_negative_stock(offline_id, sale_data, approver_notes)` is called.
2. The sale is re-submitted, allowing ERPNext to post the stock entry with negative quantities (subject to the `Allow Negative Stock` setting in Stock Settings).
3. The `Offline Sync Log` entry moves to status **Synced**; `approved_by` and `approved_at` are stamped.

### Reject a stock conflict

Click **Reject**. The `Offline Sync Log` entry is moved to **Failed**. The sale is not posted.

## Checking approval history

Click **History** on any approval item to call `get_approval_history(invoice_name)`, which returns the Activity Log comments for that invoice, showing who approved/rejected and when.

## Getting statistics

The **Statistics** panel calls `get_approval_stats(pos_profile)`:

- Total pending count.
- Breakdown by type (returns / discounts / stock conflicts).
- Average response time (hours) for the session period.

## Workflow actions (ERPNext Workflow integration)

If a Frappe Workflow is attached to the Sales Invoice doctype (with states like "Pending Approval" → "Approved"), the **Approve** and **Reject** buttons call `trigger_workflow_action(invoice_name, action)` which calls `frappe.client.workflow_action`. If no workflow is attached, the API sets the `custom_approval_status` field directly.

## Common issues

| Issue | Cause | Fix |
|---|---|---|
| Manager sees no items in any tab | The manager's user is not in the POS Profile's **Applicable User** list. | Add the user or give them **System Manager** role. |
| Return appears under Discounts | The return has a large negative discount percentage. | This is by design: the discount calculation applies to return invoices too. |
| Stock conflict always reappears after approval | The `Allow Negative Stock` setting in ERPNext **Stock Settings** is disabled. | Enable it, or adjust the stock before approving. |
