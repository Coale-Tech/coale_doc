---
title: Administration
order: 60
---

This section is for the person who runs Journey Management on a site: what runs in the background, what the app sends and to whom, which API calls the portal uses, where to look when something fails, and how to load data. It was written by reading the app's source and exercising it on a sandbox site, so it records the application **as it behaves today**, including defects. Read [Troubleshooting](./troubleshooting.md) first if something is not working; several visible symptoms (Command Center server error, SOS failing, missed-check-in alerts never arriving, portal pages that cannot load) have known causes in the code.

| Page | What it covers |
|---|---|
| [Scheduled jobs](./scheduled-jobs.md) | The three scheduler entries and the two Journey Plan document events: what each does, how it fails, and why the 15-minute job's failures are invisible |
| [Notifications](./notifications.md) | Every e-mail, SMS, push, comment and ToDo the app creates, who receives it, what must be configured, the inbound threat-alert webhook, and what is not connected |
| [Portal and API reference](./portal-api.md) | The `/journeyguard` traveller portal and every whitelisted method with signature, permission, errors and return shape |
| [Logs and error messages](./logs-and-error-messages.md) | Where records of activity live, every Error Log title, every validation and portal message |
| [Troubleshooting](./troubleshooting.md) | Ten verified known issues with exact error text and cause, status-field mismatches, and a symptom table |
| [Data and fixtures](./data-and-fixtures.md) | What install creates, the empty fixture files, importing the two workflows, roles, demo data and its teardown warning |

## Settings that live outside the Desk forms

| Setting | Where | Used for |
|---|---|---|
| `webhook_secret` | `site_config.json` | Shared secret for the provider webhook; with no value every webhook call is refused |
| `isos_api_key`, `isos_base_url` | `site_config.json` | Read by the International SOS adapter, which is a placeholder that raises `International SOS integration not yet configured` |
| `mute_emails` | `site_config.json` | Frappe-wide e-mail suppression; the app's SOS and missed-check-in e-mail respects it |
| SMS gateway | Desk → SMS Settings | Required for any SMS; see [Notifications](./notifications.md#sms) |
| Risk provider, weights, thresholds | Desk → [Travel Policy](../reference/travel-policy.md) | Risk scoring and the daily sync |

`google_maps_api_key`, mentioned in the app's INSTALL.md, is not read by any code.

## Checklist for a new site

1. Install the app and run migrate; confirm the Travel Policy exists and decide whether to keep the Mock provider ([why it matters](./troubleshooting.md#5-risk-scores-overwritten-daily-by-the-mock-provider)).
2. Create the roles and import the two workflows ([Data and fixtures](./data-and-fixtures.md)).
3. Configure SMS Settings and give every recipient a mobile number if you want SMS.
4. Set `webhook_secret` if a provider will push alerts.
5. Tick *Create Log* on the `check_overdue_checkins` Scheduled Job Type so that its failures are visible.
6. Build the portal (`bench build --app journey_management`) and open `/journeyguard`.
