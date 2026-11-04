---
title: Workflows
order: 30
---

One page per business process the app implements. Every page gives the goal, prerequisites, numbered steps with the menu path, what the system does in the background, how to verify, and common errors. Screenshots come from a sandbox site with fictional data (clients named "DOCS ..."), through Desk unless stated.

## Pages

| Page | Process |
|---|---|
| [Client sites and guard posts](client-sites-and-guard-posts.md) | Set up a client site, contract, geofence, contacts and posts |
| [Guard teams and supervision](teams-and-supervision.md) | Group guards per site and shift, with a supervisor |
| [Weekly rostering and publishing](weekly-rostering-and-publishing.md) | Roster Schedule and Roster Lines, publish, generate Guard Deployments |
| [Check-in and check-out](check-in-and-check-out.md) | GPS geofence, face check, hours, HRMS attendance |
| [No-show and coverage detection](no-show-and-coverage-detection.md) | The 15-minute and 06:00 jobs |
| [Standby pool and relief](standby-and-replacement.md) | Fill a gap with a standby guard, replacement tracking |
| [Incidents and SLA notifications](incidents-and-sla-notifications.md) | Occurrences, severity rules, client e-mail, escalation |
| [SOS panic alert](sos-panic-alert.md) | One-touch emergency alert |
| [Roster-to-invoice billing](roster-to-invoice-billing.md) | Billing rates and the invoice generator (defective) |
| [Guard kit and asset issue](uniform-and-asset-issue.md) | Kit templates, issue and return |
| [Biometric consent and face verification](biometric-consent-and-face-verification.md) | Consent, enrollment, verification, withdrawal, retention |
| [Mobile offline sync](offline-sync.md) | Batch sync from phones, logging, conflicts |
| [Translation (English and French)](english-french-translation.md) | Automatic content translation pointer |

## How the processes connect

```
Client Site + Guard Posts ──► Guard Team
          │                        │
          ▼                        ▼
   Roster Schedule (Roster Lines) ── publish ──► Guard Deployment (one per guard/post/shift/day)
                                                    │  check-in / check-out (phone, GPS, face)
         scheduler: No-Show after +30 min ◄─────────┤  hours ─► HRMS Attendance
         standby guard replaces ◄───────────────────┘
Occurrence / SOS ──► client e-mail, escalation        Reports and billing read Guard Deployments
```

## Known defects that affect workflows

| Workflow | Defect | Detail |
|---|---|---|
| Weekly rostering | Desk **Publish** does not create deployments | [Known issue 3](../administration/troubleshooting.md#known-issues) |
| Billing | Invoice generator fails | [Known issue 1](../administration/troubleshooting.md#known-issues) |
| Employee setup, kits | Saving an Active Employee can fail | [Known issue 2](../administration/troubleshooting.md#known-issues) |
| Incidents | Desk buttons bypass controller methods | [Known issue 4](../administration/troubleshooting.md#known-issues) |
| Standby | Replacement reason stays "No Change" | [Known issue 5](../administration/troubleshooting.md#known-issues) |
| SOS | Phone SMS fallback never called | [Known issue 6](../administration/troubleshooting.md#known-issues) |
| Incidents | Auto-assignment ignores company | [Known issue 7](../administration/troubleshooting.md#known-issues) |

For configuration values these processes read, see [Settings and configuration](../getting-started/settings-and-configuration.md); for the DocTypes, the [Reference](../reference/README.md).
