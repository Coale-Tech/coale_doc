---
title: Reference
order: 40
---

One page per DocType of the Journey Management app (28 in total). Each page lists every field with its label, fieldname, type, whether it is required and what it does, then naming, permissions, the behaviour of the controller and links to the related workflows and reports. The field tables and permission tables were generated from the DocType JSON files in `journey_management/journey_management/doctype/` and re-checked against them field by field: see [Developer guide](../developer/README.md) for the code behind them.

Child tables ("rows" inside another document) have no permissions of their own and no name; access follows the parent document. Their pages say which parent and which field holds them.

## Journey planning

| DocType | Kind | Purpose |
|---|---|---|
| [Journey Plan](./journey-plan.md) | Submittable | The central record of a trip |
| [Journey Client Traveler](./journey-client-traveler.md) | Child of Journey Plan | Travellers on the journey |
| [Journey Team Member](./journey-team-member.md) | Child of Journey Plan | Security team members |
| [Journey Destination](./journey-destination.md) | Child of Journey Plan | Stops and their risk profile |
| [Transportation Leg](./transportation-leg.md) | Child of Journey Plan | Legs of the trip |
| [Accommodation](./accommodation.md) | Child of Journey Plan | Stays |
| [Geofence Zone](./geofence-zone.md) | Document | Circular inclusion or exclusion zone for check-ins |

## Risk

| DocType | Kind | Purpose |
|---|---|---|
| [Travel Policy](./travel-policy.md) | Single | Scoring weights, thresholds, provider |
| [Destination Risk Profile](./destination-risk-profile.md) | Document | Country or city risk scores and advisories |
| [Emergency Number](./emergency-number.md) | Child of Destination Risk Profile | Local emergency services |
| [Traveler Profile](./traveler-profile.md) | Document | Traveller threat profile and personal data |
| [Traveler Emergency Contact](./traveler-emergency-contact.md) | Child of Traveler Profile | People to contact |
| [Traveler Language](./traveler-language.md) | Child of Traveler Profile | Languages and proficiency |
| [Risk Assessment](./risk-assessment.md) | Submittable | Calculated score and rating of a journey |
| [Identified Risk](./identified-risk.md) | Child of Risk Assessment | Individual risks |
| [Risk Treatment Plan](./risk-treatment-plan.md) | Submittable | What will be done about the risks |
| [Treatment Action](./treatment-action.md) | Child of Risk Treatment Plan | Individual actions |

## Incidents

| DocType | Kind | Purpose |
|---|---|---|
| [Incident Report](./incident-report.md) | Submittable | Security, medical and other incidents, including SOS |
| [Affected Traveler](./affected-traveler.md) | Child of Incident Report | Travellers affected |
| [Affected Team Member](./affected-team-member.md) | Child of Incident Report | Team members affected |
| [Response Team Member](./response-team-member.md) | Child of Incident Report | Who responded |
| [Corrective Action Item](./corrective-action-item.md) | Child of Incident Report | Follow-up actions |

## Briefings, vendors and alerting

| DocType | Kind | Purpose |
|---|---|---|
| [Traveler Briefing](./traveler-briefing.md) | Document | Reusable briefing content |
| [Briefing Assignment](./briefing-assignment.md) | Document | A briefing given to a traveller on a journey |
| [Approved Vendor](./approved-vendor.md) | Document | Vetted suppliers |
| [Alert Configuration](./alert-configuration.md) | Document | How each alert type should be raised |
| [Push Notification Settings](./push-notification-settings.md) | Single | Firebase push switch and credentials |
| [Device Token](./device-token.md) | Document | Push registration of a browser or phone |

## Not in this section

The app adds no custom fields to stock Frappe or ERPNext DocTypes, so there is no custom-fields page. Roles and what each may do are in [Roles and permissions](../getting-started/roles-and-permissions.md); the reports are in [Reports](../reports/README.md).
