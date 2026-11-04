---
title: Guard Team
order: 80
---

A **Guard Team** is a named group of guards that works one shift role (day or night) at one [Client Site](client-site.md) under a supervisor. Teams give supervisors a team view in the web and Android apps and let the roster attach a team to each generated [Guard Deployment](guard-deployment.md).

![Guard Team form with members grid](../images/guard-team-01-form.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Team Name** | `team_name` | Data | Yes | Name of the team. The DocType is named from this field, so it must be unique. Unique. |
| **Role** | `role` | Select | Yes | Shift pattern of the team: `Day Shift` or `Night Shift`. Informational; it is not compared with the shift type. Options: `Day Shift`, `Night Shift`. Field help text: “Operational shift teams only. Relief/standby guards are managed via Standby Pool.”. |
| **Shift Type** | `shift_type` | Link |  | Optional HRMS **Shift Type**. When it is set, the double-booking check below applies; when it is empty the check is skipped. Field help text: “Links to HRMS Shift Type for actual start/end times”. |
| **Client Site** | `client_site` | Link | Yes | Site the team works at. |
| **Supervisor** | `supervisor` | Link |  | Employee who supervises the team. The mobile `get_team_dashboard` call lists the teams where the caller is the supervisor, and falls back to teams where the caller is a member. |
| **Active** | `is_active` | Check |  | Only active teams take part in the roster's team auto-detection and in the double-booking check. Default: checked. |
| **Rotation Description** | `rotation_description` | Small Text |  | Free-text description of the rotation, for example 4 days on, 2 off. Informational. |
| **Members** | `members` | Table |  | Team members with effective dates. See [Guard Team Member](guard-team-member.md). |

Sections on the form, in order: **Team Members**.

## Naming, type and linked DocTypes

Named by the value of the `team_name` field (`autoname = field:team_name`); that value must therefore be unique. Submittable: no. Track changes: on. Default sort: `creation` DESC.

Child table: [Guard Team Member](guard-team-member.md) (`members`). Links to [Client Site](client-site.md) and the stock **Shift Type** and **Employee**. Referenced by [Guard Deployment](guard-deployment.md) (`guard_team`) and [Roster Line](roster-line.md) (`guard_team`).

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Ops Manager | Yes | Yes | Yes |  | Yes |  |  |  |  |
| GuardForce Site Supervisor | Yes |  |  |  | Yes |  |  |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**Validation** (`GuardTeam.validate`, only when **Shift Type** is set). For each member whose **Effective To** is empty or not before today, the controller looks for another *active* team with the same client site and shift type that lists the same employee with an empty or future **Effective To**. If found it throws `{0} is already in team '{1}' for the same site and shift.` (employee name, team name). The check ignores **Effective From** and does not look at inactive teams.

**Used by the roster.** `RosterSchedule._find_guard_team(employee, date)` returns the first active team of the site that lists the employee with an effective window covering the deployment date; the result is stored in `guard_team` on each generated deployment when the roster line has no team of its own. See [Roster Schedule](roster-schedule.md).

**Mobile API.** `create_guard_team(...)` (whitelisted) creates a team with `ignore_permissions=True`; **Supervisor** defaults to the calling employee, **Active** to 1. `get_team_dashboard` returns the caller's teams, a member count per team and today's deployments of those teams. `get_my_profile` returns the first team found for the caller (by Guard Team Member row, not by date).

## Related pages

- [Guard Team Member](guard-team-member.md)
- [Roster Schedule](roster-schedule.md)
- [Guard Deployment](guard-deployment.md)
- [Teams and supervision](../workflows/teams-and-supervision.md)
