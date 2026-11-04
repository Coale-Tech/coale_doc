---
title: Standby Pool
order: 100
---

A **Standby Pool** lists guards who are on call for one company, date and (optionally) site and shift. When a [Guard Deployment](guard-deployment.md) has a no-show or a gap, the supervisor assigns a standby guard to it; the pool then records which guard went where.

![Standby Pool form with two Available guards](../images/standby-pool-01-form.png)

![Standby Pool after one guard was assigned: the first guard now shows Deployed](../images/standby-pool-02-form.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Company** | `company` | Link | Yes | Company the pool belongs to; also part of the document name. |
| **Client Site** | `client_site` | Link |  | Optional. When set, the pool is meant for that site; no code restricts assignments to it. |
| **Date** | `date` | Date | Yes | Day the pool is valid for. `get_standby_guards` returns the pools of today (or the date passed). |
| **Shift Type** | `shift_type` | Link |  | Optional shift the pool covers; part of the document name. |
| **Guards** | `guards` | Table |  | The standby guards. See [Standby Guard](standby-guard.md). |

Sections on the form, in order: **Guards**.

## Naming, type and linked DocTypes

Named by the format `STBY-{company}-{date}-{shift_type}`. Submittable: no. Track changes: off. Default sort: `date` DESC.

Child table: [Standby Guard](standby-guard.md) (`guards`). Links to the stock **Company**, **Shift Type** and to [Client Site](client-site.md). The grid is editable.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Ops Manager | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Site Supervisor | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Country Manager | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Regional Director | Yes |  |  |  | Yes |  |  |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**Assigning a guard** (`StandbyPool.assign_guard(guard_row_name, deployment_name)`, whitelisted; called by `api.mobile.assign_standby_guard`):
1. The row must exist (`Guard row not found`) and have status `Available` (`{0} is not available`, with the guard's name).
2. The deployment must be `Scheduled` or `No-Show`; otherwise `Cannot assign to deployment in '{0}' status. Only Scheduled or No-Show deployments can receive replacements.`
3. If the deployment has no **Planned Employee**, it is set to the deployment's current employee. The deployment's `employee` becomes the standby guard, `replacement_reason` becomes `Sick Replacement` **only if it is empty** (on a roster-generated deployment it is already `No Change`, so it stays `No Change`), the status is set to `Scheduled` and the deployment is saved. Saving makes `is_replacement` 1 because the employee now differs from the planned one.
4. The standby row gets status `Deployed` and **Deployed To** the deployment, the pool is saved, and `Assigned {0} to {1}` is shown.

Approval of the replacement is a separate step: `api.reports.approve_replacement(deployment_name)` sets `supervisor_approved`, `approved_by` and `approved_at` on the deployment, and throws `This deployment is not a replacement` otherwise.

**Mobile API.** `create_standby_pool(company, date, guards, client_site, shift_type)` creates a pool; each guard is added as `Available` with optional skills. `get_open_deployments` lists today's `Scheduled` and `No-Show` deployments that may need a replacement.

## Related pages

- [Standby Guard](standby-guard.md)
- [Guard Deployment](guard-deployment.md)
- [Standby and replacement](../workflows/standby-and-replacement.md)
- [No-show and coverage detection](../workflows/no-show-and-coverage-detection.md)
