---
title: Architecture and Data Flow
order: 10
---

Journey Management is a conventional Frappe app with four front doors (Desk forms and reports, two Desk pages, a public webhook, and a separate Vue portal) and a small amount of server code behind them. This page describes the layers, shows how data moves, and lists the places where the layers disagree.

## Layers

| Layer | Implemented in | Responsibility |
|---|---|---|
| Data model | 28 DocTypes under `journey_management/journey_management/doctype/` | Journey Plan and its child tables, risk, incident, briefing, geofence, configuration records. See the [reference pages](../reference/journey-plan.md). |
| Controllers | `doctype/*/*.py` | Validation and automation tied to a document: title building and Risk Assessment creation on [Journey Plan](../reference/journey-plan.md), resolution rules on [Incident Report](../reference/incident-report.md), token checks on [Device Token](../reference/device-token.md), SMS gateway check on [Alert Configuration](../reference/alert-configuration.md). |
| Pure helpers | `utils/risk_scoring.py`, `utils/geo_utils.py` | Arithmetic with no database access: scoring, rating, haversine distance, breach detection. These are the only parts that unit tests can call without mocks. |
| Notification helpers | `api/notifications.py`, `utils/sms_utils.py`, `utils/push_utils.py` | SMS through Frappe's **SMS Settings**, push through the Firebase legacy HTTP API. |
| API | `api/tracking.py`, `api/dashboard.py`, `api/push.py`, `api/risk_intelligence.py`, `api/webhook.py` | Whitelisted endpoints used by the portal, the Desk pages and external providers. See the [API reference](./api-reference.md). |
| Automation | `hooks.py` doc events and scheduler, `tasks.py`, `api/post_journey.py` | Reactions to Journey Plan updates and time-based jobs. See [Hooks reference](./hooks.md). |
| Desk UI | `report/*`, `page/trm_command_center`, `page/compliance_dashboard`, workspace | Reports and two dashboards for the control room and executives. |
| Traveller portal | `frontend/` built into `public/frontend/`, served by `www/journeyguard.*` | Mobile-first Vue 3 app at `/journeyguard`. See [Traveller portal](./portal.md). |

## Data flow

```mermaid
flowchart TD
    subgraph Inputs
        U[Planner on Desk]
        T[Traveller on portal /journeyguard]
        P[External risk provider]
        S[Frappe scheduler]
    end

    U -->|create and submit| JP[(Journey Plan)]
    JP -->|on_submit controller| RA[(Risk Assessment)]
    RA -->|overall_risk_rating written back| JP
    DRP[(Destination Risk Profile)] -->|sub-scores| RA
    TP[(Traveler Profile)] -->|threat profile + modifier| RA
    TPOL[(Travel Policy)] -->|weights + thresholds| RA

    T -->|checkin| CI[api.tracking.checkin]
    CI -->|last_check_in, last_known_location| JP
    CI -->|haversine vs active zones| GF[(Geofence Zone)]
    CI -->|breach| CM[Comment + Error Log + SMS]

    T -->|sos_alert| SOS[api.tracking.sos_alert]
    SOS --> IR[(Incident Report SEV 1)]
    SOS --> N[Email + SMS to TRM Manager / Security Officer]

    JP -->|on_update when journey_status becomes Completed| PJ[post_journey + tracking handlers]
    PJ --> TD[ToDo + Comment + Corrective Action Items on linked incidents]

    S -->|every 15 min| OV[check_overdue_checkins]
    OV --> N
    S -->|daily| SR[sync_risk_intelligence]
    SR -->|update sub-scores| DRP
    S -->|daily| EX[check_expiring_journeys]

    P -->|POST receive_threat_alert + HMAC| WH[api.webhook]
    WH --> CMT[Comments on profiles and active journeys + Error Log]

    JP --> CC[TRM Command Center]
    JP --> KPI[Compliance Dashboard]
    JP --> REP[7 script reports]
```

Reading the diagram:

