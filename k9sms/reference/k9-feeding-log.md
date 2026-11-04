---
title: K9 Feeding Log
order: 80
---

A submittable record of one meal. Prefills the plan, computes variance against the plan and, on submit, creates a stock Material Issue so the food leaves inventory.

**Module:** K9 Logistics. **Kind:** submittable, tracks changes.

![K9 Feeding Log list view](../images/k9-feeding-log-01-list.png)

![K9 Feeding Log form](../images/k9-feeding-log-02-form.png)

## Naming

Naming series (`naming_series` field), default `FEED-.YYYY.-.#####`.

Title field: `feeding_date`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select | v |  | `FEED-.YYYY.-.#####` | Read-only, hidden. |
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Feeding Date** | `feeding_date` | Date | v | Today |  | List view. |
| **Meal Time** | `meal_time` | Time | v |  |  | List view. |
| **Diet Plan** | `diet_plan` | Link |  |  | -> K9 Diet Plan | Auto-populated from active diet plan Read-only, list filter. |
| **Food Item** | `food_item` | Link |  |  | -> Item | Type of food given (links to Item master) List view. |
| **Planned Amount (grams)** | `planned_amount_grams` | Int |  |  |  | Calculated based on diet plan |
| **Actual Amount (grams)** | `actual_amount_grams` | Int | v |  |  | Actual amount given to K9 List view. |
| **Variance (grams)** | `variance_grams` | Int |  |  |  | Difference between planned and actual amount Read-only. |
| **Variance (%)** | `variance_percent` | Percent |  |  |  | Percentage variance from planned amount Read-only. |

### Additional Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Notes** | `notes` | Small Text |  |  |  | Any observations or special notes |

### Inventory

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Warehouse** | `warehouse` | Link |  |  | -> Warehouse | Warehouse to consume stock from |
| **Auto Create Item** | `auto_create_item` | Check |  | 1 |  | Automatically create Item master if food item doesn't exist |
| **Stock Entry Mandatory** | `stock_entry_mandatory` | Check |  | 0 |  | If checked, feeding log submission will fail if stock entry creation fails |
| **Stock Entry Created** | `stock_entry_created` | Check |  | 0 |  | Flag to track if stock entry was successfully created Read-only, hidden. |
| **Stock Entry Creation Failed** | `stock_entry_creation_failed` | Check |  | 0 |  | Flag to track if stock entry creation failed Read-only, hidden. |
| **Stock Entry Error Message** | `stock_entry_error_message` | Text |  |  |  | Error message if stock entry creation failed Read-only, hidden. |
| **Stock Entry** | `stock_entry` | Link |  |  | -> Stock Entry | Auto-generated stock entry Read-only. |
| **Amended From** | `amended_from` | Link |  |  | -> K9 Feeding Log | Hidden. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |  |  |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v | v | v |
| K9 Quartermaster | v | v | v |  | v | v |  | v | v | v | v | v |
| K9 Handler | v | v | v |  | v | v |  | v | v | v | v |  |
| K9 Kennel Technician | v | v | v |  | v | v |  | v | v | v | v |  |
| K9 Auditor | v |  |  |  |  |  |  | v | v | v | v |  |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- [K9 Diet Plan](k9-diet-plan.md): via `diet_plan`
- `Item` (stock Frappe/ERPNext DocType): via `food_item`
- `Warehouse` (stock Frappe/ERPNext DocType): via `warehouse`
- `Stock Entry` (stock Frappe/ERPNext DocType): via `stock_entry`

## Behaviour

- `before_insert()` prefills `diet_plan`, `food_item` and `planned_amount_grams` from the K9's active plan (`meals_per_day` default 2; planned grams = `daily_calories / meals_per_day` when the plan stores daily grams).
- `before_save()` computes `variance_grams` and `variance_percent` between planned and actual amounts.
- `validate()` rejects a future feeding date and a non-positive actual amount, and auto-creates the food `Item` when `auto_create_item` is ticked.
- `on_submit()` creates a Stock Entry when `warehouse` is set (`create_stock_entry_with_retry()`): up to `k9_stock_entry_max_retries` attempts (custom field on the stock System Settings, default 3) with `k9_stock_entry_retry_delay` seconds between them (default 2). Transient errors are retried; the outcome is stored in `stock_entry`, `stock_entry_created`, `stock_entry_failed`, `stock_entry_error_message`.
- If `stock_entry_mandatory` is ticked a failure blocks the submit; otherwise the log is submitted and a warning explains how to retry.
- Whitelisted `retry_stock_entry_creation()` (button **Retry Stock Entry Creation** on submitted logs) retries later; it refuses draft logs.
- A low-stock check warns when the warehouse bin has less than the required quantity.

## Validations and messages

| Message | Raised when |
|---|---|
| Feeding date cannot be in the future | validate |
| Actual amount must be greater than zero | validate |
| Company not set in defaults. Please configure Company in System Settings. | Stock entry creation without a default company. |
| Stock Entry Creation Failed ... Stock Entry is marked as mandatory for this Feeding Log. | `stock_entry_mandatory` and creation failed. |
| Feeding Log must be submitted before retrying stock entry creation | Retry on a draft. |
| Stock Entry {0} created successfully. / Stock Entry {0} already exists. | Retry outcomes. |

## Related pages

- [K9 Diet Plan](k9-diet-plan.md)
- [Custom fields](custom-fields.md)
- [Stock integration](../developer/extending.md)
- [Reference index](README.md)
