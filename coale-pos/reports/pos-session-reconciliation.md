---
title: POS Session Reconciliation
order: 60
---

The **POS Session Reconciliation** report provides one row per submitted POS Closing Entry, showing the expected cash, the actual cash counted, and the variance. It is the primary tool for detecting and investigating till shortages or overages.

## Who uses it

- Finance teams auditing cash-handling and end-of-shift procedures.
- Store managers reviewing cashier accuracy.
- Auditors investigating variance trends.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **From Date** | Date | ✓ | Start of the period (`pce.posting_date >= from_date`). |
| **To Date** | Date | ✓ | End of the period (`pce.posting_date <= to_date`). |
| **Company** | Link → Company | — | Limits to one legal entity. |
| **POS Profile** | Link → POS Profile | — | Limits to sessions on one terminal. |
| **User** | Link → User | — | Filters to sessions run by a specific cashier. |
| **Show Variance Only** | Check | — | When checked, excludes sessions with `cash_variance = 0` (`ABS(IFNULL(pce.custom_total_cash_variance, 0)) > 0`). |

Only submitted Closing Entries (`pce.docstatus = 1`) are included.

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Session** | `closing_entry` | Link → POS Closing Entry | Name of the POS Closing Entry document. |
| **Opening Entry** | `pos_opening_entry` | Link → POS Opening Entry | The Opening Entry this session closed. |
| **Date** | `posting_date` | Date | Date the Closing Entry was posted. |
| **Cashier** | `user` | Link → User | User who ran the session. |
| **POS Profile** | `pos_profile` | Link → POS Profile | The terminal the session ran on. |
| **Duration (hrs)** | `session_duration` | Float (1 dp) | `time_diff_in_hours(period_end_date, period_start_date)`. Computed from the Opening Entry's period dates. |
| **Invoice Count** | `invoice_count` | Int | Subquery: count of submitted Sales Invoices where `custom_pos_opening_entry = pce.pos_opening_entry`. |
| **Total Sales** | `grand_total` | Currency | `pce.grand_total` — the consolidated net total on the Closing Entry. |
| **Expected Cash** | `expected_cash` | Currency | `pce.custom_expected_cash_amount` — the system's computed expected cash in the drawer (opening float + cash receipts). |
| **Actual Cash** | `actual_cash` | Currency | `pce.custom_physical_cash_total` — the amount the cashier physically counted at close. |
| **Cash Variance** | `cash_variance` | Currency | `pce.custom_total_cash_variance` = Actual Cash − Expected Cash. Positive = overage; negative = shortage. |
| **Variance Notes** | `variance_notes` | Data | `pce.custom_cash_variance_notes` — notes entered by the cashier when discrepancies were present. |

Only submitted Closing Entries (`pce.docstatus = 1`) are included.

## How numbers are calculated

The report uses a single SQL query from `tabPOS Closing Entry` with a subquery for `invoice_count`. Expected Cash, Actual Cash, Cash Variance, and Variance Notes are read from **custom fields** that Coale POS adds to the standard `POS Closing Entry` DocType.

These fields are computed automatically in the `validate_pos_closing` hook (called on every save and submit of a POS Closing Entry, whether submitted from the Coale POS dialog or from the ERPNext Desk). The hook reads each row of `payment_reconciliation` and sums the `expected_amount` and `closing_amount` of any row whose Mode of Payment `type` is `"Cash"`:

- `custom_expected_cash_amount` = sum of `expected_amount` for Cash-type rows.
- `custom_physical_cash_total` = sum of `closing_amount` for Cash-type rows.
- `custom_total_cash_variance` = `custom_physical_cash_total − custom_expected_cash_amount`.

Sessions closed from Desk without an explicit physical count will have `custom_physical_cash_total = 0` (the Desk form does not prompt for a cash count), resulting in a negative variance equal to the expected cash amount.

Session duration is computed in Python after the query using `frappe.utils.time_diff_in_hours`.

## Chart

A bar chart of **Cash Variance** per session (up to 30 most recent sessions, sorted chronologically). Green bars represent overages (positive variance); red bars represent shortages (negative variance).

## Report summary (KPI cards)

| Card | Value |
|---|---|
| Total Sessions | Count of closing entries in range |
| Total Invoices | Sum of `invoice_count` |
| Total Sales | Sum of `grand_total` (green) |
| Sessions with Variance | Count where `cash_variance ≠ 0` (orange/green) |
| Net Variance | Sum of `cash_variance` (red if negative) |
| Overage (+) | Sum of positive variances (blue) |
| Shortage (-) | Sum of absolute values of negative variances (red) |
| Avg Session (hrs) | `sum(session_duration) / total_sessions` |

## Screenshot

![POS Session Reconciliation](../images/pos-session-reconciliation-01-report.png)

The screenshot shows 3 sessions, 16 invoices, Total Sales KES 18,500. Cash variance bars are green for overages and red for shortages. Sessions closed from the Desk without entering a physical cash count show `custom_physical_cash_total = 0`, giving a negative variance equal to the expected cash amount.

## Export and scheduling

Use **Actions → Export** (Excel/CSV). Schedule via **Auto Email Report**.
