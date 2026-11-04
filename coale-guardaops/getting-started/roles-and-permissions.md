---
title: Roles and permissions
order: 30
---

The app creates six roles at install. DocType permissions below are read from each DocType's JSON `permissions`. Child tables (Guard Post, Site Contact, Guard Team Member, Roster Line, Standby Guard, Kit Item, Issue Item, Occurrence Action Item, Occurrence Attachment, Post Exclusion) have no permission rows of their own: they follow their parent.

## The six roles

| Role | Typical user | Mobile navigation |
|---|---|---|
| GuardForce Guard | Guard on a post | Home, Roster, SOS, Profile |
| GuardForce Site Supervisor | Shift or site supervisor | Home, Team, Enroll, Incidents, More |
| GuardForce Ops Manager | Operations manager | Home, Coverage, Incidents, Reports, More |
| GuardForce Country Manager | Country-level manager | Home, Overview, Incidents, Reports, More |
| GuardForce Regional Director | Regional director | Home, KPIs, Escalations, Reports, More |
| GuardForce Admin | Application administrator | Home, Coverage, Incidents, Reports, More |

Access to the Desk app tile and workspace is decided by `coale_guardaops.utils.check_app_permission`: the Administrator user, plus anyone holding System Manager or any of the six roles.

## Permission matrix

Letters: **R** read, **W** write, **C** create, **D** delete, **P** report, **E** export, **I** import, **H** share, **T** print, **M** email, **S** submit, **X** cancel. No DocType here is submittable. `-` means no access. System Manager appears only on Translation Failure Log.

| DocType | Guard | Site Supervisor | Ops Manager | Country Manager | Regional Director | Admin |
|---|---|---|---|---|---|---|
| Client Site | RP | RP | RWCPEHTM | RPET | RPET | RWCDPEHTM |
| Guard Team | - | RP | RWCP | - | - | RWCDPEHTM |
| Roster Schedule | - | RP | RWCDPEHTM | RPET | RPET | RWCDPEHTM |
| Guard Deployment | RWP | RWP | RWCDPEHTM | RPET | RPET | RWCDPEHTM |
| Standby Pool | - | RP | RWCDPEHTM | RP | RP | RWCDPEHTM |
| Occurrence | RWC | RWC | RWCDPEHTM | RPET | RPET | RWCDPEHTM |
| Guard Kit | - | - | RWCP | RP | RP | RWCDPEHTM |
| Guard Asset Issue | RP | RP | RWCPETM | RP | RP | RWCDPEHTM |
| Biometric Consent | - | RWC | RWCD | - | - | RWCDPEHTM |
| Guard Face Enrollment | - | RWC | RWCD | - | - | RWCDPEHTM |
| Face Verification Log | - | R | RP | - | - | RWPET |
| Mobile Device | - | - | RP | - | - | RWCDPEHTM |
| Offline Sync Log | - | - | RP | - | - | RWCDPEHT |
| Translation Failure Log | System Manager only: RWCDPEHTM | | | | | |

Per-role effects worth knowing:

- Guards can read Client Sites and write Guard Deployments (needed for the check-in methods) but cannot create or edit rosters.
- Only Ops Manager and Admin can delete rosters, deployments, standby pools and occurrences.
- Site Supervisors can create consents and enrollments (they enroll guards on the phone) but cannot delete them.
- Country Manager and Regional Director are read, report, export and print roles.

## Permissions do not follow the Desk role alone

- Whitelisted API methods used by the web app and the phone call `insert` or `save` with `ignore_permissions=True` (for example `report_occurrence`, `send_sos`, check-in and check-out). A user needs only a login and an Employee record to use them. See [API reference](../administration/api-reference.md).
- The mobile and web methods resolve the acting person from **Employee.User ID**. A user without a linked Employee gets `No Employee record linked to your user account`.
- The phone picks its menu from the first `GuardForce...` role of the user. Give each mobile user one primary role.
- The web app does not hide screens by role in the router; the menu per role is built by the Android shell. Server permissions still apply to list calls (`frappe.client.get_list`).

## Assigning roles

1. Create the **User** and tick the six-role set you want under **Roles**.
2. Open the **Employee** and set **User ID** to that user.
3. Fill **GW Number** and **Guard Rank** in the **GuardForce Details** section.

> Occurrence auto-assignment and escalation choose the first user holding the role Ops Manager, Country Manager or Regional Director, regardless of company. Keep one holder of each role per site, or accept that the first holder returned is used. See [Troubleshooting, known issue 7](../administration/troubleshooting.md#known-issues).