1. **Planning.** A planner creates a [Journey Plan](../reference/journey-plan.md) and submits it. `JourneyPlan.on_submit` builds and submits a [Risk Assessment](../reference/risk-assessment.md) using the [Travel Policy](../reference/travel-policy.md) and the linked [Destination Risk Profiles](../reference/destination-risk-profile.md) and [Traveler Profiles](../reference/traveler-profile.md). The rating is written back to the Journey Plan with `db_set`. The maths is in [Risk scoring algorithm](./risk-scoring.md).
2. **During the journey.** The portal calls `checkin` and `sos_alert`. Check-ins update two fields on the Journey Plan with `db_set` (so `modified` does not change) and compare the position with the journey's active [Geofence Zones](../reference/geofence-zone.md). SOS creates a SEV 1 [Incident Report](../reference/incident-report.md) and notifies by email and SMS. See [Check-ins and geofence tracking](./check-ins-and-geofences.md).
3. **Time-based work.** The scheduler runs three jobs (listed in [Hooks reference](./hooks.md#scheduler-events)).
4. **After the journey.** When `journey_status` changes to `Completed`, two document-event handlers react (ToDo, Comment, Corrective Action Items).
5. **Monitoring.** The Command Center and Compliance Dashboard read Journey Plan state through whitelisted methods; the reports query the database directly.

## Where state lives

| State | Stored in | Written by |
|---|---|---|
| Risk rating of a journey | `Journey Plan.overall_risk_rating` and the submitted Risk Assessment | `on_submit` |
| Last position and time | `Journey Plan.last_known_location` (GeoJSON `FeatureCollection` with one `Point`, coordinates `[longitude, latitude]`) and `last_check_in` | `checkin` |
| Breach history | `Comment` (type Info) on the Journey Plan, and `Error Log` rows titled `Geofence Breach: <zone> (<entry|exit>)` | `checkin` |
| SOS history | Incident Report rows plus an `Error Log` row titled `SOS ALERT: <journey>` | `sos_alert` |
| Threat alerts from providers | `Comment` on Destination Risk Profiles and on active journeys, plus `Error Log` | `receive_threat_alert` |
| Offline SOS queue (browser) | IndexedDB database `jg_offline`, object store `sos_queue` | portal service worker |
| Cached emergency numbers (browser) | `sessionStorage` key `jg_emergency_contacts` | portal Emergency page |

The app uses `Comment` and `Error Log` as its audit trail instead of dedicated log DocTypes. Consequences: breach history is mixed with every other Info comment on the Journey Plan, and `Error Log` rows are subject to Frappe's old-log clearing (the Error Log controller defines `clear_old_logs`).

## Roles in code versus roles in permissions

Two spellings of the security role are in use, which matters for anyone changing permission logic:

| Where | Role name used |
|---|---|
| DocType permissions, workflows, report and page role lists, `utils/push_utils.py`, `hooks.py` fixture filter | `Journey Security Officer` |
| `api/tracking.py` (`_user_has_journey_access`, SOS and missed check-in recipients), `api/notifications.py`, `utils/sms_utils.py` callers, `utils/setup.py` | `Security Officer` |
| Both | `TRM Manager` |

Both roles exist on the sandbox, and the test users hold both. A site that only has the roles listed in the `hooks.py` fixture filter (`Journey Security Officer`, not `Security Officer`) would send no SOS or missed check-in email to security officers, and `_user_has_journey_access` would not recognise them. `utils/setup.py:create_journey_guard_roles` creates `Security Officer` but nothing calls it (it is not in `after_install`). See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Cross-cutting behaviours to know

- **Input handling.** The SOS message is escaped with `frappe.utils.html_utils.escape` before it is stored in the Incident Report description; the Command Center builds its DOM with `textContent`, not HTML strings.
- **Permission model.** Most endpoints call `frappe.has_permission` on Journey Plan, then a second, narrower check (`_user_has_journey_access`: team member through the Employee linked to the user, client traveller through the Contact linked to the user, or one of the privileged roles). `sos_alert` skips the DocType permission check and uses only the narrower check. Details per endpoint are in the [API reference](./api-reference.md).
- **Commits inside handlers.** `checkin`, `sos_alert`, `receive_threat_alert`, the post-journey handler and the daily jobs call `frappe.db.commit()` explicitly.
- **Errors are logged, not raised, for notifications.** Email, SMS and push failures are caught and written to `Error Log` so that a failed notification never blocks an SOS or a check-in.
- **App-specific logs.** There is no dedicated log DocType. Look in **Error Log** (titles above) and **Scheduled Job Log**.

## Known issues that affect the architecture

These were reproduced on the sandbox (Frappe 16.26.3) and are explained where they arise.

| Issue | Where | Effect |
|---|---|---|
| `frappe.has_role` does not exist in this Frappe version | `tracking._user_has_journey_access` | `get_journey_tracking` and `sos_alert` raise `AttributeError: module 'frappe' has no attribute 'has_role'` for every user except `Administrator`. The TRM Command Center alert panel and the portal Journey Detail page depend on `get_journey_tracking`. |
| Query asks Alert Configuration for a column that does not exist | `tracking._get_grace_period_minutes` | `check_overdue_checkins` fails on every run with `Unknown column 'grace_period_minutes'`; no overdue emails or SMS are sent. |
| Query filters Journey Plan on `end_date` | `tasks.check_expiring_journeys` | The daily job fails with `Unknown column 'end_date'`; the DocType has `return_date`. |
| Portal pages request fields and DocTypes that do not match the data model | `MyJourneys.vue`, `Briefings.vue`, `Profile.vue`, `EmergencyContacts.vue`, `JourneyDetail.vue` | See [Traveller portal](./portal.md#known-issues). |
| Portal SOS page sends an empty `journey_plan` | `SOS.vue` | The endpoint answers `Journey Plan  does not exist.` |
| `active_alerts` filter in `get_journey_tracking` | `tracking.get_journey_tracking` | The filter is `Error Log.method LIKE '%<escaped journey>%'`; `frappe.db.escape` adds its own quotes (`'JG-JP-2026-00021'`), and the geofence Error Log titles contain the zone name, not the journey name, so the filter matches no rows (0 matches for `JG-JP-2026-00021` while two geofence rows exist on the sandbox). |

Because `sos_alert` calls `_user_has_journey_access` before it creates anything, the `has_role` failure blocks SOS for non-administrator users, not only the Command Center. This is the most important defect in the app.
