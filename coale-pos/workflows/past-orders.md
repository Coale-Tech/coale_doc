---
title: Past Orders
order: 90
---

The **Past Orders** panel lists submitted Sales Invoices (and unfinished drafts) for the active POS Profile. Cashiers use it to reprint a receipt, process a return, or reorder an earlier sale. Managers can see all orders across cashiers.

![Past Orders panel showing submitted invoices with filters](../images/past-orders-01-panel.png)

## Opening Past Orders

Click the **History (⏱)** icon in the header bar. The icon is only visible when the user has the `can_view_past_orders` permission. The panel opens as a full-screen dialog overlay.

---

## Filters

### Status chips

| Filter | What it shows |
|--------|--------------|
| **All** | Both draft (`docstatus = 0`) and submitted (`docstatus = 1`) invoices |
| **Draft** | Only draft invoices (`docstatus = 0`, includes pending orders) |
| **Paid** | Submitted invoices with `status = Paid` |
| **Unpaid** | Submitted invoices with `status = Unpaid` / `Overdue` |
| **Return** | Return invoices (`is_return = 1`) |

Click a chip to filter. The current chip highlights in blue. Setting a chip triggers a fresh API call.

### Date range

Two **date picker** inputs (**FROM** and **TO**) filter by `posting_date`. Both accept ISO dates in `YYYY-MM-DD` format; the Frappe `FormControl date` component handles the calendar picker. The range defaults to today.

To see historical orders: enter a past date in **FROM** and clear or set a future date in **TO**, then wait 300 ms for the debounce to fire or click a filter chip.

### Search

The search field (`placeholder: "Search by invoice, customer, item code / name / brand..."`) sends the query server-side after a 300 ms debounce. The backend (`coale_pos.api.past_orders.get_past_orders`) matches against:
- `Sales Invoice.name`
- `Sales Invoice.customer_name`
- `Sales Invoice Item.item_code`
- `Sales Invoice Item.item_name`
- `Sales Invoice Item.brand`

This means searching for an item name shows every invoice that contained that item.

---

## Columns

The orders table uses a CSS-grid layout (`grid-cols-[176px_minmax(120px,1fr)_116px_minmax(80px,0.8fr)_104px_96px_184px]`):

| Column | Source field | Notes |
|--------|-------------|-------|
| **Invoice** | `name` | Bold; click the row to open Order Summary |
| **Customer** | `customer_name` | "Walk-in" if no customer |
| **Date** | `posting_date` + `posting_time` | Formatted as `MMM D, HH:MM AM/PM` |
| **Sales Person** | `sales_person_name` or `custom_created_by_sales_person` or `custom_finalized_by` | `–` if not assigned |
| **Amount** | `grand_total` | Right-aligned, formatted with currency |
| **Status** | Computed by `orderStatusBadge` | Badge color: green = Paid, amber = Unpaid, grey = Draft, red = Return |
| **Actions** | — | Per-row buttons |

**Return badges** appear below the status badge:
- `Fully Returned` (red) when `fully_returned = 1`.
- `Partial Return` (amber) when `partially_returned = 1`.

---

## Row actions

### Draft orders

| Button | Action |
|--------|--------|
| **Finalize** | Opens the payment dialog to complete and submit the draft invoice |
| **Void** | Calls `coale_pos.api.order_api.void_order` after a `frappe.confirm` prompt |

### Submitted orders

| Button | Action |
|--------|--------|
| **Print** | Calls `printReceipt` or `printViaQzTray` depending on `custom_print_method` on the POS Profile |
| **Reorder** | Emits `reorder` — the parent (`Retail.vue`) clears the cart and loads the invoice items as new cart items at current prices |
| **Return** | Confirms then emits `return-order`; the parent enters return mode and links this invoice as the source |
| **Return Remaining** | Shown when `partially_returned = 1`; same flow as Return but pre-filters to unreturned quantities |

---

## Order Summary Modal

Clicking a row (not a button) opens `OrderSummaryModal.vue` which shows:
- Invoice header fields (customer, dates, status).
- Line items with quantities and amounts.
- Payment entries.
- eTIMS details (if signed).

![Order summary modal for a past invoice](../images/past-orders-02-order-detail.png)

---

## Paging

The panel fetches 50 records per page (`PAST_ORDERS_PAGE_SIZE = 50`). When a full page is returned, a **Load more** trigger fires on scroll to fetch the next 50 (`start` offset). The footer shows `Showing N of M loaded invoices+`.

---

## Permission model

`coale_pos.api.past_orders.get_past_orders` applies role-based scoping:

| Role | Which orders are returned |
|------|--------------------------|
| System Manager / POS Manager | All invoices across all profiles (subject to date/status/search filters) |
| POS Cashier | Invoices for their assigned POS Profile(s) only |
| POS Sales Person | Only their own invoices (`owner = frappe.session.user`) |

Calling the endpoint without `can_view_past_orders` raises "You do not have permission to view past orders".

---

## Background behaviour

- `loadOrders({ append: false })` is called on mount and when any filter changes.
- `loadOrders({ append: true })` is called for "Load more" pagination.
- Client-side filtering is disabled (`filteredOrders = computed(() => orders.value)`) because item-based server search would be lost if the client re-filtered by customer only.
- The **Return** action goes through `frappe.confirm` in `PastOrdersPanel.vue` and then emits `return-order`; `Retail.vue` handles the event by calling `posStore.startReturnFromInvoice(invoiceName)`.

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| "No orders found" | No invoices match the current date range / status / profile | Widen the date range or clear the status filter |
| "Failed to load past orders" toast | Server error or permission issue | Check bench logs; verify user has `Sales Invoice` read permission |
| Return button not shown | Invoice already fully returned, or user lacks `can_process_return` | Check return status badge; grant `can_process_return` if needed |
| Print fails for a past order | QZ Tray not running / print format missing | Check [Receipts and Printing](receipts-and-printing.md) |

---

## Related pages

- [Hold and Resume Orders](hold-and-resume-orders.md)
- [Returns and Exchanges](returns-and-exchanges.md)
- [Receipts and Printing](receipts-and-printing.md)
- [POS Role Permission](../reference/pos-role-permission.md)
