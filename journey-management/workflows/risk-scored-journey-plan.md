---
title: Risk-scored Journey Plan
order: 10
---

This page walks through planning a journey, submitting it, and what the system does the moment you submit: it scores the journey and records a Risk Assessment. It is the first process of the app; everything else (approval, check-ins, incidents) hangs off the Journey Plan created here.

## Goal

A submitted [Journey Plan](../reference/journey-plan.md) with an overall risk score and rating, and a submitted [Risk Assessment](../reference/risk-assessment.md) linked to it. If the rating is High or Extreme, a Risk Treatment Plan can then be recorded.

## Prerequisites

- The roles in [Roles and permissions](../getting-started/roles-and-permissions.md): to create and submit a Journey Plan the user needs **System Manager** or **TRM Manager** (the two roles with Create and Submit on the DocType). Other roles read only.
- A [Travel Policy](../reference/travel-policy.md) saved with weights and thresholds (created with defaults on install).
- For a meaningful score: [Destination Risk Profiles](../reference/destination-risk-profile.md) for the destinations and [Traveler Profiles](../reference/traveler-profile.md) for the travellers. Without them the score falls back to fixed values (see step 4).
- A Customer and, for each client traveller, a Contact. For security team members, Employees.

## Steps

### 1. Open a new Journey Plan

**Journey Management workspace → Journey Plan → Add Journey Plan**, or `/app/journey-plan/new`. The list view looks like this:

![Journey Plan list](../images/journey-plan-09-list.png)

### 2. Fill in the journey

![Journey Plan form, top part](../images/journey-plan-01-form.png)

