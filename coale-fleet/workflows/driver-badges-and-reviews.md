---
title: Driver badges and reviews
order: 80
---

Recognise safe and smooth driving with badges, award them automatically or by hand, and use the results in a driver's performance review.

## Prerequisites

- Active [drivers](../reference/driver.md) with behaviour logs; see [Driver behaviour and coaching](driver-behavior-and-coaching.md).
- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).

## Steps

### 1. Define a badge

Open **Driver Performance > Driver Badge** and add a [Driver Badge](../reference/driver-badge.md). Give it a name and a type, then set the award criteria: the required score, the number of days or events, the achievement type, the comparison and the period. At least one of score, days or events is required.

![New badge with type, criteria, achievement type and period](../images/driver-badges-and-reviews-02-new-badge-a.png)

Set the display order and choose whether the badge shows on the leaderboard and is active. An inactive badge cannot be awarded.

![Display settings with order, leaderboard and active switches](../images/driver-badges-and-reviews-02-new-badge-b.png)

Save. The list shows your badges by type.

![Driver Badge list with two demonstration badges](../images/driver-badges-and-reviews-01-badges.png)

![Saved badge with description and award criteria](../images/driver-badges-and-reviews-03-badge-a.png)

### 2. Award a badge

The daily job awards the built-in badges when a driver qualifies. To award a badge yourself, open **Driver Performance > Driver Achievement**, add a [Driver Achievement](../reference/driver-achievement.md), choose the driver and the badge, set the awarded date and enter the score, streak or event count that qualified the driver.

![New achievement with driver, badge, awarded date and score](../images/driver-badges-and-reviews-04-new-achievement-a.png)

Add a description and notes, and set an expiry date when the badge expires.

![Description, notes and expiry of the achievement](../images/driver-badges-and-reviews-04-new-achievement-b.png)

### 3. See who holds a badge

The Driver Achievement list shows each award with its badge and driver.

![Driver Achievement list with three awards of the demonstration badges](../images/driver-badges-and-reviews-05-achievements.png)

### 4. Use the results in a review

Open the driver's [Driver Performance Review](../reference/driver-performance-review.md). It shows the score, the fleet average, the percentile rank and the counts for the period.

![Review with scores, metrics and event counts for the period](../images/driver-badges-and-reviews-06-review-a.png)

Further down, the comparison with the previous period, your recommendations and whether coaching is required.

![Comparison, recommendations and coaching flag of the review](../images/driver-badges-and-reviews-06-review-b.png)

Submit the review and continue with a coaching session as described in [Driver behaviour and coaching](driver-behavior-and-coaching.md).

## What happens in the background

- The daily job `check_and_award_badges` checks each active driver against nine built-in rules (for example Perfect Score, Safe Driver and Road Master) and creates a Driver Achievement when the driver qualifies. Badges are created the first time a rule needs them.
- A driver cannot receive the same badge twice within 30 days.
- Saving a badge refreshes **Total Awarded** and **Current Holders** from its achievements.

> **Unverified:** The daily badge job was not run on the verification site, because it processes every live driver. The **Recipients** table of a badge was not filled on the verification site, so use the Driver Achievement list to see who holds a badge.

## Verify

- The Driver Achievement list shows the new award.
- The badge is Active and shown on the leaderboard if you chose so.

## Common errors

| Message | What to do |
|---|---|
| `Please set at least one award criterion (Score, Days, or Events)` | Fill in the required score, days or events. |
| `Badge {0} is not active` | Tick **Active** on the badge. |
| `This badge was already awarded to this driver in the last 30 days` | Wait until 30 days have passed, or award a different badge. |

## See also

- [Driver Badge](../reference/driver-badge.md), [Driver Achievement](../reference/driver-achievement.md) and [Driver Performance Review](../reference/driver-performance-review.md)
- [Driver performance and behavior reports](../reports/driver-performance-and-behavior-reports.md)
