---
title: Troubleshooting
order: 61
---

Symptom-driven guide for administrators. Each entry gives the message or behaviour you see, what produces it, and what to do. Validation messages are listed with their causes in [Error Messages](error-messages.md); where to read details is in [Logs](logs.md).

## Access

| You see | Cause | Do |
|---|---|---|
| `Not permitted` when the SPA or an API call loads | The user has no fleet role | Add Fleet Manager (or another role listed in [Roles and Permissions](../getting-started/roles-and-permissions.md)) |
| Coale Fleet is missing from the Apps screen | The apps screen entry is shown only to users with a fleet role | Assign a role and reload |
| A button on Fleet Settings answers `Not permitted` | Test and sync calls require System Manager or Fleet Manager | Use one of those roles |
| Mobile login answers `Too many failed attempts. Please try again later.` | The address reached **Login Max Attempts** and is blocked for **Login Block Duration** | Wait for the block period; check the `Security: login_blocked` entries in the [Fleet Audit Log](../reference/fleet-audit-log.md) |

## Ruptela telematics

| You see | Cause | Do |
|---|---|---|
| `Telematics integration is disabled` or `Telematics integration is not enabled` | **Enable Telematics Integration** is off | Tick it in Fleet Settings and save |
| `API key not configured` / `Telematics API key is not configured` | No key stored | Enter the key and save |
| `Authentication failed. Please check your API key.` | Ruptela rejected the key | Replace the key with one from your Ruptela account |
| `Could not connect to API server. Check the URL.` | The URL is wrong or unreachable from the server | Check **Ruptela API URL** and outbound network access |
| `Connection timed out. Please try again.` | No answer within the request timeout | Retry; raise **Request Timeout (seconds)** if the link is slow |
| No new events or positions | **Enable Automatic Position Sync** is off, or the scheduler is not running | See "Scheduled jobs" below |
| A vehicle has no device | The device was never synchronised or the Ruptela object has no matching plate | Press **Sync Vehicles & Drivers** and check the Telematics Device list |
| Events are not linked to trips | They were imported before the trip existed | Press **Link Events to Trips** |

Remember to **save Fleet Settings once** after installation so that retry and timeout defaults are stored (see [Fleet Settings](../getting-started/fleet-settings.md)).

## Scheduled jobs

| You see | Cause | Do |
|---|---|---|
| No reminders, no cost summaries, no syncs | The site scheduler is off or paused | `bench --site your-site.example enable-scheduler` and check `bench --site your-site.example doctor` |
| A job did not run at the expected time | Cron jobs run at fixed times (every 15 and 30 minutes, hourly, daily, weekly, monthly) and are not changed by Sync Interval | See [Scheduled Jobs](scheduled-jobs.md) |
| Reminders reach nobody | Reminders are sent as notifications to users with the Fleet Manager role | Give at least one active user that role |

## Trips and accounting

| You see | Cause | Do |
|---|---|---|
| Completing a trip is refused with a missing-account message | A Trip Expense Type has no expense account, or no payable/cash account is available | Set the Expense Account on the type; set Payable Account on the trip or Default Cash Account on the company |
| No Journal Entry after completion | The trip has no expenses and no external-station fuel | Expected: only trips with expenses or external fuel post a journal |
| Fuel cost counted twice | A `Fuel` expense row exists on a trip that also has Fuel Entries | Remove the expense row |
| Trip cannot be started | It is not submitted, or not Planned | Submit it; see [Trip Lifecycle](../workflows/trip-lifecycle.md) |

## Fuel

| You see | Cause | Do |
|---|---|---|
| `Insufficient fuel in {0}` | The tank warehouse holds less than the entry issues | Receive fuel into the warehouse first |
| `No active calibration chart found for warehouse {0}` | The tank has no active chart | Create one under [Tank Calibration Chart](../reference/tank-calibration-chart.md) |
| A new vehicle has no fuel tank warehouse | The vehicle is a Trailer, or no company could be determined | Set the vehicle's company or Default Company; trailers have no tank |
| Warehouse names end with an unexpected abbreviation | **Custom Company Abbreviation** is set | Clear it to use the company abbreviation |

## Web application

| You see | Cause | Do |
|---|---|---|
| `/coale-fleet` shows a blank page or old screens | Assets were not rebuilt or the browser cached an old bundle | Run `bench build --app coale_fleet`, restart, and hard-reload the browser |
| A deep link such as `/coale-fleet/trips/<id>` returns not found | Website route rules were not loaded | Restart the bench so `hooks.py` is re-read |
| SPA pages show no data but the Desk does | The user has Desk permission but no fleet role for the API guard | Add a fleet role |

## Reporting a problem

Send the exact message, the document name, the time, and the matching Error Log entry (see [Logs](logs.md)) to `docs@coale.tech`.