| Field | What to enter |
|---|---|
| Customer (required) | The client. |
| Purpose of Travel | One of Business Meeting, Site Visit, Relocation, Conference, Emergency Extraction, Other. |
| Departure Date / Return Date (required) | Date and time. |
| Check-in Frequency | Hourly, Every 4 Hours, Daily or Custom. Read by the check-in job and by the reports; see [Scheduled check-ins and geofences](./scheduled-check-ins-and-geofences.md). |
| Client Travelers | One row per traveller: **Contact** (required), **Traveler Profile**, Role in Journey. The profile drives the traveller score. |
| Security Team | One row per team member: **Employee** (required), Team Role (required). A team member who is linked to a user can check in; see [Roles and permissions](../getting-started/roles-and-permissions.md#the-journey-access-rule-used-by-the-api). |
| Destinations | One row per stop: **Country** (required), City, Arrival Date and Departure Date (required), and **Destination Risk Profile**, which provides the destination score. |
| Transportation Legs | From, To, Mode (required), carrier, booking reference, times. |
| Accommodation | Destination (required), provider, address, dates. The provider text is what the [Vendor Performance](../reports/vendor-performance.md) report matches; see [Vendor management](./vendor-management.md). |

![Journey Plan form, lower part](../images/journey-plan-02-form-part-2.png)

The **Title** is generated on every save as `<customer> - <first destination's city, or country if no city> - <departure date>` (for example `DOCS Nimbus Logistics Ltd - Kisumu - 2026-11-04`). You cannot edit it.

### 3. Set the three status fields

A Journey Plan has three independent status fields: **Journey Status** (default Pre-Journey), **Approval Status** (default Draft) and **Status** (default Draft, shown in the Tracking section). Nothing copies a value from one to another and, once the document is submitted, they cannot be edited on the form. Set them before you submit, or use a workflow. Which part of the app reads which is on [Status Field Model](../developer/status-fields.md); in short:

- check-ins and the overdue job require `journey_status = In-Progress`;
- the Command Center, the Compliance Dashboard and two reports require `status = In Progress`;
- approval (if you import the workflow) drives `approval_status`.

For a journey to appear everywhere as live, set both **Journey Status** to `In-Progress` and **Status** to `In Progress` before you submit.

### 4. Save and submit

Click **Save**, then **Submit**. On submit the app runs `JourneyPlan.on_submit`, which creates the Risk Assessment and shows a blue message: `Risk Assessment <name> created automatically. Overall rating: <rating>`.

![Risk Assessment created by the submit](../images/risk-assessment-01-form.png)

### 5. Read the result

Reload the Journey Plan. **Overall Risk Rating** and **Risk Assessment** (link) are filled in. Open the Risk Assessment to see the three scores. The list shows every assessment:

![Risk Assessment list](../images/risk-assessment-03-list.png)

### 6. For High or Extreme: record a Risk Treatment Plan

When the rating is High or Extreme the assessment has **Risk Treatment Required** ticked. Nothing creates the plan automatically and nothing blocks the journey if you do not. Create one at **Journey Management → Risk Treatment Plan → Add**: choose the Journey Plan and Risk Assessment, add Treatment Actions (Action, Responsible Person, Deadline, Status), set the Residual Risk Rating, and submit it. Submitting writes the plan's name into the Journey Plan's **Risk Treatment Plan** field.

![Risk Treatment Plan](../images/risk-treatment-plan-01-form.png)

## What happens in the background

`JourneyPlan._create_risk_assessment` (in `journey_plan.py`), once, on submit:

1. Reads the Travel Policy: destination weight (default 0.6), traveller weight (default 0.4), thresholds 20, 40, 60, 80. A value of 0 or empty falls back to the default.
2. **Destination score.** For every destination row with a Destination Risk Profile: average of the six sub-scores (infrastructure inverted as `11 - score`, empty or 0 sub-scores skipped) times 10. The journey's destination score is the average over those rows. If no row has a profile: **50.0**.
3. **Traveller score.** For every client traveller with a profile: base of the threat profile (Standard 10, Elevated 30, High-Profile 50, VIP 70) plus the profile's risk score modifier. The journey's traveller score is the **maximum**. If none has a profile: **10.0**.
4. `overall = destination × weight + traveller × weight`, then the rating: below 20 Low, below 40 Moderate, below 60 Medium, below 80 High, otherwise Extreme.
5. Inserts and submits a Risk Assessment (`assessed_by` is the submitting user, **Risk Treatment Required** is ticked for High and Extreme) and writes `risk_assessment` and `overall_risk_rating` to the Journey Plan.

The full algorithm and the arithmetic are on [Risk scoring algorithm](../developer/risk-scoring.md). Scoring runs only on submit. Changing a profile or the policy afterwards does not change an existing assessment; cancel and amend the journey to re-score.

### Worked example (sandbox)

`JG-JP-2026-00021`: destination profile `Kenya-Kisumu` (sub-scores 4, 4, 5, 5, 4 and infrastructure 5, so 28 / 6 = 4.667, destination score 46.67); travellers Otieno Odhiambo (Elevated + 5 = 35) and Wanjiru Mwangi (Standard = 10), traveller score 35. Overall = 46.67 × 0.6 + 35 × 0.4 = **42.0**, rating **Medium**. The stored Risk Assessment `JG-RA-2026-00034` holds exactly these values.

## Verify

- The Journey Plan shows a rating and a Risk Assessment link.
- **Journey Management → Risk Assessment** lists the assessment with docstatus Submitted.
- Run the [Journey Risk Summary](../reports/journey-risk-summary.md) report; the journey appears with its rating and score.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| No **Add Journey Plan** button | The user has no Create right on Journey Plan | Only System Manager and TRM Manager have it; see [Roles and permissions](../getting-started/roles-and-permissions.md) |
| The score looks too round (rating from 50.0 destination and 10.0 traveller) | No destination row has a profile, or no traveller has a profile | Link a Destination Risk Profile on each destination row and a Traveler Profile on each traveller row, then cancel and amend |
| The rating does not move after you edited a profile | Scoring runs once, on submit | Cancel and amend the journey |
| The assessment and the journey disagree with the Travel Policy | Policy changed after submit | Same as above |
| A weight set to 0 is ignored | `0` is treated as empty and replaced by the default | Use a very small non-zero weight |
| Journey is not in the Command Center or reports as live | The three status fields differ | Set both Journey Status and Status; see [Status Field Model](../developer/status-fields.md) |
| Saving the Travel Policy fails | Weights must sum to 1.0 (tolerance 0.01) and thresholds must ascend | Messages: `Destination Risk Weight and Traveler Risk Weight must sum to 1.0`, `Risk thresholds must be in ascending order: Low < Moderate < Medium < High`; see [Travel Policy](../reference/travel-policy.md) |
| The destination scores keep changing | The Mock provider rewrites every profile nightly | See [Destination risk intelligence](./destination-risk-intelligence.md) |

## Related pages

- [Reference index](../reference/README.md)
- [Risk-tiered approval](./risk-tiered-approval.md)
- [Scheduled check-ins and geofences](./scheduled-check-ins-and-geofences.md)
- [Journey Risk Summary](../reports/journey-risk-summary.md)
