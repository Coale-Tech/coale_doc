---
title: Cooperative Member Profile
order: 60
---

A membership record for a cooperative or SACCO supplier: member number, joining date, share capital, savings and share deduction settings, and bank or mobile money details.

**Module:** Settlements and Compliance. **Kind:** standard.

![Cooperative Member Profile form](../images/cooperative-member-profile-01-form.png)

## Naming

Named by the value of the `member_no` field. Title field: `member_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### Member Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Member No** | `member_no` | Data | v |  |  | Unique. |
| **Member Name** | `member_name` | Data | v |  |  | List view. |
| **Supplier Profile** | `supplier_profile` | Link | v |  | -> Milk Supplier Profile |  |
| **Supplier** | `supplier` | Link |  |  | -> Supplier | Read-only. Fetched from `supplier_profile.supplier`. |
| **Company** | `company` | Link | v |  | -> Company |  |
| **Joining Date** | `joining_date` | Date |  |  |  |  |
| **Status** | `status` | Select |  | Active | Active, Inactive, Suspended | Read-only. List view. |
| **Phone** | `phone` | Data |  |  | Phone |  |

### SACCO / Cooperative

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Cooperative Name** | `cooperative_name` | Data |  |  |  |  |
| **Cooperative Branch** | `cooperative_branch` | Data |  |  |  |  |
| **Share Capital** | `share_capital` | Currency |  |  |  |  |
| **Savings Balance** | `savings_balance` | Currency |  |  |  | Read-only. |

### Deduction Settings

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Enable Savings Deduction** | `enable_savings_deduction` | Check |  | 0 |  |  |
| **Savings Deduction Rate** | `savings_deduction_rate` | Percent |  |  |  | Shown when `enable_savings_deduction`. |
| **Enable Share Capital Deduction** | `enable_share_capital_deduction` | Check |  | 0 |  |  |
| **Share Capital Target** | `share_capital_target` | Currency |  |  |  | Shown when `enable_share_capital_deduction`. |
| **Monthly Share Deduction** | `monthly_share_deduction` | Currency |  |  |  | Shown when `enable_share_capital_deduction`. |

### Bank / Mobile Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Bank Account Name** | `bank_account_name` | Data |  |  |  |  |
| **Bank Name** | `bank_name` | Data |  |  |  |  |
| **Bank Branch** | `bank_branch` | Data |  |  |  |  |
| **Bank Account No** | `bank_account_no` | Data |  |  |  |  |
| **Mobile Money No** | `mobile_money_no` | Data |  |  |  |  |
| **Preferred Payment Method** | `preferred_payment_method` | Select |  | Mobile Money | Bank Transfer, Mobile Money, Cheque |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Settlement Officer | v | v | v |  |  |  |  |  | v |  |
| Dairy Operations Manager | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [Milk Supplier Profile](milk-supplier-profile.md): via `supplier_profile`
- `Supplier` (stock Frappe/ERPNext DocType): via `supplier`
- `Company` (stock Frappe/ERPNext DocType): via `company`

## Behaviour

- `validate()` copies the ERPNext Supplier from the linked profile when `supplier` is empty, checks share capital against its target and checks the savings rate.
- The savings and share-capital deduction fields are validated and stored. The [Milk Settlement](milk-settlement.md) engine does not read them, so they do not create deductions; add contributions as manual deduction lines.

## Validation messages

| Message | When |
|---|---|
| Share Capital Target ({0}) cannot be less than current Share Capital ({1}). | Share capital deduction is enabled and the target is below the current share capital |
| Savings Deduction Rate must be between 0 and 100. | Savings deduction is enabled and the rate is outside 0 to 100 |

## Related pages

- [Supplier and farmer setup](../workflows/supplier-and-farmer-setup.md)
