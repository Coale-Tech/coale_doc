---
title: Driver Behavior Log
order: 265
---

A Driver Behavior Log holds one driver's telematics-based driving score for a day, week or month: event counts, component scores, distance driven, grade, rank and comparison with the fleet and with the previous period.

![Monthly Driver Behavior Log for a driver with score, grade and rank](../images/driver-behavior-log-01-form-a.png)

![Event counts, component scores and comparison fields of the same log](../images/driver-behavior-log-01-form-b.png)

- DocType: `Driver Behavior Log` (module Fleet Management), standard.
- Naming: `naming_series:`.
- Title field: `driver`.
- Linked DocTypes: [Driver](driver.md), Vehicle, [Telematics Device](telematics-device.md), Company, [Coaching Session](coaching-session.md).

## How logs are created

The scheduled job `generate_daily_driver_behavior_logs` creates a Daily log for every Active [Driver](driver.md) each day from the previous day's telematics events. The same generator is available for Weekly and Monthly periods through the whitelisted method `generate_driver_behavior_logs`, described in [Driver performance and behavior reports](../reports/driver-performance-and-behavior-reports.md).

The score is `100 - (speeding x 5 + harsh braking x 3 + harsh acceleration x 3 + idling x 1)`, kept between 0 and 100. **Overall Score**, the component scores and the eco-driving scores are read-only: the generator sets them. You can also enter a log by hand to record a period for a driver without telematics.

## Calculations on save

- **Behavior Grade**: A from 90, B from 80, C from 70, D from 60 and F below 60.
- **Previous Log** is the driver's latest earlier log with the same period type; **Score vs Previous** is the difference between the two scores.
- **Created By** is set to the saving user.
- After the save, **Rank (Fleet)**, **Fleet Average Score** and **Percentile Rank** are calculated among the logs that have the same log date and period type.

The fields **Score Change**, **Trend** and **Coaching Required** are part of the form but are not calculated by the app, so they stay empty.

![Driver Behavior Log list filtered to monthly logs of demonstration drivers](../images/driver-behavior-log-02-list.png)

## Where the data is used

