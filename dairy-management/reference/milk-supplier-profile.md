---
title: Milk Supplier Profile
order: 50
---

The dairy-side profile of an ERPNext Supplier: type, collection center and route, payment details, KRA PIN, withholding tax exemption and the buyer-initiated invoice flag. Every collection and settlement line points to a profile.

**Module:** Collection and Quality. **Kind:** standard.

![Milk Supplier Profile list](../images/milk-supplier-profile-01-list.png)

![Milk Supplier Profile form](../images/milk-supplier-profile-02-form.png)

![Milk Supplier Profile for a withholding-tax-exempt commercial farm](../images/milk-supplier-profile-03-tax-exempt.png)

## Naming

Named by the value of the `supplier` field. Title field: `supplier`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Supplier** | `supplier` | Link | v |  | -> Supplier | List view. Unique. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Supplier Type** | `supplier_type` | Select | v |  | Smallholder, Commercial Farm, Cooperative, Aggregator, Other |  |
| **Collection Center** | `collection_center` | Link |  |  | -> Collection Center |  |
| **Milk Route** | `milk_route` | Link |  |  | -> Milk Route |  |
| **National ID / Registration** | `national_id_or_registration` | Data |  |  |  |  |
| **Mobile Money No** | `mobile_money_no` | Data |  |  |  |  |
| **Bank Account** | `bank_account` | Link |  |  | -> Bank Account |  |

### Tax & Compliance

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **KRA PIN** | `kra_pin` | Data |  |  |  |  |
| **Withholding Tax Exempt** | `is_withholding_tax_exempt` | Check |  |  |  |  |
| **WHT Exemption Certificate No** | `withholding_tax_certificate_no` | Data |  |  |  | Shown when `is_withholding_tax_exempt`. |
| **Default Tax Template** | `default_tax_template` | Link |  |  | -> Purchase Taxes and Charges Template |  |
| **Cooling Access** | `cooling_access` | Check |  |  |  |  |
| **Quality Payment Enabled** | `quality_payment_enabled` | Check |  | 1 |  |  |
| **Is Small Scale Farmer** | `is_small_scale_farmer` | Check |  |  |  |  |
| **Buyer Initiated Invoice Required** | `buyer_initiated_invoice_required` | Check |  |  |  |  |
| **Active** | `active` | Check |  | 1 |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy Operations Manager | v | v | v | v |  |  |  | v | v | v |
| Settlement Officer | v | v | v |  |  |  |  |  |  |  |
| Milk Collection Clerk | v | v | v |  |  |  |  |  |  |  |
| Quality Lab User | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Supplier` (stock Frappe/ERPNext DocType): via `supplier`
- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Collection Center](collection-center.md): via `collection_center`
- [Milk Route](milk-route.md): via `milk_route`
- `Bank Account` (stock Frappe/ERPNext DocType): via `bank_account`
- `Purchase Taxes and Charges Template` (stock Frappe/ERPNext DocType): via `default_tax_template`

## Behaviour

- The document name is the linked Supplier, so each ERPNext Supplier has at most one profile.
- `validate()` checks that the collection center, route and bank account belong to the profile's company, that the route belongs to the chosen center, and that `Mobile Money No` has at least 8 characters.
- On a [Milk Collection](milk-collection.md) line the profile must be active and belong to the collection's company; its center and route must match the collection header when set on the profile.
- `Withholding Tax Exempt` makes the [Milk Settlement](milk-settlement.md) apply a 0 rate to that supplier's line. `WHT Exemption Certificate No` is stored with it.
- `Buyer Initiated Invoice Required` makes submitting a settlement create and submit a Purchase Invoice for the supplier's line; `Default Tax Template` is applied to that invoice when set.
- `Mobile Money No` and `Bank Account` decide the payment method copied into a [Milk Payment Batch](milk-payment-batch.md) line.
- `Cooling Access`, `Quality Payment Enabled` and `Is Small Scale Farmer` are stored on the profile for reference and reporting; no built-in process reads them.

## Validation messages

| Message | When |
|---|---|
| Collection Center {0} belongs to company {1}, not {2}. | Center company differs |
| Milk Route {0} not found. | Route no longer exists |
| Milk Route {0} belongs to a different company. | Route company differs |
| Milk Route {0} is not assigned to Collection Center {1}. | Route belongs to another center |
| Bank Account {0} belongs to company {1}, not {2}. | Bank account company differs |
| Mobile Money No must contain a valid phone number. | Fewer than 8 characters |

## Related pages

- [Supplier and farmer setup](../workflows/supplier-and-farmer-setup.md)
