---
title: Driver Performance Review
order: 270
---

A Driver Performance Review is the formal write-up of a driver's results for a period: score, grade and rank, driving statistics, event counts, areas to improve and recommendations. Submitting it makes the review final and can start a coaching session.

![Driver Performance Review with score, grade, rank and event counts](../images/driver-performance-review-01-form-a.png)

![Recommendations, coaching and acknowledgement sections of the review](../images/driver-performance-review-01-form-b.png)

- DocType: `Driver Performance Review` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Title field: `driver`.
- Linked DocTypes: [Driver](driver.md), Company, [Driver Behavior Log](driver-behavior-log.md), User, [Coaching Session](coaching-session.md), User Signature.

## Creating a review

1. Open a new review, pick the [Driver](driver.md), the review period date and the period type (Daily, Weekly or Monthly).
2. Link the matching [Driver Behavior Log](driver-behavior-log.md) in **Performance Review** and enter the score, grade, statistics and comments. The score, grade, fleet average, percentile and trend fields are read-only on the form.
3. Tick **Coaching Required** when the driver needs a coaching session.
4. Save and submit.

## Validation

- The driver must be Active: `Driver {0} is not active`.
- A score outside 0 to 100 is rejected: `Overall Score must be between 0 and 100`.

## What submit does

1. If the [Driver](driver.md) has an email address, the review is emailed to the driver with the score, grade, fleet average and percentile rank.
2. If **Coaching Required** is ticked, the review creates a [Coaching Session](coaching-session.md) through the coaching workflow and sets **Follow-up Date** to 30 days from today. If that cannot be done you see `Could not auto-create coaching session: {0}`.

> **Unverified:** Submitting a review for a driver that has an email address, and the automatic coaching session, could not be completed on the verification site. Reviews for drivers without an email address and without **Coaching Required** were submitted successfully. In that case the two status fields keep the value Draft; use the submitted document status to see that the review is final.

The review has two status fields, **Status** (Draft, Sent, Acknowledged, Coaching, Completed) and **Review Status**. The app does not update them after submit.

![Driver Performance Review list filtered to a demonstration driver](../images/driver-performance-review-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | Yes | Series used to name the review. Options: `DPR-.YYYY.-.MM.-.####`. Default `DPR-.YYYY.-.MM.-.####`. |
| **Driver Information** | | Section | | |
| Driver | `driver` | Link | Yes | Driver reviewed. Must be Active. Links to [Driver](driver.md). Shown in list view. |
| Review Period | `review_period` | Date | Yes | Date of the period end being reviewed. Default `Today`. Shown in list view. |
| Period Type | `period_type` | Select | Yes | Daily, Weekly or Monthly. Options: `Daily`, `Weekly`, `Monthly`. Default `Monthly`. |
| Company | `company` | Link |  | Company. Links to Company. |
| Status | `status` | Select |  | Workflow state of the review. Options: `Draft`, `Sent`, `Acknowledged`, `Coaching`, `Completed`. Default `Draft`. Shown in list view. |
| Generated From | `performance_review` | Link |  | Driver Behavior Log the review is based on. Links to [Driver Behavior Log](driver-behavior-log.md). Read-only. |
| **Performance Scores** | | Section | | |
| Overall Score | `overall_score` | Float |  | Score from 0 to 100. Read-only. Shown in list view. |
| Behavior Grade | `behavior_grade` | Select |  | Grade A to F. Options: `A`, `B`, `C`, `D`, `F`. Read-only. |
| Fleet Average Score | `fleet_average_score` | Float |  | Fleet average for the period. Read-only. |
| Percentile Rank | `percentile_rank` | Float |  | Percentile among drivers. Read-only. |
| Trend | `trend` | Select |  | Improving, Stable or Declining. Options: `Improving`, `Stable`, `Declining`. Read-only. |
| **Performance Metrics** | | Section | | |
| Total Distance (km) | `total_distance_km` | Float |  | Distance driven. |
| Total Trips | `total_trips` | Int |  | Trips. |
| Fuel Consumed (liters) | `fuel_consumed_liters` | Float |  | Fuel used. |
| Fuel Efficiency Score | `fuel_efficiency_score` | Float |  | Fuel efficiency score. |
| Driving Hours | `driving_hours` | Float |  | Hours driven. |
| Average Speed (km/h) | `avg_speed_kmh` | Float |  | Average speed. |
| **Event Counts** | | Section | | |
| Speeding Count | `speeding_count` | Int |  | Speeding events. Default `0`. |
| Harsh Braking Count | `harsh_braking_count` | Int |  | Harsh braking events. Default `0`. |
| Harsh Acceleration Count | `harsh_acceleration_count` | Int |  | Harsh acceleration events. Default `0`. |
| Idling Events Count | `idling_events_count` | Int |  | Idling events. Default `0`. |
| Geofence Violations | `geofence_violations` | Int |  | Geofence violations. Default `0`. |
| Incidents Count | `incidents_count` | Int |  | Incidents in the period. Default `0`. |
| **Fleet Comparison** | | Section | | |
| Score vs Fleet Average | `score_vs_fleet_avg` | Float |  | Score minus the fleet average. Read-only. |
| Score vs Previous Period | `score_vs_previous` | Float |  | Score minus the previous period. Read-only. |
| Percentile Rank Display | `percentile_rank_display` | Data |  | Percentile as text. Read-only. |
| **Coaching Recommendations** | | Section | | |
| Improvement Areas | `improvement_areas` | Code |  | JSON list of areas to improve. |
| Recommendations | `recommendations` | Text Editor |  | Recommendations for the driver. |
| Coaching Required | `coaching_required` | Check |  | Tick when coaching is recommended. |
| Follow Up Date | `follow_up_date` | Date |  | Follow-up date. Set 30 days out on submit. |
| Coach Assigned | `coach_assigned` | Link |  | Coach for the session. Links to User. |
| Coaching Session | `coaching_session` | Link |  | Coaching Session created for the review. Links to [Coaching Session](coaching-session.md). |
| Coach Notes | `coach_notes` | Text |  | Coach notes. |
| **Acknowledgement** | | Section | | |
| Review Status | `review_status` | Select |  | Delivery state of the review. Options: `Draft`, `Sent`, `Acknowledged`, `Coaching`, `Completed`. Default `Draft`. Read-only. |
| Acknowledged By | `acknowledged_by` | Link |  | User who acknowledged. Links to User. |
| Acknowledged On | `acknowledged_on` | Datetime |  | When acknowledged. Read-only. |
| Driver Signature | `driver_signature` | Link |  | Signature of the driver. Links to User Signature. |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Driver Performance Review](driver-performance-review.md). Read-only. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes |  |  | Yes | Yes |
| Fleet User | Yes |  |  |  |  |  | Yes | Yes |

## See also

- [Driver Behavior Log](driver-behavior-log.md) and [Coaching Session](coaching-session.md)
- [Driver Badge](driver-badge.md)
- [Driver behavior and coaching workflow](../workflows/driver-behavior-and-coaching.md)
- [Driver badges and reviews workflow](../workflows/driver-badges-and-reviews.md)
