---
title: Milk Settlement
order: 120
---

The payment calculation for a period: it totals each supplier's accepted litres and amount, adds deductions and advance recoveries, applies withholding tax and shows the net payable.

**Module:** Settlements and Compliance. **Kind:** submittable.

![Milk Settlement list](../images/milk-settlement-01-list.png)

![Posted Milk Settlement](../images/milk-settlement-04-submitted-form.png)

![Paid Milk Settlement with Payment Entry](../images/milk-settlement-07-paid-form.png)

## Naming

Naming series (`naming_series` field, hidden), default `MST-.YYYY.-.####`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Data |  | MST-.YYYY.-.#### |  | Hidden. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Settlement From** | `settlement_from` | Date | v |  |  | List view. |
| **Settlement To** | `settlement_to` | Date | v |  |  | List view. |
| **Collection Center** | `collection_center` | Link |  |  | -> Collection Center |  |
| **Milk Route** | `milk_route` | Link |  |  | -> Milk Route |  |
| **Pricing Plan** | `pricing_plan` | Link | v |  | -> Milk Pricing Plan |  |
| **Payment Entry** | `payment_entry` | Link |  |  | -> Payment Entry | Editable after submit. |
| **Currency** | `currency` | Link |  |  | -> Currency | Read-only. |

### Settlement Lines

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Settlement Lines** | `settlement_lines` | Table |  |  | -> Milk Settlement Line |  |

### Deductions

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Deduction Details** | `deduction_details` | Table |  |  | -> Settlement Deduction Detail |  |

### Totals

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Supplier Count** | `supplier_count` | Int |  |  |  | Read-only. |
| **Total Quantity (Litres)** | `total_quantity_litres` | Float |  |  |  | Read-only. |
| **Gross Amount** | `gross_amount` | Currency |  |  |  | Read-only. |
| **Total Deductions** | `total_deductions` | Currency |  |  |  | Read-only. |
| **Total Withholding Tax** | `total_withholding_tax` | Currency |  |  |  | Read-only. |
| **Net Payable** | `net_payable` | Currency |  |  |  | Read-only. |
| **Status** | `status` | Select |  | Draft | Draft, Validated, Approved, Posted, Paid, On Hold, Cancelled | Read-only. |
| **Remarks** | `remarks` | Small Text |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> Milk Settlement | Read-only. |

## Child table: Milk Settlement Line

Rows of the `settlement_lines` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Supplier Profile** | `supplier_profile` | Link | v |  | -> Milk Supplier Profile | List view. |
| **Supplier** | `supplier` | Link |  |  | -> Supplier | Read-only. List view. |
| **Supplier Name** | `supplier_name` | Data |  |  |  | Read-only. List view. |
| **Pricing Plan** | `pricing_plan` | Link |  |  | -> Milk Pricing Plan | Read-only. |
| **Collection Count** | `collection_count` | Int |  |  |  |  |
| **Quantity (Litres)** | `quantity_litres` | Float | v |  |  | List view. |
| **Average Rate** | `avg_rate` | Currency |  |  |  | Read-only. |
| **Gross Amount** | `gross_amount` | Currency |  |  |  | Read-only. List view. |
| **Deduction Amount** | `deduction_amount` | Currency |  |  |  | Read-only. List view. |
| **WHT Rate (%)** | `withholding_tax_rate` | Percent |  |  |  | Read-only. |
| **WHT Amount** | `withholding_tax_amount` | Currency |  |  |  | Read-only. List view. |
| **Purchase Invoice** | `purchase_invoice` | Link |  |  | -> Purchase Invoice | Read-only. |
| **Net Amount** | `net_amount` | Currency |  |  |  | Read-only. List view. |

## Child table: Settlement Deduction Detail

Rows of the `deduction_details` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Supplier Profile** | `supplier_profile` | Link | v |  | -> Milk Supplier Profile | List view. |
| **Supplier** | `supplier` | Link |  |  | -> Supplier | Read-only. List view. |
| **Deduction Type** | `deduction_type` | Select | v |  | Advance, Transport, Feeds, Loan Recovery, Other | List view. |
| **Description** | `description` | Data | v |  |  |  |
| **Reference DocType** | `reference_doctype` | Link |  |  | -> DocType |  |
| **Reference Name** | `reference_name` | Dynamic Link |  |  | reference_doctype |  |
| **Amount** | `amount` | Currency | v |  |  | List view. |
| **Notes** | `notes` | Small Text |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy Operations Manager | v | v | v | v | v | v | v | v | v | v |
| Settlement Officer | v | v | v | v | v | v | v | v | v | v |
| Accounts Manager | v | v | v | v | v | v | v |  |  |  |
| Accounts User | v | v | v |  |  |  |  |  |  |  |
| Stock Manager | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Collection Center](collection-center.md): via `collection_center`
- [Milk Route](milk-route.md): via `milk_route`
- [Milk Pricing Plan](milk-pricing-plan.md): via `pricing_plan`
- `Payment Entry` (stock Frappe/ERPNext DocType): via `payment_entry`
- `Currency` (stock Frappe/ERPNext DocType): via `currency`
- [Milk Supplier Profile](milk-supplier-profile.md): via `supplier_profile`
- `Supplier` (stock Frappe/ERPNext DocType): via `supplier`
- `Purchase Invoice` (stock Frappe/ERPNext DocType): via `purchase_invoice`
- `DocType` (stock Frappe/ERPNext DocType): via `reference_doctype`

## Behaviour

- `validate()` checks the dates, company links and overlap, validates manual deductions, adds automatic advance recoveries, rebuilds the settlement lines from submitted collections, applies withholding tax and recalculates the totals. Everything in the line table is recomputed on every save, so edit the deduction table, not the lines.
- Source rows are the non-rejected lines of submitted Milk Collections of the company with a collection date in the period, filtered by center, route and pricing plan when set, grouped by supplier profile.
- `on_submit()` records each advance recovery on its Supplier Advance, creates a Purchase Invoice for each supplier flagged Buyer Initiated Invoice Required (when a Default Raw Milk Item is set) and sets `Status` to Posted.
- `on_cancel()` removes the recovery rows from the advances, cancels the Purchase Invoices it created and sets `Status` to Cancelled.
- Linking a submitted Payment Entry in `Payment Entry` (editable after submit) sets `Status` to Paid; clearing it sets Posted. The settlement itself makes no General Ledger entries.
- The **Preview Collections** button on a draft shows the suppliers, collection counts, litres and gross amounts that would be settled. See [Settlement engine](../workflows/settlement-engine.md).

## Validation messages

| Message | When |
|---|---|
| Settlement To cannot be earlier than Settlement From. | Dates reversed |
| Collection Center {0} belongs to a different company. | Center company differs |
| Milk Route {0} is not assigned to the selected Collection Center. | Route belongs to another center |
| Milk Pricing Plan {0} belongs to a different company. | Plan company differs |
| An overlapping Milk Settlement already exists for the same filters. | Same company, center, route and plan with overlapping dates, not cancelled |
| Deduction Amount must be greater than zero for supplier profile {0}. | Deduction row of 0 or less |
| No submitted Milk Collections were found for the selected settlement range and filters. | Nothing to settle |
| Deduction supplier profile {0} has no matching submitted Milk Collection in this settlement range. | Deduction for a supplier with no collections in the period |
| Linked Payment Entry must be submitted. | Payment Entry is draft or cancelled |

## Related pages

- [Settlement engine](../workflows/settlement-engine.md)
- [Payment batches](../workflows/payment-batches.md)
- [Settlement Register](../reports/settlement-register.md)
