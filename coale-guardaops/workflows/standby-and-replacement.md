---
title: Standby pool and relief
order: 60
---

A **Standby Pool** is a list of guards held in reserve for a date and shift. When a deployment is a No-Show (or a guard is sick or on leave), a supervisor assigns an available standby guard to that deployment. The deployment keeps the originally planned guard for reporting and records who actually works.

## Goal

Create a pool for a day and shift, then fill a No-Show or scheduled gap with a standby guard.

## Prerequisites

- Employees to place in the pool.
- A deployment with status `Scheduled` or `No-Show` to cover ([No-show detection](no-show-and-coverage-detection.md)).
- Role: Ops Manager or Admin create pools; Site Supervisors read them and use the phone to assign.

## Steps

1. Open **GuardForce Operations > Scheduling > Standby Pool** (`/app/standby-pool`) and click **Add Standby Pool**. The name is built from the company, date and shift: `STBY-<company>-<date>-<shift type>`.
2. Set **Company** (required), **Date** (required), **Client Site** and **Shift Type**.
3. In **Standby Guards** add one row per guard: **Employee** (required). **Employee Name**, **GW Number** and **Guard Rank** fill themselves. Set **Status** (`Available` default, `Deployed`, `Off-Duty`) and **Skills**.
4. Save. The Desk number card **Standby Available** counts submitted pools; the pool form has no assign button.
5. To assign a guard, use the Android app: **Standby Pool** screen, pick the open deployment and the available guard. The phone calls `assign_standby_guard`.
6. The supervisor can then approve the replacement from the deployment screen on the phone or in the web app **Supervisor Dashboard** (`approve_replacement`).

![A Standby Pool](../images/standby-pool-01-form.png)

![Standby guards grid](../images/standby-guard-01-guards-grid.png)

![A pool with a deployed guard](../images/standby-pool-02-form.png)

Field details: [Standby Pool](../reference/standby-pool.md), [Standby Guard](../reference/standby-guard.md), [Guard Deployment](../reference/guard-deployment.md).

You can also call the document method directly: `StandbyPool.assign_guard(guard_row_name, deployment_name)` (whitelisted).

## What the system does

`StandbyPool.assign_guard`:

1. Finds the guard row; if its status is not `Available` it throws `<employee name> is not available`. An unknown row throws `Guard row not found`.
2. Loads the deployment; only `Scheduled` or `No-Show` deployments are accepted: `Cannot assign to deployment in '<status>' status. Only Scheduled or No-Show deployments can receive replacements.`
3. Keeps the original guard as **Planned Employee** (if empty), puts the standby guard in **Employee**, and sets the status back to `Scheduled`. It sets **Replacement Reason** to `Sick Replacement` only if none is set; the field defaults to `No Change`, so the stored value stays `No Change` ([Known issue 5](../administration/troubleshooting.md#known-issues)).
4. On deployment save, **Is Replacement** is set (employee differs from planned employee) and **Reliever** mirrors the employee.
5. Marks the pool row `Deployed` and sets **Deployed To** to the deployment, then saves the pool and shows `Assigned <employee name> to <deployment>`.

`approve_replacement(deployment_name)` sets **Supervisor Approved**, **Approved By** (the caller's Employee) and **Approved At** on a replacement deployment; on a non-replacement it throws `This deployment is not a replacement`. It also exists as an offline action.

After the assignment the replacement guard checks in against the same deployment ([Check-in and check-out](check-in-and-check-out.md)); the deployment's `employee` must match the logged-in user.

## Verify

1. The deployment shows the standby guard as **Employee**, the absent guard as **Planned Employee**, **Is Replacement** ticked, status `Scheduled`.
2. The pool row shows `Deployed` and the deployment name.
3. [Daily Reconciliation](../reports/daily-reconciliation.md) lists planned versus actual guards; [Monthly Compliance](../reports/monthly-compliance.md) counts replacements.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| `... is not available` | Row already `Deployed` or `Off-Duty` | Choose another guard or reset the row status |
| `Cannot assign to deployment in 'Checked-In' status ...` | Deployment already started | Only Scheduled or No-Show deployments can be covered |
| `This deployment is not a replacement` | Approving a normal deployment | Approve only deployments where the employee differs from the planned one |
| Replacement reason always `No Change` | Known defect | Set the reason by hand on the deployment |
