---
title: Journey Plan
order: 160
---

A **Journey Plan** is the central record of Journey Management: one planned trip for one customer, with the travellers, the security team, the destinations, the transport legs and the accommodation. Submitting a Journey Plan automatically creates and submits a [Risk Assessment](./risk-assessment.md) that scores the trip and sets its overall risk rating. All tracking features (check-ins, geofences, SOS, Command Center, reports) hang off the Journey Plan.

## Screenshots

![Journey Plan form](../images/journey-plan-01-form.png)

![Journey Plan form part 2](../images/journey-plan-02-form-part-2.png)

![Journey Plan list](../images/journey-plan-09-list.png)

## Field reference

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | No | Read-only (set by the system). |
| Customer | `customer` | Link | Yes | Link to Customer. Shown in list view. |

### Journey Details

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Purpose of Travel | `purpose_of_travel` | Select | No | Options: Business Meeting, Site Visit, Relocation, Conference, Emergency Extraction, Other. |
| Departure Date | `departure_date` | Datetime | Yes |  |
| Return Date | `return_date` | Datetime | Yes |  |
| Journey Status | `journey_status` | Select | No | Lifecycle of the trip. `checkin` accepts only `In-Progress`. Options: Pre-Journey, In-Progress, Completed, Cancelled. Default: `Pre-Journey`. |
| Approval Status | `approval_status` | Select | No | Approval state; driven by the Journey Approval workflow if it is imported. Options: Draft, Pending Approval, Approved, Rejected, Cancelled. Default: `Draft`. |
| Overall Risk Rating | `overall_risk_rating` | Select | No | Set by the risk assessment on submit. Options: Low, Moderate, Medium, High, Extreme; the first (empty) option is blank. Read-only (set by the system). |
| Check-in Frequency | `check_in_frequency` | Select | No | `Custom` is treated as 60 minutes by the escalation job and 480 minutes by the Overdue Check-ins report. Options: Hourly, Every 4 Hours, Daily, Custom. |
| Last Check-in | `last_check_in` | Datetime | No | Written by the `checkin` API. Read-only (set by the system). |

### Client Travelers

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Client Travelers | `client_travelers` | Table | No | Table of [Journey Client Traveler](./journey-client-traveler.md). |

### Security Team

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Security Team | `security_team` | Table | No | Table of [Journey Team Member](./journey-team-member.md). |

### Destinations

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Destinations | `destinations` | Table | No | Table of [Journey Destination](./journey-destination.md). |

### Transportation

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Transportation Legs | `transportation_details` | Table | No | Table of [Transportation Leg](./transportation-leg.md). |

### Accommodation

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Accommodation | `accommodation_details` | Table | No | Table of [Accommodation](./accommodation.md). |

### Risk

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Risk Assessment | `risk_assessment` | Link | No | Set by `on_submit`. Link to Risk Assessment. Read-only (set by the system). |
| Risk Treatment Plan | `risk_treatment_plan` | Link | No | Set when a Risk Treatment Plan for this journey is submitted. Link to Risk Treatment Plan. Read-only (set by the system). |

### Tracking

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Last Known Location | `last_known_location` | Geolocation | No | GeoJSON FeatureCollection with a Point, written by the `checkin` API. Read-only (set by the system). Hidden. |
| Briefing Acknowledged | `briefing_acknowledged` | Check | No |  |
| Status | `status` | Select | No | Read by the Command Center, KPIs, number cards and two reports. Shown in the Tracking section. Options: Draft, Approved, In Progress, Completed, Cancelled. Default: `Draft`. |

### Notes

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Notes | `notes` | Text Editor | No |  |

## Naming and document type

Naming series `JG-JP-.YYYY.-.#####` (for example `JG-JP-2026-00021`). Submittable. Title field: `title` (set automatically). Track changes is on.

## Permissions

| Role | Permlevel | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print | Share | Email |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | 0 | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | - | - |
| TRM Manager | 0 | Yes | Yes | Yes | - | Yes | - | - | Yes | Yes | Yes | Yes | Yes |
| Journey Security Officer | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey HR Manager | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |
| Journey Executive | 0 | Yes | - | - | - | - | - | - | Yes | Yes | Yes | - | - |

Roles and what they are used for are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

- **Title.** `before_save` rebuilds `title` as `<customer> - <first destination city, or country if no city> - <departure date>` (for example `DOCS Nimbus Logistics Ltd - Kisumu - 2026-11-04`).
- **Risk Assessment on submit.** `on_submit` calls `_create_risk_assessment`: it reads the [Travel Policy](./travel-policy.md) weights and thresholds (defaults 0.6/0.4 and 20/40/60/80 if the policy cannot be read), averages the destination scores of the linked Destination Risk Profiles (50.0 when no profile is linked), takes the highest traveller score of the Traveler Profiles in `client_travelers` (10.0 when none), computes the weighted overall score and rating, inserts and submits a [Risk Assessment](./risk-assessment.md) (`risk_treatment_required` is set for High and Extreme) and writes `risk_assessment` and `overall_risk_rating` back with `db_set`. The user sees the message `Risk Assessment <name> created automatically. Overall rating: <rating>`. See [Risk scoring](../developer/risk-scoring.md).
- **On every update** two document events fire (`hooks.py` `doc_events`): `tracking.on_journey_plan_update` and `post_journey.on_journey_complete`. Both act only when `journey_status` has just changed to `Completed`; see [Incident management and post-journey review](../workflows/incident-management-and-post-journey-review.md).
- **Three independent status fields.** `journey_status`, `approval_status` and `status` are separate Select fields and no code synchronises them. Consumers read different ones: check-ins and the overdue job read `journey_status` (`In-Progress`); the Command Center, the compliance KPIs, the expiring-journey job, the Active Journeys Number Card and the Overdue Check-ins report read `status` (`In Progress`); the Journey Approval workflow (if imported) drives `approval_status`.
- **Submitted documents.** The DocType is submittable and none of the three status fields is *Allow on Submit*, so they cannot be edited from the form after submission; set them before submitting (or through a workflow or API).

## Related pages

- [Reference index](./README.md)
- [Risk-scored journey plan](../workflows/risk-scored-journey-plan.md)
- [Risk-tiered approval](../workflows/risk-tiered-approval.md)
- [Scheduled check-ins and geofences](../workflows/scheduled-check-ins-and-geofences.md)
- [Journey Risk Summary](../reports/journey-risk-summary.md)
- [Overdue Check-ins](../reports/overdue-check-ins.md)
