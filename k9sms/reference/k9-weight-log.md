---
title: K9 Weight Log
order: 430
---

A submittable weigh-in for a K9. Computes the change from the previous weigh-in and updates the profile's current weight and weight status.

**Module:** K9 Health. **Kind:** submittable, tracks changes.

![K9 Weight Log list view](../images/k9-weight-log-01-list.png)

![K9 Weight Log form](../images/k9-weight-log-02-form.png)

## Naming

Naming series (`naming_series` field), default `WGHT-.YYYY.-.#####`.

Title field: `k9_profile`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select |  |  | `WGHT-.YYYY.-.#####` | Read-only, hidden. |
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Log Date** | `log_date` | Date | v | Today |  | List view. |
| **Weight (kg)** | `weight_kg` | Float | v |  |  | List view. |
| **Body Condition Score (1-9)** | `body_condition_score` | Int |  |  |  | 1 = Emaciated, 5 = Ideal, 9 = Obese List filter. |

### Weight Change

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Weight Change (kg)** | `weight_change_kg` | Float |  |  |  | Read-only. |
| **Weight Change (%)** | `weight_change_percent` | Float |  |  |  | Read-only. |
| **Previous Weight (kg)** | `previous_weight_kg` | Float |  |  |  | Read-only. |

### Notes

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Notes** | `notes` | Text |  |  |  |  |
| **Recorded By** | `recorded_by` | Link |  | __user | -> User | Read-only. |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v |
| K9 Veterinarian | v | v | v |  | v | v |  | v | v | v |
| K9 Handler | v | v | v |  | v |  |  | v | v | v |
| K9 Kennel Technician | v | v | v |  | v |  |  | v | v | v |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- `User` (stock Frappe/ERPNext DocType): via `recorded_by`

## Behaviour

- `before_save()` finds the most recent other (non-cancelled) log for the same K9 ordered by `log_date desc, creation desc` and sets `previous_weight_kg`, `weight_change_kg` and `weight_change_percent` (one decimal). With no earlier log all three are `0`.
- `on_submit()` sets `K9 Profile.current_weight_kg` to the logged weight. If `body_condition_score` is set: below `BCS_UNDERWEIGHT_THRESHOLD` (4) gives `Underweight`, above `BCS_OVERWEIGHT_THRESHOLD` (6) gives `Overweight`, otherwise `Normal`; if the absolute `weight_change_percent` exceeds `WEIGHT_CHANGE_PERCENT_MODERATE` (5) the status becomes `Alert`. The profile's `weight_status` is changed only when a score is present.
- The thresholds live in `k9sms/config/constants.py`; see [Developer: hooks and configuration](../developer/hooks-and-configuration.md).
- The weekly job `analyze_weight_trends` uses `WEIGHT_TREND_MIN_LOGS` and `WEIGHT_TREND_DAYS`; see [Scheduled jobs](../administration/scheduled-jobs.md).

## Related pages

- [K9 Profile](k9-profile.md)
- [Health and vet records workflow](../workflows/health-welfare-and-veterinary-records.md)
- [Reference index](README.md)
