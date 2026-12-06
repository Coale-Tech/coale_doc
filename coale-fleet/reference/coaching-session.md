---
title: Coaching Session
order: 275
---

A Coaching Session records a meeting between a coach and a driver: why it was held, what was discussed, the actions agreed and the outcome. Submitting it creates a To Do for each open action item.

![Coaching Session with driver, coach, topic and session details](../images/coaching-session-01-form-a.png)

![Discussion, action items and follow-up sections of the coaching session](../images/coaching-session-01-form-b.png)

![Goals, outcome and improvement plan sections](../images/coaching-session-01-form-c.png)

- DocType: `Coaching Session` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Title field: `driver`.
- Linked DocTypes: [Driver](driver.md), Vehicle, User, [Driver Performance Review](driver-performance-review.md), [Coaching Action Item](coaching-session.md).

## Fields to choose from

| Field | Values |
|---|---|
| Session Type | Performance Review, Incident Debrief, Safety Coaching, Efficiency Training, Remedial Coaching, Recognition |
| Status | Scheduled, In Progress, Completed, Cancelled, Driver No-Show |
| Primary Topic | Speeding, Harsh Braking, Harsh Acceleration, Fuel Efficiency, Idling, Safety Violation, General Performance |
| Session Outcome | Goals Met, Improvement Shown, Further Training Needed, No Improvement |

## Validation

- The driver must be Active: `Driver {0} is not active. Cannot create coaching session.`
- The follow-up date cannot precede the session: `Follow-up date cannot be before session date`.

## What submit does

- Updates the driver's last coaching date.
- Creates a To Do for each action item that is not Completed: priority High for Remedial Coaching and Medium for the other session types. The To Do goes to the person in **Assigned To**.
- Cancelling the session cancels its open To Dos.

Action items have an action, an assignee, a target date, a status of Pending, In Progress or Completed, and notes.

> **Unverified:** The drop-down lists in the Desk form, the follow-up date check and submit could not be completed on the verification site, so a submitted session with its To Dos is not shown here. A session was created and saved as a draft; the behaviour above is described from the application source.

![Coaching Session list](../images/coaching-session-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | Yes | Series used to name the session. Options: `CS-.YYYY.-.####`. Default `CS-.YYYY.-.####`. |
| **Driver Information** | | Section | | |
| Driver | `driver` | Link | Yes | Driver coached. Must be Active. Links to [Driver](driver.md). Shown in list view. |
| Vehicle | `vehicle` | Link |  | Vehicle the driver normally uses. Links to Vehicle. |
| Coach | `coach` | Link | Yes | User who gives the coaching. Links to User. |
| Session Date | `session_date` | Datetime | Yes | Date and time of the session. Default `Today`. |
| Session Type | `session_type` | Select | Yes | Kind of session. Options: `Performance Review\nIncident Debrief\nSafety Coaching\nEfficiency Training\nRemedial Coaching\nRecognition`. |
| Status | `status` | Select |  | Progress of the session. Options: `Scheduled\nIn Progress\nCompleted\nCancelled\nDriver No-Show`. Default `Scheduled`. Shown in list view. |
| Performance Review | `performance_review` | Link |  | Driver Performance Review that triggered the session. Links to [Driver Performance Review](driver-performance-review.md). |
| **Session Topics** | | Section | | |
| Primary Topic | `primary_topic` | Select | Yes | Main subject. Options: `Speeding\nHarsh Braking\nHarsh Acceleration\nFuel Efficiency\nIdling\nSafety Violation\nGeneral Performance`. |
| Secondary Topics | `secondary_topics` | Text |  | Other subjects. |
| Current Behavior Score | `behavior_score` | Float |  | Driver score at the time. Read-only. |
| Concerns Discussed | `concerns_discussed` | Text |  | Concerns raised. |
| **Session Content** | | Section | | |
| Discussion Summary | `discussion_summary` | Text Editor |  | Summary of the discussion. |
| Driver Feedback | `driver_feedback` | Text |  | What the driver said. |
| Coach Notes | `coach_notes` | Text Editor |  | Private notes of the coach. |
| Action Items | `action_items` | Table |  | Tasks agreed with the driver. Open items become ToDos on submit. Child table of [Coaching Action Item](coaching-session.md). |
| **Follow Up** | | Section | | |
| Follow Up Required | `follow_up_required` | Check |  | Tick to plan a follow-up. Default `0`. |
| Follow Up Date | `follow_up_date` | Date |  | Follow-up date. Must not be before the session date. |
| Follow Up Notes | `follow_up_notes` | Small Text |  | Notes for the follow-up. |
| Goals Set | `goals_set` | Text |  | Goals agreed. |
| **Session Outcome** | | Section | | |
| Session Outcome | `session_outcome` | Select |  | Result of the session. Options: `Goals Met\nImprovement Shown\nFurther Training Needed\nNo Improvement`. |
| Improvement Plan | `improvement_plan` | Text |  | Plan for improvement. |
| Next Session Date | `next_session_date` | Date |  | Date of the next session. |
| Supporting Documents | `documents` | Text |  | References to documents shared. |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Coaching Session](coaching-session.md). Read-only. |

### Action items

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Action Item | `action` | Small Text | Yes | What must be done. Shown in list view. |
| Assigned To | `assigned_to` | Link |  | User responsible. Links to User. Shown in list view. |
| Target Date | `target_date` | Date |  | Due date. Shown in list view. |
| Status | `status` | Select |  | Pending, In Progress or Completed. Items not Completed become ToDos. Options: `Pending`, `In Progress`, `Completed`. Default `Pending`. Shown in list view. |
| Notes | `notes` | Small Text |  | Notes. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes | Yes |  |  | Yes | Yes |

Action items: access follows the parent document.

## See also

- [Driver Performance Review](driver-performance-review.md) and [Driver Behavior Log](driver-behavior-log.md)
- [Driver](driver.md)
- [Driver behavior and coaching workflow](../workflows/driver-behavior-and-coaching.md)
