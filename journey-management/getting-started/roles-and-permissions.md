---
title: Roles and Permissions
order: 30
---

This page lists the roles Journey Management uses, what the code does with each role name, who can open which DocType, report and page, and how a traveller gets access to the portal. The matrix is generated from the `permissions` arrays of the 28 DocType JSON files, the report JSON files and the page JSON files in the app, not from `INSTALL.md` (whose own matrix differs in places; the JSON is what Frappe enforces).

## The roles

| Role | Created by | Intended purpose (`INSTALL.md`) | What the code does with it |
|---|---|---|---|
| **TRM Manager** | DocType sync | Full system access, approvals | Full rights on most DocTypes; receives SOS and missed-check-in e-mail and SMS; passes the journey access rule; assignee of the post-journey review ToDo and corrective actions; transitions in both workflows |
| **Journey Security Officer** | DocType sync | Field operations, incident management | Permission rows on many DocTypes; transitions in the Incident Management workflow (Open, In Progress) and the last approval step of Journey Approval. **Not** the role that receives alerts (see below) |
| **Security Officer** | DocType sync | Not listed in `INSTALL.md` | The role the **code** checks and notifies: `tracking._user_has_journey_access`, SOS e-mail and SMS, missed-check-in e-mail and SMS. It is also the role in the permission rows of Incident Report, Destination Risk Profile, Approved Vendor, Traveler Profile and Travel Policy |
| **Journey Manager** | DocType sync | Journey planning and coordination | Read on almost everything; first approval step in Journey Approval; access to the TRM Command Center page. **No write or create right on Journey Plan** |
| **Journey HR Manager** | DocType sync | Employee and training management | Full rights on Traveler Profile; read on Journey Plan, Incident Report, Risk Assessment, Traveler Briefing; the Training Compliance report |
| **Journey Executive** | DocType sync | Executive oversight, dashboards | Read on most DocTypes; write and create on Travel Policy; transitions "De-escalate" and "Resolve" on an Escalated incident; Compliance Dashboard, Journey Risk Summary and Traveler Exposure |
| **Traveler** | **nothing that runs** | Client contacts who travel | No permission row anywhere. See [Portal access](#portal-access-the-traveler-role) |

The `hooks.py` fixture filter lists all six names, but `fixtures/role.json` is an empty list (`[]`), and `utils/setup.py:create_journey_guard_roles` is never called. The first five roles exist because Frappe creates a Role record for every role named in a DocType permission table (`core/doctype/doctype/doctype.py`, `desk_access = 1` for each). **`Traveler` does not exist after install**; on the sandbox `Role` has no such record. Create it by hand if you want it (Desk → Role → New; Role Name `Traveler`), and note that it grants nothing.

> **Two names for the field officer.** The app uses **Journey Security Officer** in some places (permission rows of Alert Configuration, Briefing Assignment, Geofence Zone, Risk Assessment, Risk Treatment Plan, Journey Plan; both workflows; push utilities) and **Security Officer** in others (permission rows of Incident Report, Destination Risk Profile, Approved Vendor, Traveler Profile, Travel Policy; the journey access rule; every e-mail and SMS recipient list). They are two different Role records. **Give field staff both roles** until the app is changed, otherwise either the DocType access or the alerts are missing: a user with only *Journey Security Officer* cannot read Incident Reports or Destination Risk Profiles and receives no SOS or missed-check-in message; a user with only *Security Officer* cannot read Journey Plans, Risk Assessments or Geofence Zones.

## DocType by role matrix

Letters: **R**ead, **W**rite, **C**reate, **D**elete, **S**ubmit, cancel (**X**), **A**mend. `-` means no permission row. Only permission level 0 exists. Source: `permissions` in each `*.json`. The 14 DocTypes that carry their own permissions are listed; the other 14 are child tables (below) that inherit the rights of their parent.

| DocType | Kind | System Manager | TRM Manager | Journey Security Officer | Security Officer | Journey Manager | Journey HR Manager | Journey Executive |
|---|---|---|---|---|---|---|---|---|
| [Alert Configuration](../reference/alert-configuration.md) | Document | RWCD | RWCD | RW | - | R | - | - |
| [Approved Vendor](../reference/approved-vendor.md) | Document | RWCD | RWCD | - | RWC | R | - | - |
| [Briefing Assignment](../reference/briefing-assignment.md) | Document | RWCD | RWC | RW | - | R | - | - |
| [Destination Risk Profile](../reference/destination-risk-profile.md) | Document | RWCD | RWC | - | RWCD | R | - | R |
| [Device Token](../reference/device-token.md) | Document | RWCD | R | - | - | - | - | - |
| [Geofence Zone](../reference/geofence-zone.md) | Document | RWCD | RWCD | RWC | - | R | - | - |
| [Incident Report](../reference/incident-report.md) | Submittable | RWCSXA | RWCS | - | RWCS | R | R | R |
| [Journey Plan](../reference/journey-plan.md) | Submittable | RWCDSXA | RWCS | R | - | R | R | R |
| [Push Notification Settings](../reference/push-notification-settings.md) | Single | RWC | RW | - | - | - | - | - |
| [Risk Assessment](../reference/risk-assessment.md) | Submittable | RWCDSXA | RWCS | RWCS | - | R | R | R |
| [Risk Treatment Plan](../reference/risk-treatment-plan.md) | Submittable | RWCDSXA | RWCS | RWCS | - | R | - | R |
| [Travel Policy](../reference/travel-policy.md) | Single | RWC | RW | - | R | R | R | RWC |
| [Traveler Briefing](../reference/traveler-briefing.md) | Document | RWCD | RWCD | R | - | R | R | R |
| [Traveler Profile](../reference/traveler-profile.md) | Document | RWCD | RWC | - | R | R | RWCD | R |

Observations that follow from the matrix:

- **Who can create a Journey Plan:** System Manager and TRM Manager only. Journey Manager, the field officers, HR and Executives can only read it.
- **Who can submit a Journey Plan** (which creates the Risk Assessment): System Manager and TRM Manager.
- **Who can submit an Incident Report:** System Manager, TRM Manager, Security Officer. A Journey Security Officer has no row on Incident Report at all.
- **Alert Configuration, Geofence Zone, Briefing Assignment:** Journey Security Officer can write, TRM Manager can create and delete.
- **Delete rights are scarce.** Only System Manager can delete a Journey Plan, Risk Assessment or Risk Treatment Plan; nobody can delete an Incident Report. Once submitted, a document is changed through Cancel and Amend.
- No DocType uses `if_owner`, user permissions or `permlevel` above 0, so all access is by role.
- `INSTALL.md` shows a shorter matrix with some differences (for example it shows no System Manager rights on several DocTypes and lists Security Officer rights on Alert Configuration). Use the table above.

### Child tables

These DocTypes have no permission rows. They are edited as part of their parent: [Accommodation](../reference/accommodation.md), [Affected Team Member](../reference/affected-team-member.md), [Affected Traveler](../reference/affected-traveler.md), [Corrective Action Item](../reference/corrective-action-item.md), [Emergency Number](../reference/emergency-number.md), [Identified Risk](../reference/identified-risk.md), [Journey Client Traveler](../reference/journey-client-traveler.md), [Journey Destination](../reference/journey-destination.md), [Journey Team Member](../reference/journey-team-member.md), [Response Team Member](../reference/response-team-member.md), [Transportation Leg](../reference/transportation-leg.md), [Traveler Emergency Contact](../reference/traveler-emergency-contact.md), [Traveler Language](../reference/traveler-language.md), [Treatment Action](../reference/treatment-action.md).

Because child tables carry no permissions, reading them outside their parent fails: for example `frappe.client.get_list` on **Emergency Number** or **Journey Destination** by a Desk user returns `PermissionError: Insufficient Permission for ...` (reproduced on the sandbox). This is why several traveller-portal pages show nothing; see [Traveller portal use](../workflows/traveller-portal.md).

## Reports and pages

From the `roles` list in each report and page JSON:

| Item | Type | Roles |
|---|---|---|
| [Destination Risk Trends](../reports/destination-risk-trends.md) | Report on Destination Risk Profile | TRM Manager, Journey Security Officer |
| [Incident Analysis](../reports/incident-analysis.md) | Report on Incident Report | TRM Manager, Journey Security Officer, System Manager |
| [Journey Risk Summary](../reports/journey-risk-summary.md) | Report on Journey Plan | TRM Manager, Journey Executive, System Manager |
| [Overdue Check-ins](../reports/overdue-check-ins.md) | Report on Journey Plan | TRM Manager, Journey Security Officer |
| [Training Compliance](../reports/training-compliance.md) | Report on Employee | Journey HR Manager, TRM Manager |
| [Traveler Exposure](../reports/traveler-exposure.md) | Report on Traveler Profile | TRM Manager, Journey Executive |
| [Vendor Performance](../reports/vendor-performance.md) | Report on Approved Vendor | TRM Manager |
| TRM Command Center (`/app/trm-command-center`) | Page | TRM Manager, Journey Security Officer, Journey Manager, System Manager |
| Compliance Dashboard (`/app/compliance-dashboard`) | Page | TRM Manager, Journey Executive, System Manager |

Reports also need read access to their reference DocType. Two traps follow:

- **Training Compliance** has `Employee` (an HRMS DocType) as its reference. A Journey HR Manager can open the report only if that role (or another role of the user) can also read Employee.
- The Command Center and the Compliance Dashboard call whitelisted methods that check `Journey Plan` read permission (`get_active_journeys`, `get_compliance_kpis`). A user who is listed on the page but cannot read Journey Plan sees the error state ("Failed to load journey data. Check permissions and try again.").

## The journey access rule used by the API

`checkin` requires read permission on the Journey Plan (the matrix above). `get_journey_tracking` and `sos_alert` additionally call `_user_has_journey_access`, which returns true when the user is `Administrator`, or has the role **TRM Manager** or **Security Officer**, or is an **Employee** (linked through `Employee.user_id`) in the journey's `security_team`, or is a **Contact** (linked through `Contact.user`) in the journey's `client_travelers`.

> **Known issue.** The check calls `frappe.has_role`, which does not exist in Frappe 16.26.3. For every user except `Administrator` it raises `AttributeError: module 'frappe' has no attribute 'has_role'`, so `get_journey_tracking` and `sos_alert` fail for everyone except Administrator, including the TRM Command Center alert panel and the portal Journey Detail page. See [Troubleshooting](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox) and the [API reference](../developer/api-reference.md).

![TRM Command Center showing the role error on the sandbox](../images/troubleshooting-01-command-center-has-role-error.png)

## Portal access (the Traveler role)

The traveller portal (`/journeyguard`) has no role of its own. The server only requires a signed-in user: guests are redirected to `/login` by the router guard, and every data call is made with the user's normal permissions. Because no DocType grants anything to `Traveler`, a user whose only role is `Traveler` can read no Journey Plan, Briefing Assignment or Traveler Profile through the stock client API. To use the portal today the signed-in user needs real Desk roles; see [Traveller portal access](./traveller-portal-access.md) for how a person becomes a traveller and what then works.

## Verify a user's access

1. Desk → User → open the user → check **Roles**.
2. Log in as that user and open **Journey Management**; a missing DocType permission shows up as a missing link or a `Not permitted` message.
3. Check the access you expect in the matrix, for example a Journey Manager can open a Journey Plan but the **New** button is not shown.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| `Insufficient Permission for Incident Report` for a field officer | The user has only *Journey Security Officer* | Add the *Security Officer* role |
| Field officer gets no SOS or missed-check-in message | Alerts go to *TRM Manager* and *Security Officer* only | Add the *Security Officer* role and a Mobile No for SMS |
| `Not permitted` on the Command Center page | Role not in the page's list | Add one of the four roles listed above |
| Journey Manager cannot create a journey | The JSON grants Journey Manager read only | Create the journey as TRM Manager, or extend the permission through Role Permission Manager (a Custom DocPerm; not a code change) |
| `AttributeError: module 'frappe' has no attribute 'has_role'` | Known issue in `tracking.py` | Fix in the app; see the API reference |
