---
title: K9 Training Log
order: 360
---

A submittable record of one training session: times, location, trainer, trial results and aids used.

**Module:** K9 Training. **Kind:** submittable, tracks changes.

![K9 Training Log list view](../images/k9-training-log-01-list.png)

![K9 Training Log form](../images/k9-training-log-02-form.png)

![K9 Training Log response times](../images/k9-training-log-03-response-times.png)

![K9 Training Log training aids](../images/k9-training-log-04-training-aids.png)

## Naming

Naming series (`naming_series` field), default `TRN-.YYYY.-.#####`.

Title field: `k9_profile`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Naming Series** | `naming_series` | Select |  |  | `TRN-.YYYY.-.#####` | Read-only, hidden. |
| **K9 Profile** | `k9_profile` | Link | v |  | -> K9 Profile | List view, list filter. |
| **Training Date** | `training_date` | Date | v | Today |  | List view. |
| **Training Type** | `training_type` | Select | v |  | `Obedience`, `Agility`, `Detection`, `Tracking`, `Patrol`, `Search & Rescue`, `Protection`, `Physical Conditioning`, `Other` | List view, list filter. |
| **Specialization** | `specialization` | Link |  |  | -> K9 Specialization |  |
| **Start Time** | `start_time` | Datetime | v |  |  |  |
| **End Time** | `end_time` | Datetime | v |  |  |  |
| **Duration (minutes)** | `duration_minutes` | Int |  |  |  | Read-only. |

### Training Program Linking

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Training Program** | `training_program` | Link |  |  | -> K9 Training Program | Link to active training program |
| **Program Session** | `program_session` | Link |  |  | -> K9 Training Program Session | Specific session in program curriculum |
| **Program Enrollment** | `enrollment` | Link |  |  | -> K9 Training Program Enrollment | K9's enrollment in the program |

### Location & Conditions

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Location** | `location` | Data |  |  |  |  |
| **Weather Conditions** | `weather_conditions` | Data |  |  |  |  |
| **Primary Trainer** | `trainer` | Link |  |  | -> Employee |  |
| **Assistant Trainers** | `assistant_trainers` | Text |  |  |  |  |

### Performance Results

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Performance Score** | `performance_score` | Percent |  |  |  | Read-only. |
| **Average Response Time (sec)** | `average_response_time` | Float |  |  |  | Read-only. |
| **Trials Conducted** | `trials_conducted` | Int |  |  |  | Read-only. |
| **Trials Successful** | `trials_successful` | Int |  |  |  | Read-only. |
| **Training Notes** | `notes` | Text Editor |  |  |  |  |

### Response Times

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Response Times** | `response_times` | Table |  |  | -> K9 Response Time Item |  |

### Training Aids Used

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Training Aids** | `training_aids` | Table |  |  | -> K9 Training Aid Log Item |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v | v | v | v | v | v | v |
| K9 System Manager | v | v | v | v | v | v |  | v | v | v |
| K9 Unit Commander | v | v | v |  | v | v |  | v | v | v |
| K9 Training Supervisor | v | v | v |  | v | v |  | v | v | v |
| K9 Handler | v | v | v |  | v | v |  | v | v | v |
| K9 Auditor | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- [K9 Profile](k9-profile.md): via `k9_profile`
- [K9 Specialization](k9-specialization.md): via `specialization`
- [K9 Training Program](k9-training-program.md): via `training_program`
- [K9 Training Program Session](k9-training-program-session.md): via `program_session`
- [K9 Training Program Enrollment](k9-training-program-enrollment.md): via `enrollment`
- `Employee` (stock Frappe/ERPNext DocType): via `trainer`
- [K9 Response Time Item](k9-response-time-item.md): via `response_times (table)`
- [K9 Training Aid Log Item](k9-training-aid-log-item.md): via `training_aids (table)`

## Behaviour

- `validate()` sets `duration_minutes` from `start_time`/`end_time` when positive.
- `before_save()` sets `trials_conducted` (row count of `response_times`), `trials_successful` (rows with result `Success`), `performance_score` (integer percent successful) and `average_response_time` (mean of positive `response_time_seconds`, two decimals).
- `on_submit()` and `on_cancel()` recompute `K9 Profile.total_training_hours` (sum of minutes of submitted logs / 60) and `training_hours_this_month`.
- `hooks.py` also registers `events.training_log.validate_k9_availability` (a no-op) and `update_training_statistics`.

## Related pages

- [K9 Response Time Item](k9-response-time-item.md)
- [K9 Training Aid Log Item](k9-training-aid-log-item.md)
- [K9 Training Program](k9-training-program.md)
- [Training programs and certification workflow](../workflows/training-programs-and-certification.md)
- [Reference index](README.md)
