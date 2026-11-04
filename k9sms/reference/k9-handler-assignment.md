---
title: K9 Handler Assignment
order: 90
---

A submittable assignment of an `Employee` (handler) to a K9 for a period, as Primary, Backup, Temporary or Training. A submitted Primary assignment sets `K9 Profile.current_handler`.

**Module:** K9 Management. **Kind:** submittable, tracks changes.

![K9 Handler Assignment list view](../images/k9-handler-assignment-01-list.png)

![K9 Handler Assignment form](../images/k9-handler-assignment-02-form.png)

## Naming

Format `ASSIGN-.YYYY.-.#####`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Handler** | `handler` | Link | v |  | -> Employee | List view, list filter. |
| **Assignment Type** | `assignment_type` | Select | v |  | `Primary`, `Backup`, `Temporary`, `Training` | List view, list filter. |
| **From Date** | `from_date` | Date | v | Today |  | List view. |
| **To Date** | `to_date` | Date |  |  |  | Leave blank for ongoing assignment |
| **Is Active** | `is_active` | Check |  | 1 |  | Read-only. |

### Assignment Details

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Reason for Assignment** | `reason` | Small Text |  |  |  |  |
| **Approved By** | `approved_by` | Link |  |  | -> User |  |
| **Notes** | `notes` | Text Editor |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v |
| K9 Handler | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- `Employee` (stock Frappe/ERPNext DocType): via `handler`
- `User` (stock Frappe/ERPNext DocType): via `approved_by`

## Behaviour

- `validate()` runs: `validate_dates()`, `validate_overlapping_assignments()`, `validate_handler_capacity()`, `validate_k9_status()`, `set_is_active_flag()`; `before_save()` also calls `calculate_duration()`.
- Dates: `from_date` is mandatory and cannot be in the future (create a draft and submit on the day); `to_date` cannot precede `from_date`. If `to_date` is empty the assignment is ongoing and `check_for_existing_ongoing_assignment()` blocks a second ongoing Primary assignment for the K9.
- Overlap: submitted assignments of the same K9 and type whose dates overlap are rejected (`Primary` against `Primary`; other types against the same type).
- Capacity: the number of the handler's other submitted, active Primary assignments is compared with the limit; when the count has reached the limit saving fails, and when it is one below the limit a warning is shown. The check runs for every assignment type. The limit is read from the field `k9_max_per_handler` of the stock `System Settings` DocType; the app does not define that field, so unless a site adds it the limit is the fallback `3`.
- Eligibility: K9s with status Retired, Deceased or Transferred cannot receive assignments (Medical Leave is not blocked here).
- `is_active` is set to 1 when `from_date <= today` and (`to_date` is empty or `>= today`).
- `on_submit()`: for `assignment_type = Primary` updates `K9 Profile.current_handler` (message "K9 Profile Updated"), then logs assignment history and warns about gaps between consecutive assignments.
- `on_cancel()`: for Primary assignments reverts `current_handler` to the previous Primary assignment's handler, or clears it when there is none.
- Whitelisted helpers: `get_active_handler(k9_profile)`, `get_handler_active_assignments(handler)`, `get_assignment_history(k9_profile, limit=10)`, `check_handler_capacity(handler, exclude_assignment=None)`.

## Validations and messages

| Message | Raised when |
|---|---|
| From Date is mandatory | validate_dates |
| From Date cannot be in the future. For future assignments, please create a draft and submit on the assignment date. | validate_dates |
| To Date cannot be before From Date | validate_dates |
| Primary Assignment Overlap Detected | Overlapping Primary assignment. |
| Assignment Conflict: A {assignment_type} assignment already exists for this K9 during this period. | Overlap of the same non-primary type. |
| Handler Capacity Exceeded | Handler already has the maximum number of K9s. |
| K9 Not Eligible for Assignment | K9 status is not assignable. |
| Active Assignment Exists | Ongoing Primary assignment without an end date. |
| Failed to update K9 Profile: {error} / Failed to revert K9 Profile: {error} | Profile update on submit or cancel failed. |

## Related pages

- [K9 Profile](k9-profile.md)
- [Custom fields](custom-fields.md)
- [Handler assignment workflow](../workflows/handler-assignment-and-kennels.md)
- [Reference index](README.md)
