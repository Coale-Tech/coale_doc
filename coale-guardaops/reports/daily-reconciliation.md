---
title: Daily Reconciliation
order: 30
---

**Daily Reconciliation** compares, post by post and shift by shift, the guard who was **planned** with the guard who actually **worked**, and shows the reason for any change and whether a supervisor approved it. It is the client-facing "planned versus actual" proof for one day at one site.

It is a Script Report on [Guard Deployment](../reference/guard-deployment.md). The same logic is exposed to the web and mobile apps as the whitelisted method `coale_guardaops.api.reports.get_reconciliation_report` (see [API reference](../administration/api-reference.md)).

## Who uses it

- Site supervisors, who approve replacements and need a daily check of what changed.
- Operations managers answering client questions about who covered a post.

Access is granted to **GuardForce Site Supervisor**, **GuardForce Ops Manager**, **GuardForce Country Manager**, **GuardForce Regional Director** and **GuardForce Admin** (from `daily_reconciliation.json`, `roles`).

## Filters

| Filter | Fieldname | Type | Required | Default | Description |
|---|---|---|---|---|---|
| **Client Site** | `client_site` | Link → [Client Site](../reference/client-site.md) | Yes in the Desk form | none | Site to report on. The Python treats it as optional: when a caller omits it (for example an Auto Email Report with no filters) the report returns every site for the date. |
| **Date** | `date` | Date | No | Today | Compared with `Guard Deployment.date`. |

## Columns

| Column | Fieldname | Type | Description |
|---|---|---|---|
| **Post** | `post` | Data | `Guard Deployment.guard_post`. |
| **Shift** | `shift` | Link → Shift Type | `Guard Deployment.shift_type`. |
| **Planned Guard** | `planned_guard` | Data | Employee name of `planned_employee`; if that is empty, the name of the working employee. |
| **Actual Guard** | `actual_guard` | Data | Employee name of `employee`, the person on the deployment. |
| **Reason for Change** | `reason_for_change` | Data | The deployment's `replacement_reason` when `is_replacement` is set, otherwise `No Change`. |
| **Supervisor Approval** | `supervisor_approval` | Data | `Approved` if `supervisor_approved` is set; else `Pending` if the deployment is a replacement; else `N/A`. |

Rows are ordered by post, then shift. There is no total row.

## How numbers are calculated

There are no sums. Each row is one Guard Deployment joined twice to Employee (once for the working guard, once for the planned guard). `is_replacement` is maintained by the Guard Deployment controller: it is `1` exactly when a `planned_employee` is set and differs from `employee`. Roster publishing sets `planned_employee` on every generated deployment, so replacements are detected from day one; deployments created by hand without a planned employee are never flagged as replacements.

`Supervisor Approval` becomes `Approved` when the supervisor uses the approve action in the web or mobile app (`approve_replacement`, which sets `supervisor_approved`, `approved_by` and `approved_at`) or ticks the field in Desk.

> **Known issue:** when a replacement is made through [Standby Pool](../reference/standby-pool.md) assignment, the controller sets the replacement reason to `Sick Replacement` only if none is set. The field defaults to `No Change` on every new document, so the stored reason stays `No Change`, and this report (and the Monthly Compliance breakdown) shows `No Change` for a deployment that really was a replacement. Set **Replacement Reason** on the deployment yourself after assigning a standby guard. See [Troubleshooting](../administration/troubleshooting.md#known-issues).

## Screenshot

![Daily Reconciliation report for 4 November 2026 showing planned versus actual guards](../images/daily-reconciliation-01-report.png)

The sandbox site on 4 November 2026. Rows 1 and 2 have the planned guard working (`No Change`, `N/A`). Row 3 (Reception, day shift) shows a different planned guard (Faith Njeri) and actual guard (Samuel Kariuki) with `Approved` in the last column: the deployment is a replacement that a supervisor approved, yet the reason reads `No Change`. This is the situation described in the known issue above: the stored replacement reason is still the default.

## Export and scheduling

Use **Menu → Export** for Excel or CSV. Create an **Auto Email Report** to e-mail it daily, and always set both filters in the schedule. The report is not a Prepared Report.

## Related
- [Guard Deployment](../reference/guard-deployment.md), [Standby Pool](../reference/standby-pool.md)
- [Forward Deployment Plan](forward-deployment-plan.md) (the plan before the day) and [Delivered Hours Summary](delivered-hours-summary.md) (hours after the day)
- [Reports overview](README.md)
