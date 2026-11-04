---
title: Deployment logging and readiness
order: 30
---

A **K9 Deployment** records one operational use of a dog: where, when, by which handler, what was found. Submitting it updates the dog's statistics. Before a deployment can be saved the dog must be fit to deploy; this "readiness guard" is enforced in the controller. References: [K9 Deployment](../reference/k9-deployment.md), [K9 Unit Readiness report](../reports/k9-unit-readiness.md), [K9 Deployment Statistics report](../reports/k9-deployment-statistics.md).

## 1. Log a deployment

Open **K9 Operations** > **K9 Deployment** > **New**. Name series `DEP-.YYYY.-.#####`.

| Field | Required | Notes |
|-------|----------|-------|
| K9 Profile | Yes | |
| Handler | Yes | Employee |
| Start Date Time | Yes | Default now |
| Deployment Type | Yes | Patrol, Traffic Stop, Building Search, Area Search, Narcotic Detection, Explosive Detection, Tracking, Evidence Search, Crowd Control, Other |
| Location | Yes | |
| End Date Time | No | Leave empty for an open deployment |
| Outcome | No | Successful Detection, No Detection, Apprehension, Evidence Found, Canceled, Other |
| Positive Alerts | No | Added to the dog's total on submit |
| Use of Force, Bite Incident | No | Check boxes; either one sets Incident Report Required |
| Incident Number | No | Free text reference |
| Detections | No | Table of items found: Item Type (Narcotic, Explosive, Currency, Firearm, Contraband, Article), Description, Quantity, Estimated Value, Location Found |

![Deployment form](../images/deployments-and-readiness-02-deployment-form.png)

On save the controller:

1. Rejects the dog if its status makes it unavailable (see the guard below).
2. Calculates **Duration (minutes)** from start and end (zero or more, never negative).
3. Sets **Incident Report Required** to 1 when Use of Force or Bite Incident is ticked, otherwise 0. It does not create the report; create it from [Incident reports](incident-reports-and-court-pack.md).

**Submit** adds 1 to the profile's Total Deployments and adds Positive Alerts to Total Positive Alerts. **Cancel** subtracts them again.

![Deployment list](../images/deployments-and-readiness-01-deployment-list.png)

## 2. The readiness guard

Deployments are blocked for these profile statuses:

| Profile status | Message |
|----------------|---------|
| Medical Leave | `K9 is on Medical Leave and cannot be deployed. Please create a new deployment after medical clearance.` |
| Retired | `K9 is Retired and cannot be deployed.` |
| Deceased | `K9 is Deceased and cannot be deployed.` |

Reproduced on the sandbox:

![Medical Leave guard](../images/deployments-and-readiness-05-readiness-guard-error.png)

![Retired guard](../images/deployments-and-readiness-06-retired-guard-error.png)

Light Duty, In Training and Transferred are not blocked by the deployment controller. Certification status is not checked either: a dog with an Expired certification can still be deployed.

## 3. Unit readiness

The **K9 Unit Readiness** report (K9 Management workspace, **Reports**) summarises how many dogs are available. The API `get_unit_readiness_dashboard` (`k9sms.k9_management.api`) counts Active and Light Duty dogs as ready for deployment and returns the ready percentage, certification counts by status (Valid, Expiring Soon, Expired, submitted only) and vehicle counts (Active vehicles and those with maintenance due within 30 days). Each call is written to the audit log as `unit_readiness_access`.

![Unit Readiness report](../images/deployments-and-readiness-03-unit-readiness-report.png)

On the sandbox `get_unit_readiness_dashboard` returned total 7, active 4, ready for deployment 4, readiness 57.13 percent.

## 4. Deployment statistics

![Deployment Statistics report](../images/deployments-and-readiness-04-deployment-statistics.png)

## Mobile API

`start_deployment` and `end_deployment` (POST, `k9sms.k9_management.api`) are rate limited to 200 requests per hour per user, require one of the mobile roles ([Roles and permissions](../getting-started/roles-and-permissions.md)) and log `deployment_started` / `deployment_ended` to the audit log.

| Endpoint | Behaviour |
|----------|-----------|
| `start_deployment` | Body fields `k9_profile`, `deployment_type`, `location`, optional `notes`. Requires the caller to have access to the dog and the dog's status to be Active or Light Duty (`K9 is not available for deployment`). Inserts a draft Deployment with start time now and Handler set to the logged-in **user name**; because Handler is a link to Employee, this only validates when the user name is also an Employee ID |
| `end_deployment` | Body field `deployment` plus optional `outcome`, `incident_details`, `use_of_force`, `bite_incident`. Sets the end time to now, calculates the duration, saves and **submits** the deployment, and returns `duration_minutes` |

The **K9 Unit Readiness** report is a Query Report on K9 Profile, visible to K9 System Manager, K9 Unit Commander, K9 Training Supervisor and K9 Auditor; it lists each dog with its status, current handler and counts of Valid and Expiring certifications.

## Troubleshooting

| Symptom | Cause |
|---------|-------|
| `Deployment Type cannot be "..."` | A value outside the option list; the Select is validated on save |
| Statistics did not change | The deployment is still a draft; only Submit updates the profile |
| Handler cannot see the dog | See [Roles and permissions](../getting-started/roles-and-permissions.md) |