- The leaderboard, trend and summary methods read these logs.
- The daily performance-decline check raises a [Fleet Alert](fleet-alert.md) when scores fall.
- Badge awards read the scores. See [Driver Badge](driver-badge.md).
- [Driver Performance Review](driver-performance-review.md) is written from a period's log.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select |  | Series used to name the log. Options: `DBL-.YYYY.-.MM.-.####`. |
| Driver | `driver` | Link | Yes | Driver the log belongs to. Links to [Driver](driver.md). |
| Log Date | `log_date` | Date | Yes | Last day of the period the log covers. |
| Period Type | `period_type` | Select | Yes | Daily, Weekly or Monthly. Options: `Daily`, `Weekly`, `Monthly`. |
| Vehicle | `vehicle` | Link |  | Vehicle driven in the period. Links to Vehicle. |
| Device | `device` | Link |  | Telematics device. Links to [Telematics Device](telematics-device.md). |
| Company | `company` | Link |  | Company. Links to Company. |
| Status | `status` | Select |  | Draft, Completed or Archived. Options: `Draft`, `Completed`, `Archived`. Default `Draft`. |
| **Overall Score** | | Section | | |
| Overall Score | `overall_score` | Float |  | Score from 0 to 100. Set by the log generator. Read-only. |
| Behavior Grade | `behavior_grade` | Select |  | A from 90, B from 80, C from 70, D from 60, otherwise F. Set on save. Options: `A`, `B`, `C`, `D`, `F`. Read-only. |
| Score Change | `score_change` | Float |  | Reserved: not calculated by the app. Read-only. |
| Rank in Fleet | `rank_fleet` | Int |  | Rank among logs with the same date and period type. Set on update. Read-only. |
| **Event Counts** | | Section | | |
| Speeding Count | `speeding_count` | Int |  | Speeding events. Default `0`. |
| Harsh Braking Count | `harsh_braking_count` | Int |  | Harsh braking events. Default `0`. |
| Harsh Acceleration Count | `harsh_acceleration_count` | Int |  | Harsh acceleration events. Default `0`. |
| Harsh Cornering Count | `harsh_cornering_count` | Int |  | Harsh cornering events. Default `0`. |
| Idling Events Count | `idling_events_count` | Int |  | Idling events. Default `0`. |
| Geofence Violations | `geofence_violations` | Int |  | Geofence violations. Default `0`. |
| **Detail Scores** | | Section | | |
| Acceleration Score | `acceleration_score` | Float |  | Score for acceleration. Read-only. |
| Braking Score | `braking_score` | Float |  | Score for braking. Read-only. |
| Cornering Score | `cornering_score` | Float |  | Score for cornering. Read-only. |
| Speeding Score | `speeding_score` | Float |  | Score for speed compliance. Read-only. |
| Idling Score | `idling_score` | Float |  | Score for idling. Read-only. |
| Fuel Efficiency Score | `fuel_efficiency_score` | Float |  | Score for fuel efficiency. Read-only. |
| **Performance Metrics** | | Section | | |
| Distance (km) | `distance_km` | Float |  | Distance driven in km. Default `0`. |
| Driving Hours | `driving_hours` | Float |  | Hours driven. Default `0`. |
| Trips Completed | `trips_completed` | Int |  | Trips completed. Default `0`. |
| Fuel Consumed (liters) | `fuel_consumed_liters` | Float |  | Fuel used in litres. Default `0`. |
| Average Speed (km/h) | `avg_speed_kmh` | Float |  | Average speed. Default `0`. |
| Max Speed (km/h) | `max_speed_kmh` | Float |  | Highest speed. Default `0`. |
| **Ecodriving Scores** | | Section | | |
| Anticipation Acceleration Score | `ant_acceleration_score` | Float |  | Eco-driving acceleration score. Read-only. |
| Anticipation Braking Score | `ant_braking_score` | Float |  | Eco-driving braking score. Read-only. |
| Anticipation Cornering Score | `ant_cornering_score` | Float |  | Eco-driving cornering score. Read-only. |
| Anticipation Speeding Score | `ant_speeding_score` | Float |  | Eco-driving speed score. Read-only. |
| **Comparison & Ranking** | | Section | | |
| Previous Log | `previous_log` | Link |  | Latest earlier log of the same driver and period type. Set on save. Links to [Driver Behavior Log](driver-behavior-log.md). Read-only. |
| Score vs Previous | `score_vs_previous` | Float |  | Score minus the previous log score. Read-only. |
| Fleet Average Score | `fleet_average_score` | Float |  | Average score of logs with the same date and period type. Read-only. |
| Percentile Rank | `percentile_rank` | Float |  | Share of drivers scoring at or below this one. Read-only. |
| **Notes** | | Section | | |
| Notes | `notes` | Text |  | Notes. |
| Created By | `created_by` | Data |  | User who created the log. Read-only. |
| **Coaching & Recommendations** | | Section | | |
| Coaching Session | `coaching_session` | Link |  | Coaching Session linked to this log. Links to [Coaching Session](coaching-session.md). |
| Coaching Required | `coaching_required_flag` | Check |  | Reserved: not calculated by the app. Default `0`. Read-only. |
| Performance Trend | `trend` | Select |  | Reserved: not calculated by the app. Options: `Improving`, `Stable`, `Declining`. Read-only. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |
| Fleet User | Yes |  |  |  |  |  | Yes | Yes |

## See also

- [Driver](driver.md)
- [Driver Performance Review](driver-performance-review.md) and [Coaching Session](coaching-session.md)
- [Driver Badge](driver-badge.md) and [Driver Achievement](driver-achievement.md)
- [Driver behavior and coaching workflow](../workflows/driver-behavior-and-coaching.md)
