---
title: Driver Achievement
order: 285
---

A Driver Achievement records that a driver earned a [Driver Badge](driver-badge.md) on a date, with the score or streak that qualified them. The daily badge job creates them, and you can add one by hand.

![Driver Achievement with driver, badge, date and qualifying score](../images/driver-achievement-01-form-a.png)

![Description, notes and expiry of the achievement](../images/driver-achievement-01-form-b.png)

- DocType: `Driver Achievement` (module Fleet Management), standard.
- Naming: `ACH-.YYYY.-.#####`.
- Title field: `badge`.
- Linked DocTypes: [Driver](driver.md), [Driver Badge](driver-badge.md).

## Validation

- The badge must be active: `Badge {0} is not active`.
- A driver cannot receive the same badge twice within 30 days: `This badge was already awarded to this driver in the last 30 days`.

An achievement is saved, not submitted, and cannot be cancelled. Only a System Manager can delete one.

Fields such as **Previous Best** and **Improvement Amount** record how far a driver moved; **Badge Expires** and **Expiry Date** record a time limit for badges that expire.

![Driver Achievement list for demonstration drivers](../images/driver-achievement-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Driver | `driver` | Link | Yes | Driver who earned the badge. Links to [Driver](driver.md). Shown in list view. |
| Badge | `badge` | Link | Yes | Driver Badge awarded. Must be active. Links to [Driver Badge](driver-badge.md). Shown in list view. |
| Awarded Date | `awarded_date` | Datetime | Yes | When it was awarded. Default `Today`. |
| Achievement Type | `achievement_type` | Select |  | Type copied from the badge. Options: `Single Event`, `Streak`, `Average`, `Milestone`, `Improvement`. |
| **Achievement Metrics** | | Section | | |
| Score Achieved | `score` | Float |  | Score that earned it. |
| Days Streak | `days_streak` | Int |  | Streak length. Default `0`. |
| Events Count | `events_count` | Int |  | Event count. Default `0`. |
| Previous Best | `previous_best` | Float |  | Previous best score. |
| Improvement Amount | `improvement_amount` | Float |  | Improvement over the previous best. |
| **Details** | | Section | | |
| Description | `description` | Text |  | Description of the achievement. |
| Notes | `notes` | Text |  | Notes. |
| **Expiration** | | Section | | |
| Badge Expires | `badge_expires` | Check |  | Tick if the award expires. Default `0`. |
| Expiry Date | `expiry_date` | Date |  | Expiry date. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

## See also

- [Driver Badge](driver-badge.md)
- [Driver](driver.md) and [Driver Behavior Log](driver-behavior-log.md)
- [Driver badges and reviews workflow](../workflows/driver-badges-and-reviews.md)
