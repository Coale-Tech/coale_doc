---
title: Driver performance and behavior reports
order: 210
---

The driver analytics methods turn Driver Behavior Logs into trends, leaderboards and chart data, and the monthly report summarises every driver's month. This page lists each method with its parameters and a sample result.

![Result of the driver behavior summary method shown in the browser](../images/driver-performance-and-behavior-reports-01-summary-json.png)

## Who uses it

[Fleet Manager and System Manager](../getting-started/roles-and-permissions.md) users call these methods from the Coale Fleet web app, or from your own scripts and dashboards. Each method is whitelisted: call it at `/api/method/<path>` with a signed-in session or an API key, using GET or POST.

All paths below start with `coale_fleet.fleet_management.api.driver_behavior_analytics.` unless stated. The samples were produced from demonstration drivers.

## Producing the logs

### `generate_driver_behavior_logs`

Creates [Driver Behavior Logs](../reference/driver-behavior-log.md) for every Active driver from the telematics events of one period.

| Parameter | Default | Description |
|---|---|---|
| `period_type` | `Daily` | Daily, Weekly or Monthly |
| `target_date` | Yesterday | The date the log is for |

The score is 100 minus 5 for every speeding event, 3 for every harsh braking or harsh acceleration event and 1 for every idling event, kept between 0 and 100. The daily job `generate_daily_driver_behavior_logs` calls it. Run it by hand only to rebuild a period, because it processes the whole fleet.

> **Unverified:** The generator was not run on the verification site because it creates logs for every active driver. The logs used in the samples were created for demonstration drivers.

## Reading results

### `get_driver_behavior_trend`

| Parameter | Default | Description |
|---|---|---|
| `driver_name` | | The [Driver](../reference/driver.md) |
| `period_type` | `Monthly` | Period type of the logs |
| `months` | `12` | How many months back |

Returns `trend_data` (one entry per log with score, grade, event counts, distance, hours, trips, fuel, change from the previous log, fleet average and percentile) and a `summary`.

```json
{
  "trend_data": [
    {"name": "DBL-2026-12-0006", "log_date": "2026-11-30", "overall_score": 78.0,
     "behavior_grade": "C", "speeding_count": 3, "harsh_braking_count": 3,
     "harsh_acceleration_count": 3, "idling_events_count": 4,
     "distance_km": 3400.0, "trips_completed": 18, "score_vs_previous": -4.0,
     "fleet_average_score": 87.0, "percentile_rank": 50.0}
  ],
  "summary": {"average_score": 81.67, "total_improvement": -7.0,
              "period_count": 3, "current_grade": "C"}
}
```

The sample shows the last of three entries.

### `get_driver_behavior_summary`

| Parameter | Default | Description |
|---|---|---|
| `driver_name` | | The driver |
| `period_type` | `Monthly` | Period type |
| `periods` | `6` | Number of latest logs |

```json
{"driver": "DRV-2026-0039", "period_type": "Monthly", "periods_analyzed": 3,
 "average_score": 81.67, "best_score": 85.0, "worst_score": 78.0,
 "total_distance": 10200.0, "total_trips": 54, "total_fuel": 3468.0,
 "average_grade": "B", "trend": "declining"}
```

### `get_fleet_behavior_leaderboard`

| Parameter | Default | Description |
|---|---|---|
| `period_type` | `Monthly` | Period type |
| `limit` | `10` | Drivers in each list |

Uses the most recent period date that has logs and returns `top_performers` (highest scores first), `needs_improvement` (lowest first) and `period_date`.

```json
{"top_performers": [
  {"driver": "DRV-2026-0043", "employee_name": "Demo Driver Tumaini",
   "overall_score": 100.0, "behavior_grade": "A", "speeding_count": 0,
   "harsh_braking_count": 0, "distance_km": 3480.0, "trips_completed": 18,
   "rank_fleet": 1, "percentile_rank": 100.0}
 ],
 "needs_improvement": [
  {"driver": "DRV-2026-0042", "employee_name": "Demo Driver Zawadi",
   "overall_score": 58.0, "behavior_grade": "F", "rank_fleet": 3,
   "percentile_rank": 33.33}
 ]}
```

Each list is shortened in the sample.

### `get_fleet_average_score`

Parameters `period_type` and `date`. Returns the average overall score of the logs for that date, for example `83.0` for Monthly on 2026-11-30.

### `get_fleet_comparison_chart_data`

| Parameter | Default | Description |
|---|---|---|
| `period_type` | `Monthly` | Period type |
| `months` | `6` | How many months back |

Returns chart data: month `labels` and `datasets`, the first being the fleet average and the others individual drivers.

```json
{"labels": ["Sep 2026", "Oct 2026", "Nov 2026"],
 "datasets": [
   {"name": "Fleet Average", "values": [85.5, 84.25, 83.0], "chartType": "line"},
   {"name": "Demo Driver Imani", "values": [85.0, 82.0, 78.0], "chartType": "line"}
 ]}
```

## Chart methods

These methods are in `coale_fleet.fleet_management.api.driver_behavior_charts.` and feed the dashboard charts.

| Method | Parameters | Result |
|---|---|---|
| `get_event_type_distribution_chart_data` | `period_type`, `months` | `{"labels": [event types], "values": [counts]}` |
| `get_behavior_grade_distribution_chart_data` | `period_type`, `months` | `{"labels": ["A", "B", "C", "D", "F"], "values": [counts]}` |
| `get_dashboard_summary` | none | Headline figures for the dashboard |

These methods count every driver's data in the period, so their results are not reproduced here.

## Monthly performance report

`coale_fleet.fleet_management.api.driver_performance_reports.generate_monthly_driver_performance_report(month=None)` builds the monthly summary of all drivers: event counts, improvement areas and coaching recommendations. It is scheduled monthly and covers the previous month when you do not pass `month`.

> **Unverified:** The monthly report was not run to completion on the verification site because it covers every driver. Calling its helper functions with a demonstration driver did not return a result, so the output is not shown here.

## Related coaching functions

`recommend_coaching(driver_name, period_log_name)` and `create_coaching_from_performance_review(review_name)` in `coale_fleet.fleet_management.api.coaching_workflow` suggest and create a [Coaching Session](../reference/coaching-session.md) from a log or a review. They are used by [Driver Performance Review](../reference/driver-performance-review.md) when **Coaching Required** is ticked.

## Export and scheduling

Method results are JSON, so you can load them into a spreadsheet or BI tool. The monthly report is scheduled by the app; the daily log job and the performance-decline check run every day.

## See also

- [Driver Behavior Log](../reference/driver-behavior-log.md) and [Driver Performance Review](../reference/driver-performance-review.md)
- [Driver Badge](../reference/driver-badge.md)
- [Driver behavior and coaching workflow](../workflows/driver-behavior-and-coaching.md)
