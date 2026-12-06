---
title: Driver Badge
order: 280
---

A Driver Badge is a recognition that drivers earn for safe, smooth or consistent driving. It defines the criteria (score, days or events), the period it is judged over, its icon and whether it appears on the leaderboard.

![Driver Badge with type, criteria and leaderboard settings](../images/driver-badge-01-form-a.png)

![Recipients table of the badge](../images/driver-badge-01-form-b.png)

- DocType: `Driver Badge` (module Fleet Management), standard.
- Naming: `format:BADGE-{#####}`.
- Title field: `badge_name`.
- Linked DocTypes: [Badge Recipient](driver-badge.md).

## Defining a badge

- **Badge Type**: Safety, Efficiency, Consistency, Improvement or Milestone.
- **Achievement Type**: Single Event, Streak, Average, Milestone or Improvement.
- **Comparison**: Absolute, or Relative to Fleet. **Period**: Daily, Weekly or Monthly.
- Set at least one of **Required Score**, **Required Days** or **Required Events**. Otherwise saving gives `Please set at least one award criterion (Score, Days, or Events)`.
- **Display Order**, **Show on Leaderboard** and **Active** control how the badge is listed. An inactive badge cannot be awarded.

Saving an existing badge refreshes **Total Awarded** and **Current Holders** from its [Driver Achievements](driver-achievement.md).

## How badges are awarded

The daily job `check_and_award_badges` checks every active driver against the built-in rules and creates a [Driver Achievement](driver-achievement.md) when a driver qualifies. Badges are created on demand the first time a rule needs them.

| Badge | Rule |
|---|---|
| Perfect Score | A log with a score of 100 |
| Safe Driver | 30-day average of daily scores of 95 or more |
| Smooth Operator | No harsh braking or acceleration and a 7-day average of 90 or more |
| Month Clean | A Monthly log with no speeding, harsh braking or harsh acceleration |
| Fuel Saver | Fuel score of 90 or more and a 30-day fuel average of 90 or more |
| Consistent Performer | Three Monthly logs graded A |
| Century Club | 100-day average of 90 or more |
| Road Master | At least 10,000 km and a score of 80 or more |
| Most Improved | Monthly score gain of 20 or more |

You can also award a badge by creating a Driver Achievement yourself. The helper `award_badge_to_driver(badge_name, driver_name, score, days_streak)` does the same from code; it returns `Badge already awarded recently` when the driver received the badge in the last 30 days.

> **Unverified:** The **Recipients** table (Badge Recipient: driver, awarded date, current streak, expiry) is not filled by the app on the verification site, and **Total Awarded** stays 0. Use the Driver Achievement list to see who holds a badge.

![Driver Badge list](../images/driver-badge-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Badge Name | `badge_name` | Data | Yes | Name of the badge. Shown in list view. |
| Badge Type | `badge_type` | Select | Yes | Group of the badge. Options: `Safety`, `Efficiency`, `Consistency`, `Improvement`, `Milestone`. Shown in list view. |
| Badge Icon (emoji or icon class) | `badge_icon` | Data |  | Icon text shown with the badge. |
| Description | `description` | Text |  | What the badge recognises. |
| **Award Criteria** | | Section | | |
| Required Score | `required_score` | Float |  | Score needed. |
| Required Days/Streak | `required_days` | Int |  | Days needed. |
| Required Events Count | `required_events` | Int |  | Events needed. |
| Achievement Type | `achievement_type` | Select |  | How the badge is earned. Options: `Single Event`, `Streak`, `Average`, `Milestone`, `Improvement`. |
| Comparison Type | `comparison_type` | Select |  | Compare to a fixed score or to the fleet. Options: `Absolute`, `Relative to Fleet`. |
| Period | `period` | Select |  | Log period the criteria use. Options: `Daily`, `Weekly`, `Monthly`. |
| **Award Information** | | Section | | |
| Total Awarded | `total_awarded` | Int |  | Number of awards. Updated on save. Default `0`. Read-only. |
| Current Holders | `current_holders` | Int |  | Number of drivers holding the badge. Updated on save. Default `0`. Read-only. |
| Awarded To | `awarded_to` | Table |  | Drivers holding the badge. Child table of [Badge Recipient](driver-badge.md). |
| **Display Settings** | | Section | | |
| Display Order | `display_order` | Int |  | Order on the leaderboard. Default `0`. |
| Show on Leaderboard | `show_on_leaderboard` | Check |  | Show on the leaderboard. Default `1`. |
| Active | `is_active` | Check |  | Only active badges can be awarded. Default `1`. |

### Recipients

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Driver | `driver` | Link | Yes | Driver who holds the badge. Links to [Driver](driver.md). Shown in list view. |
| Awarded Date | `awarded_date` | Date | Yes | Date awarded. Shown in list view. |
| Current Streak | `current_streak` | Int |  | Streak length in days. Default `0`. |
| Expires On | `expires_on` | Date |  | Date the badge expires. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

Recipients: access follows the parent document.

## See also

- [Driver Achievement](driver-achievement.md)
- [Driver Behavior Log](driver-behavior-log.md)
- [Driver badges and reviews workflow](../workflows/driver-badges-and-reviews.md)
