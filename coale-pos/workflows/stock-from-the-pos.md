---
title: Stock Adjustments from the POS
order: 240
---

Cashiers and store managers can record stock movements without leaving the POS by navigating to `/coale-pos/pos/stock`. The page creates ERPNext **Material Transfer** or **Material Receipt** entries directly from the POS. It supports the standard approval workflow when one is attached to the Stock Entry doctype.

## Who can use this

| Role | What they can do |
|---|---|
| POS Cashier | Create and view stock entries for their profile's company. |
| POS Manager | Create, view, and approve/submit entries; bypass approval if no workflow is attached. |
| System Manager | Full access. |

The API (`coale_pos.api.stock_entry`) gates every call with `require_pos_access(pos_profile)`.

## Stock page layout

Navigate to `/coale-pos/pos/stock`.

![Stock entry page](../images/stock-from-the-pos-01-stock-page.png)

The page (`frontend/src/pages/pos/StockEntry.vue`) shows:

- A **Type** filter (All / Material Transfer / Material Receipt).
- A list of recent stock entries with columns: Entry name, Type, Warehouses, Items, Date, Status, and available Actions.
- A **New Stock Entry** button that opens the `StockEntryDialog` component.

## Creating a stock entry

### 1. Click **New Stock Entry**

`StockEntryDialog` (`frontend/src/components/pos/StockEntryDialog.vue`) opens. It fetches defaults from `coale_pos.api.stock_entry.get_stock_entry_form_data`:

```python
{
    "purpose": "Material Transfer",  # default
    "source_warehouses": [...],      # warehouses in the company
    "target_warehouses": [...],
    "default_source": profile.custom_source_warehouse,
    "default_target": profile.warehouse
}
```

### 2. Select purpose

| Purpose | What it creates |
|---|---|
| **Material Transfer** | Moves stock from one warehouse to another (e.g. backroom to front store). `from_warehouse` and `to_warehouse` are both required. |
| **Material Receipt** | Records goods received without a purchase order (e.g. a supplier hand-delivery). Only `to_warehouse` is required. |

The constant `PURPOSES = ("Material Transfer", "Material Receipt")` in `stock_entry.py` limits the available types to prevent cashiers from posting production or manufacturing entries.

### 3. Add items

The `search_stock_items` endpoint (`stock_entry.py`) returns items matching a search string, with the on-hand quantity in the selected source warehouse:

```sql
SELECT item_code, item_name, stock_uom, actual_qty (from tabBin)
WHERE (item_code LIKE %s OR item_name LIKE %s OR barcode LIKE %s)
  AND item.disabled = 0
LIMIT 20
```

Enter the quantity for each item.

### 4. Save

`create_stock_entry` (`stock_entry.py`) is called with `submit=0` (draft). The function:

1. Validates the purpose is in `PURPOSES`.
2. Resolves the warehouse references (leaf warehouse when a group warehouse is given).
3. Creates a `Stock Entry` document with the `purpose`, `from_warehouse`, `to_warehouse`, and item rows.
4. Calls `doc.insert()`.
5. Calls `_start_submit(doc, pos_profile)`:
   - If the Stock Entry doctype has a **Workflow** attached, applies the first available workflow action (e.g. "Submit for Approval") rather than submitting directly.
   - If no workflow exists, calls `doc.submit()` immediately and the entry is posted.

### 5. Track status and actions

The status column in the list shows the workflow state (`doc.workflow_state`) or "Draft"/"Submitted" depending on `docstatus`. Available actions returned by `_actions(doc)` are shown as buttons:

| Action | Condition |
|---|---|
| Submit | `docstatus = 0`, user has submit permission, no workflow |
| Workflow actions | From the attached workflow (Approve, Reject, Issue, …) |

Click an action button to call `apply_stock_entry_action(name, action, pos_profile)` which runs `frappe.client.workflow_action` or `doc.submit()`.

## Viewing existing entries

`get_stock_entries(pos_profile, purpose, limit, start)` fetches all Material Transfer and Material Receipt entries for the POS Profile's company, newest first. Each row includes a `route` (from_warehouse → to_warehouse) and a summarised `items` list.

## Verification

After creating an entry:

- **Desk → Stock Entry → <name>**: the entry is visible with the correct warehouses, items, and status.
- **Desk → Stock Ledger Entry**: if submitted, stock ledger rows exist for each item.
- For Material Transfer: the source warehouse `actual_qty` decreased and the target increased.

## Known issue

> **Known issue:** The `get_stock_entry_form_data` function returns both source and target warehouse lists using all warehouses in the company. It does not filter to the POS Profile's assigned warehouse or its children. Users see all warehouses regardless of their store assignment.
