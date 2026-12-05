---
title: Milk Pricing Plan
order: 70
---

The price list for raw milk: a base price per litre, quality bonus and penalty tiers, and auto-rejection rules, with an effective period per company.

**Module:** Collection and Quality. **Kind:** standard.

![Milk Pricing Plan list](../images/milk-pricing-plan-02-list.png)

![Milk Pricing Plan with bonus tiers and rejection rules](../images/milk-pricing-plan-01-form.png)

## Naming

Named by the value of the `plan_name` field. Title field: `plan_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Plan Name** | `plan_name` | Data | v |  |  | List view. Unique. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Effective From** | `effective_from` | Date | v |  |  |  |
| **Effective To** | `effective_to` | Date |  |  |  |  |
| **Currency** | `currency` | Link |  |  | -> Currency | Read-only. |
| **Base Price Per Litre** | `base_price_per_litre` | Currency | v |  |  |  |
| **Active** | `active` | Check |  | 1 |  |  |

### Quality Bonus / Penalty Tiers

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Quality Bonus Tiers** | `quality_bonus_tiers` | Table |  |  | -> Quality Bonus Tier | Define price adjustments per litre based on quality parameters. Positive = bonus, negative = penalty. |

### Auto-Rejection Rules

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Rejection Rules** | `rejection_rules` | Table |  |  | -> Rejection Rule | Milk that matches any rule is automatically rejected at collection. |

### Transport Deduction

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Transport Deduction Policy** | `transport_deduction_policy` | Small Text |  |  |  |  |

### Legacy Fields (deprecated)

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Quality Bonus Matrix (deprecated)** | `quality_bonus_matrix` | Small Text |  |  |  | Hidden. |
| **Rejection Policy (deprecated)** | `rejection_policy` | Small Text |  |  |  | Hidden. |

## Child table: Quality Bonus Tier

Rows of the `quality_bonus_tiers` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Parameter** | `parameter` | Select | v |  | Butterfat, SNF, Temperature | List view. |
| **Min Value** | `min_value` | Float | v |  |  | Minimum value (inclusive) List view. |
| **Max Value** | `max_value` | Float |  |  |  | Maximum value (inclusive). Leave blank for no upper limit. List view. |
| **Bonus Amount (per Litre)** | `bonus_amount` | Currency | v |  |  | Positive for bonus, negative for penalty List view. |

## Child table: Rejection Rule

Rows of the `rejection_rules` table. A child table has no list view of its own.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Parameter** | `parameter` | Select | v |  | Butterfat, SNF, Temperature, Alcohol Test, Lactometer, Clot on Boiling, Acidity | List view. |
| **Operator** | `operator` | Select | v |  | <, >, <=, >=, = | List view. |
| **Threshold Value** | `threshold_value` | Float | v |  |  | List view. |
| **Rejection Reason** | `rejection_reason` | Data | v |  |  | List view. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy Operations Manager | v | v | v | v |  |  |  | v | v | v |
| Settlement Officer | v | v | v |  |  |  |  |  |  |  |
| Milk Collection Clerk | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- `Currency` (stock Frappe/ERPNext DocType): via `currency`

## Behaviour

- `validate()` rejects an `Effective To` before `Effective From` and a negative base price, fills `currency` from the company, checks each tier and rule, and (for active plans) rejects an overlapping active plan for the same company.
- Each time a collection line is saved, the plan chosen on the line (or the collection's Default Pricing Plan) must be active and effective on the collection date. Its tiers then set the rate, and its rejection rules can reject the line. See [Pricing plans and bonus tiers](../workflows/pricing-and-bonus-tiers.md).
- `Transport Deduction Policy` is free text for your own reference.

## Validation messages

| Message | When |
|---|---|
| Effective To date cannot be earlier than Effective From date. | Dates reversed |
| Base Price Per Litre cannot be negative. | Negative base price |
| Row {0}: Max Value must be greater than or equal to Min Value. | A tier has a non-zero maximum below its minimum |
| Row {0}: Rejection Reason is required. | A rejection rule has no reason |
| Another active Milk Pricing Plan overlaps this effective period for the same company. | Two active plans overlap |
| Milk Pricing Plan {0} is inactive. | A collection uses an inactive plan |
| Milk Pricing Plan {0} is not yet effective on {1}. | Collection date before Effective From |
| Milk Pricing Plan {0} expired before {1}. | Collection date after Effective To |

## Related pages

- [Pricing plans and bonus tiers](../workflows/pricing-and-bonus-tiers.md)
- [Quality grading and rejection](../workflows/quality-grading-and-rejection.md)
