---
title: Accidents, damage and claims
order: 100
---

Record an accident, assess the damage, claim from the insurer and follow the claim to settlement, so that the unrecovered cost ends up on the vehicle.

## Prerequisites

- The vehicle and the driver exist, and the vehicle has its insurance company and policy number filled in.
- Fleet Manager or System Manager [role](../getting-started/roles-and-permissions.md).
- Optional: the [Trip](../reference/trip.md) the vehicle was on.

## Steps

### 1. Report the accident

Open **Fleet Maintenance > Accidents & Claims > Fleet Accident Report** and add a new [Fleet Accident Report](../reference/fleet-accident-report.md). Choose the vehicle and the driver, set the accident date, the severity and the status, and untick **Vehicle Driveable** when the vehicle cannot continue.

![New accident report with vehicle, driver, company, accident date, severity and status](../images/accidents-damage-and-claims-01-new-report-a.png)

Describe what happened, add the driver's statement, the weather and road conditions, and attach photos.

![Incident details, police report and photos of the new report](../images/accidents-damage-and-claims-01-new-report-b.png)

Save. The report is named `ACC-<year>-<number>`.

### 2. Create the damage assessment

On the saved report, choose **Actions > Create Damage Assessment**. The app shows `Damage Assessment {0} created`.

![Accident report with the Create Damage Assessment action](../images/accidents-damage-and-claims-02-create-assessment.png)

Open the [Fleet Damage Assessment](../reference/fleet-damage-assessment.md), add a row per damaged component with its description and estimated repair cost, tick **Needs Replacement** where it applies, give your repair recommendation and set the status to Completed.

![Completed assessment with three damage items and a total estimated cost of 165,000](../images/accidents-damage-and-claims-03-assessment.png)

### 3. Create the insurance claim

On the completed assessment, choose **Actions > Create Insurance Claim**. The app shows `Insurance Claim {0} created`.

![Completed assessment with the Create Insurance Claim action](../images/accidents-damage-and-claims-04-create-claim.png)

Open the [Fleet Insurance Claim](../reference/fleet-insurance-claim.md). It already holds the insurer, the policy number and the claim amount. Enter the insurer's claim number and the filing date and set the status to Filed. When the insurer responds, enter the assessed amount, the settlement amount, the date, the reference and the excess, set the status to Settled and submit the claim.

![Settled claim with settlement details and the unrecovered cost of 40,000](../images/accidents-damage-and-claims-05-claim.png)

### 4. Submit the report

Return to the accident report and submit it. It now links to the assessment and the claim.

![Submitted accident report with its status and links](../images/accidents-damage-and-claims-06-submitted-report.png)

### 5. Review the figures

Open the [Accident Claims Summary](../reports/accident-claims-summary.md) to compare the claimed, settled and unrecovered amounts per accident.

## What happens in the background

- Creating the assessment links it to the report. Creating the claim copies the vehicle's insurance company and policy number and sets the claim amount to the total estimate.
- Submitting a Settled claim adds the unrecovered cost to the vehicle's total accident cost. Unrecovered cost is the claim amount minus the settlement plus the excess, never below zero. For the claim above, 165,000 - 140,000 + 15,000 = 40,000.
- When a new report is linked to a trip and **Vehicle Driveable** is unticked, the app also creates a [Trip Breakdown](../reference/trip-breakdown.md) and a work order for the trip.

> **Unverified:** The breakdown and work order created from an undriveable vehicle were not run on the verification site, because no demonstration vehicle had a trip in progress. The reports shown here have no linked trip.

## Verify

- The accident report has links to the assessment and the claim.
- The claim shows Settled and the expected unrecovered cost.
- The vehicle's total accident cost has increased by the unrecovered cost.
- The accident appears in the summary report with the same figures.

## Common errors

| Message | What to do |
|---|---|
| `Linked trip must be In Progress or Breakdown` | Link a trip that is In Progress or in Breakdown, or leave the field empty. |
| `Damage Assessment already exists: {0}` | Open the existing assessment instead of creating another one. |
| `Insurance Claim already exists: {0}` | Open the existing claim. |
| `Settlement amount exceeds claim amount by more than 10%` | Check the settlement amount. The claim still saves. |

## See also

- [Fleet Accident Report](../reference/fleet-accident-report.md), [Fleet Damage Assessment](../reference/fleet-damage-assessment.md) and [Fleet Insurance Claim](../reference/fleet-insurance-claim.md)
- [Accident Claims Summary](../reports/accident-claims-summary.md)
- [Fleet work orders](../reference/fleet-work-order.md)
