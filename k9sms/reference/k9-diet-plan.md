---
title: K9 Diet Plan
order: 50
---

A submittable feeding plan for one K9: main food item, daily grams or calories, meals per day, date range and a supplements table.

**Module:** K9 Logistics. **Kind:** submittable, tracks changes.

![K9 Diet Plan list view](../images/k9-diet-plan-01-list.png)

![K9 Diet Plan form](../images/k9-diet-plan-02-form.png)

![K9 Diet Plan supplements](../images/k9-diet-plan-03-supplements.png)

## Naming

Naming series (`naming_series` field), default `DIET-.YYYY.-.#####`.

Title field: `plan_name`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select | v |  | `DIET-.YYYY.-.#####` | Read-only, hidden. |
| **K9** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Plan Name** | `plan_name` | Data | v |  |  | List view. |
| **Start Date** | `start_date` | Date | v | Today |  | List view. |
| **End Date** | `end_date` | Date |  |  |  | Leave blank for ongoing plan List view. |
| **Meals Per Day** | `meals_per_day` | Int | v | 2 |  | List view. |
| **Daily Calories** | `daily_calories` | Int |  |  |  | Target daily caloric intake |
| **Status** | `status` | Select |  | Active | `Active`, `Inactive`, `Completed` | Read-only, list view, list filter. |

### Meal Configuration

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Primary Food Item** | `food_item` | Data |  |  |  | Main food type (e.g., "Premium Kibble - Chicken") |
| **Daily Amount (grams)** | `daily_amount_grams` | Int |  |  |  | Total daily food amount in grams |
| **Special Instructions** | `special_instructions` | Small Text |  |  |  | Feeding schedule, restrictions, etc. |

### Additional Information

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Notes** | `notes` | Text |  |  |  | Any additional notes about this diet plan |

### Supplements

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Supplements** | `supplements` | Table |  |  | -> K9 Diet Supplement Item |  |
| **Amended From** | `amended_from` | Link |  |  | -> K9 Diet Plan | Hidden. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |  |  |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v | v | v |
| K9 Quartermaster | v | v | v |  | v | v |  | v | v | v | v | v |
| K9 Handler | v | v | v |  | v | v |  | v | v | v | v |  |
| K9 Veterinarian | v | v |  |  |  |  |  | v | v | v | v |  |
| K9 Kennel Technician | v |  |  |  |  |  |  | v | v | v | v |  |
| K9 Auditor | v |  |  |  |  |  |  | v | v | v | v |  |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- [K9 Diet Supplement Item](k9-diet-supplement-item.md): via `supplements (table)`

## Behaviour

- `validate()`: checks dates, rejects overlapping active plans for the same K9, then auto-creates `Item` masters for the food item and each supplement if they do not exist (item group `K9 Food` / `K9 Diet Supplements`, stock UOM `kg` / `Nos`, stockable).
- Overlap rule: a submitted plan of the same K9 whose range overlaps with `status = Active` blocks saving.
- `status` is derived from the dates (`Active` when `start_date <= today` and the end date is empty or in the future, otherwise `Inactive`); `Completed` is a selectable value.
- `get_active_diet_plan(k9_profile, date)` returns the submitted active plan for a date; [K9 Feeding Log](k9-feeding-log.md) uses it to prefill planned amounts.
- Whitelisted `check_and_create_all_items()` (button **Check/Create All Items**) reruns the Item creation and returns a summary.

## Validations and messages

| Message | Raised when |
|---|---|
| End date cannot be before start date | `end_date` < `start_date`. |
| There is already an active diet plan for this K9 that overlaps with this period: {0} ({1} to {2}) | Overlapping submitted active plan. |

## Related pages

- [K9 Diet Supplement Item](k9-diet-supplement-item.md)
- [K9 Feeding Log](k9-feeding-log.md)
- [Logistics and feeding workflow](../workflows/logistics-and-feeding.md)
- [Reference index](README.md)
