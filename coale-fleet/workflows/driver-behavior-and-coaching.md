---
title: Driver behaviour and coaching
order: 70
---

Turn telematics driving scores into a formal review for a driver and, where the score calls for it, a coaching session with agreed actions.

## Prerequisites

- Active [drivers](../reference/driver.md) with telematics data, or logs that you enter by hand.
- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).
- For emailed reviews, an email address on the driver.

## Steps

### 1. Review the behaviour logs

Open **Driver Performance** > **Driver Behavior Log**. A [Driver Behavior Log](../reference/driver-behavior-log.md) holds one driver's score for a day, a week or a month. Daily logs are created for you; monthly logs can be generated or entered by hand.

![Driver Behavior Log list showing twelve monthly logs of demonstration drivers](../images/driver-behavior-log-02-list.png)

### 2. Read a log

Open a log. The top of the form shows the driver, the log date, the period type, the overall score, the grade and the rank in the fleet. Below it you see the event counts and the component scores.

![Monthly log with overall score 78, grade C and rank 2 and the event counts below](../images/driver-behavior-and-coaching-02-monthly-log-a.png)

Further down, the distance, hours, fuel and speed figures of the period and the comparison with the previous log and the fleet average.

![Distance, hours, fuel and speed figures with the comparison to the previous log and the fleet average](../images/driver-behavior-and-coaching-02-monthly-log-b.png)

### 3. Create a performance review

Open **Driver Performance** > **Driver Performance Review** and add a new [review](../reference/driver-performance-review.md). Choose the driver, the review period and the period type, and link the behaviour log in **Generated From**. The grade and trend are filled in from the log.

![New review with driver, review period, period type and the generated-from log](../images/driver-behavior-and-coaching-03-new-review-a.png)

Enter the improvement areas, the recommendations and the coach notes. Tick **Coaching Required** when a session is needed, and set the **Follow Up Date** and **Coach Assigned**.

![Coaching recommendations section of the review](../images/driver-behavior-and-coaching-03-new-review-b.png)

The acknowledgement section records who acknowledged the review and the driver's signature.

![Acknowledgement section of the review](../images/driver-behavior-and-coaching-03-new-review-c.png)

### 4. Submit the review

Save and submit. The submitted review is final and shows the score, the fleet average, the percentile rank and the trend.

![Submitted performance review with the score, grade, rank and trend](../images/driver-behavior-and-coaching-04-submitted-review.png)

### 5. Hold the coaching session

Open **Driver Performance** > **Coaching Session** and add a [Coaching Session](../reference/coaching-session.md) for the driver. Choose the coach, the session date, the session type and the primary topic, list the topics and concerns, and link the review in **Performance Review**.

![Coaching Session in draft with driver, coach, session date and the linked review](../images/driver-behavior-and-coaching-05-coaching-session.png)

Add an action item for each agreed task and submit the session.

## What happens in the background

- On save, a log gets its grade (A from 90, B from 80, C from 70, D from 60, F below 60), the link to the previous log, the score difference, the rank and the fleet average.
- When you submit a review for a driver with an email address, the driver receives an email with the score, the grade and the fleet average. When **Coaching Required** is ticked, a coaching session is created and the follow-up date is set 30 days ahead.
- When you submit a coaching session, the driver's last coaching date is updated and a To Do is created for each action item that is not Completed.
- The daily jobs `generate_daily_driver_behavior_logs` and `check_driver_performance_decline` create the daily logs and alert on declining scores; see [Fleet alerts](fleet-alerts.md).

> **Unverified:** The scheduled generators were not run, because they process every live driver. Submitting a review for a driver with an email address, the automatic coaching session, and submitting a coaching session with its To Dos were not completed on the verification site. The behaviour above is described from the application source.

## Verify

- The review shows Submitted in the status badge.
- The driver's **Last Coaching Date** is updated after the session is submitted.
- Each open action item has a To Do for the assignee.

## Common errors

| Message | What to do |
|---|---|
| `Driver {0} is not active` | Reactivate the driver or choose another one. |
| `Overall Score must be between 0 and 100` | Correct the score. |
| `Driver {0} is not active. Cannot create coaching session.` | Choose an active driver. |
| `Follow-up date cannot be before session date` | Move the follow-up date to the session date or later. |
| `Could not auto-create coaching session: {0}` | Create the coaching session by hand from the review. |

## See also

- [Driver Behavior Log](../reference/driver-behavior-log.md), [Driver Performance Review](../reference/driver-performance-review.md) and [Coaching Session](../reference/coaching-session.md)
- [Driver performance and behavior reports](../reports/driver-performance-and-behavior-reports.md)
- [Driver badges and reviews](driver-badges-and-reviews.md)
