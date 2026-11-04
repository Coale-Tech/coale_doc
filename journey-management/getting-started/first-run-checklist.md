---
title: First-run Checklist
order: 40
---

Work through this list once, in order, on a new site before the first real journey. Each line says what to do, where, and how to confirm it. Items marked **Known issue** need a fix in the app or a workaround before you rely on the feature.

## Goal

A site where a journey can be planned, scored, approved, tracked and closed, and where you know exactly which alerts will and will not be sent.

## Checklist

| # | Do this | Menu or file | Confirm |
|---|---|---|---|
| 1 | Install the app, migrate, import the two workflows | [Installation](./installation.md) | Workspace opens; Scheduled Job Type shows 3 jobs; Workflow list shows Incident Management |
| 2 | Enable the scheduler and start workers | `bench --site <site> enable-scheduler` | **Desk → Scheduled Job Type** shows recent *Last Execution* times |
| 3 | Complete the **Travel Policy**: Policy Name, Version, Effective Date, Risk Appetite; confirm weights 0.6 / 0.4 and thresholds 20 / 40 / 60 / 80 | **Journey Management → Travel Policy** | Save succeeds |
| 4 | Decide the **risk-intelligence provider**. `Mock` overwrites every Destination Risk Profile score each night with random numbers | Travel Policy → Integration Settings | See [Destination risk intelligence](../workflows/destination-risk-intelligence.md). For real data, enter profiles by hand and avoid `Mock` in production |
| 5 | Give users their roles. Give field officers **both** *Journey Security Officer* and *Security Officer* | **Desk → User** | [Roles and permissions](./roles-and-permissions.md) |
| 6 | Give TRM and Security Officer users a **Mobile No** and make sure outgoing e-mail works | User form; **Desk → Email Account** | Send a test e-mail from the Email Account |
| 7 | Configure **SMS Settings** (gateway URL, parameters) | **Desk → SMS Settings** | Send a test SMS to your own number |
| 8 | Set `webhook_secret` if a provider will push threat alerts | `site_config.json` | [Settings](./settings.md#site-configuration-keys) |
| 9 | Create **Destination Risk Profiles** for the countries and cities you will serve, with the six scores 1 to 10 | **Journey Management → Destination Risk Profile** | The profile's name is `Country-City`; scores accepted; add Emergency Numbers in the table |
| 10 | Create **Traveler Profiles** for client contacts (Contact first, then profile) | **Journey Management → Traveler Profile** | See [Traveller portal access](./traveller-portal-access.md) |
| 11 | Create **Approved Vendors** | **Journey Management → Approved Vendor** | See [Vendor management](../workflows/vendor-management.md) |
| 12 | Create **Traveler Briefings** (content per country, risk level and topic) | **Journey Management → Traveler Briefing** | See [Briefings and training](../workflows/briefings.md) |
| 13 | Optional: create **Alert Configuration** records | **Journey Management → Alert Configuration** | **Known issue:** the only reader fails; see [Settings](./settings.md#alert-configuration) |
| 14 | Plan a **test journey** with a DOCS- or `TEST` customer: one destination with a profile, one client traveller, one geofence zone, check-in frequency, submit it | **Journey Management → Journey Plan** | A Risk Assessment is created and the rating appears ([Risk-scored journey plan](../workflows/risk-scored-journey-plan.md)) |
| 15 | Set the journey's **Journey Status**, **Approval Status** and **Status** before you submit (the three fields are independent) | Journey Plan form | [Status Field Model](../developer/status-fields.md) |
| 16 | Open the **TRM Command Center** and the **Compliance Dashboard** as a TRM Manager | `/app/trm-command-center`, `/app/compliance-dashboard` | **Known issue:** the Command Center alert panel fails for non-administrators; see [Command Center and Compliance Dashboard](../workflows/command-center-and-compliance-dashboard.md) |
| 17 | Decide how you will detect missed check-ins | [Overdue Check-ins](../reports/overdue-check-ins.md) report | **Known issue:** the 15-minute job `check_overdue_checkins` fails on the current schema and sends nothing; use the report until fixed |
| 18 | Decide how travellers will reach you in an emergency | | **Known issue:** the portal SOS sends an empty journey name and cannot succeed; the API works only for Administrator. Give travellers a phone number, not the portal |
| 19 | Complete a test journey: set `journey_status` to `Completed` | Journey Plan | A ToDo "Post-Journey Review ..." appears; see [Incident management and post-journey review](../workflows/incident-management-and-post-journey-review.md) |

## Known issues to read before go-live

These are the defects that decide what you can promise a client today. Each has full evidence in [Troubleshooting](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox).

| Area | What fails | Exact message or effect |
|---|---|---|
| Overdue check-in job | `_get_grace_period_minutes` selects columns that do not exist | `OperationalError (1054, "Unknown column 'grace_period_minutes' in 'SELECT'")`; no missed-check-in e-mail or SMS, and no log because *Create Log* is off for the job |
| Expiring-journey job | Query asks for `end_date` | `OperationalError: (1054, "Unknown column 'end_date' in 'SELECT'")` in Scheduled Job Log |
| Journey access rule | `frappe.has_role` does not exist | `AttributeError: module 'frappe' has no attribute 'has_role'` for every user except Administrator, which breaks `get_journey_tracking` (Command Center alerts, portal Journey Detail) and `sos_alert` |
| Portal | Several pages request fields the API rejects | My Journeys `start_date`, Briefings field names, Emergency Numbers permission, Profile `email`, SOS empty journey |
| Check-in vs dashboards | Three status fields | Check-ins read `journey_status`; Command Center, KPIs and Overdue Check-ins report read `status` |
| Compliance Dashboard | The "Overdue Check-ins" and "Incident Rate" cards read values the API never returns | They always show 0 |
| Alerts to field officers | Role name mismatch | Only *TRM Manager* and *Security Officer* receive messages |

## Verify

You are ready when: a test journey is submitted with a Risk Assessment, a check-in by an Administrator or a user who can read the journey records a last known location, the Command Center lists the journey, a test SOS by an Administrator produces an Incident Report and reaches the recipients you configured, and the post-journey ToDo appears when the journey is completed.
