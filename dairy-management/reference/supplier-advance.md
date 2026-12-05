---
title: Supplier Advance
order: 110
---

A cash or in-kind advance paid to a supplier, with the recovery rule the settlement engine uses to deduct it from milk earnings.

**Module:** Settlements and Compliance. **Kind:** submittable.

![Supplier Advance list](../images/supplier-advance-01-list.png)

![New Supplier Advance](../images/supplier-advance-02-new-form.png)

![Recovery History table of an advance](../images/supplier-advance-03-recovery-history.png)

## Naming

Naming series (`naming_series` field, hidden), default `ADV-.YYYY.-.####`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Data |  | ADV-.YYYY.-.#### |  | Hidden. |
| **Supplier Profile** | `supplier_profile` | Link | v |  | -> Milk Supplier Profile | List view. |
| **Supplier** | `supplier` | Link |  |  | -> Supplier | Read-only. List view. Fetched from `supplier_profile.supplier`. |
| **Supplier Name** | `supplier_name` | Data |  |  |  | Read-only. Fetched from `supplier.supplier_name`. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Advance Date** | `advance_date` | Date | v | Today |  | List view. |
| **Amount** | `amount` | Currency | v |  |  |  |
| **Purpose** | `purpose` | Select | v |  | Feeds, Veterinary, AI Services, Transport, General, Other |  |

### Recovery Plan

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Recovery Type** | `recovery_type` | Select | v | Fixed Amount Per Settlement | Fixed Amount Per Settlement, Percentage of Gross, Lump Sum |  |
| **Recovery Amount / Rate** | `recovery_amount` | Currency | v |  |  | Fixed: amount per settlement. Percentage: rate (e.g. 10 for 10%). Lump Sum: full amount recovered in one settlement. |
| **Outstanding Balance** | `outstanding_balance` | Currency |  |  |  | Read-only. |
| **Total Recovered** | `total_recovered` | Currency |  |  |  | Read-only. |
| **Status** | `status` | Select |  | Draft | Draft, Active, Fully Recovered, Written Off, Cancelled | Read-only. |

### Recovery History

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Recovery History** | `recoveries` | Table |  |  | -> Supplier Advance Recovery |  |

### Recovery History

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Remarks** | `remarks` | Small Text |  |  |  |  |
| **Amended From** | `amended_from` | Link |  |  | -> Supplier Advance | Read-only. |

## Child table: Supplier Advance Recovery

Rows of the `recoveries` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Settlement** | `settlement` | Link |  |  | -> Milk Settlement | Read-only. List view. |
| **Settlement Date** | `settlement_date` | Date |  |  |  | Read-only. List view. |
| **Recovered Amount** | `recovered_amount` | Currency | v |  |  | List view. |
| **Balance After** | `balance_after` | Currency |  |  |  | Read-only. List view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy System Manager | v | v | v | v | v | v | v | v | v | v |
| Dairy Operations Manager | v | v | v |  | v | v | v | v | v | v |
| Settlement Officer | v | v | v |  | v |  | v | v | v | v |
| Accounts Manager | v | v |  |  |  | v |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [Milk Supplier Profile](milk-supplier-profile.md): via `supplier_profile`
- `Supplier` (stock Frappe/ERPNext DocType): via `supplier`
- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Milk Settlement](milk-settlement.md): via `settlement`

## Behaviour

- `validate()` requires an amount and recovery amount above zero, and a percentage of 100 or less for the Percentage of Gross type.
- `on_submit()` sets `Status` to Active and `Outstanding Balance` to the advance amount.
- The [Milk Settlement](milk-settlement.md) engine adds a Loan Recovery deduction for each active advance of a supplier in the settlement and writes a row to Recovery History when the settlement is submitted. See [Supplier advances](../workflows/supplier-advances.md) for the recovery types.
- `on_cancel()` is blocked when `Total Recovered` is above zero; otherwise `Status` becomes Cancelled.

## Validation messages

| Message | When |
|---|---|
| Advance Amount must be greater than zero. | Amount is 0 or negative |
| Recovery Amount must be greater than zero. | Recovery amount is 0 or negative |
| Recovery percentage cannot exceed 100%. | Percentage type above 100 |
| Cannot cancel an advance with existing recoveries. Write it off instead. | Cancel after a recovery was recorded |

## Related pages

- [Supplier advances](../workflows/supplier-advances.md)
- [Settlement engine](../workflows/settlement-engine.md)
