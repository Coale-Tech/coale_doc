---
title: Guard teams and supervision
order: 20
---

A **Guard Team** groups guards who work a site on a shift (day or night), under a supervisor. Teams give rosters their `guard_team` link, tell reports who supervises whom, and prevent one guard being placed in two active teams at the same site and shift.

## Goal

Create a team per site and shift with its supervisor and members.

## Prerequisites

- The [Client Site](client-sites-and-guard-posts.md) exists.
- Employees exist for the guards and the supervisor.
- A Shift Type if you want the double-booking check (it only runs when the team has a Shift Type).
- Role: Ops Manager or Admin to create; Site Supervisor can read and report.

## Steps

1. Open **GuardForce Operations > Sites & Teams > Guard Team** (`/app/guard-team`) and click **Add Guard Team**. The name is the **Team Name**.
2. Enter **Team Name**, **Role** (`Day Shift` or `Night Shift`, required), **Shift Type**, **Client Site** (required), **Supervisor** (Employee) and **Rotation Description**. **Is Active** is on by default.
3. Add members in the **Members** table: **Employee** (required), **Is Team Lead**, **Effective From**, **Effective To**. **Employee Name** and **GW Number** fill themselves.
4. Save.

![Guard Team form](../images/guard-team-01-form.png)

![Guard Team Members grid](../images/guard-team-member-01-members-grid.png)

Field details: [Guard Team](../reference/guard-team.md), [Guard Team Member](../reference/guard-team-member.md).

## What the system does

- **On save** (`GuardTeam.validate`): for each member whose **Effective To** is empty or not before today, it looks for another **active** team at the same site with the same Shift Type containing that employee (and effective today or later). If one exists the save is refused: `<employee name> is already in team '<team name>' for the same site and shift.` A team without a Shift Type is not checked.
- **During roster publishing**: when a Roster Line has no **Guard Team**, the roster looks up an active team at the site containing the employee on the deployment date, honouring **Effective From/To** of the member, and stores it on the Guard Deployment. See [Weekly rostering and publishing](weekly-rostering-and-publishing.md).
- **Mobile**: the Android app's team screens create and edit teams through `create_guard_team` and `frappe.client` calls; supervisors use the **Team** menu item. See [Mobile app administration](../administration/mobile-app-administration.md).

## Verify

1. Reopen the team; the member grid shows names and GW numbers.
2. Add the same guard to a second active team with the same site and Shift Type: the error above appears.
3. After publishing a roster, open a Guard Deployment: **Guard Team** is filled.

## Common errors

| Symptom | Cause | Fix |
|---|---|---|
| `X is already in team 'Y' for the same site and shift.` | Employee already an unexpired member of another active team | Set **Effective To** on the old membership, or deactivate the old team |
| Deployment has no **Guard Team** | Employee not in any active team at the site on that date, and no team chosen on the Roster Line | Add the member or pick the team on the line |
| Same employee in a day team and a night team is refused | Both teams carry the same Shift Type | Give each team its own Shift Type |
