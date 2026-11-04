---
title: Destination Risk Intelligence
order: 90
---

Destination risk is the input to every journey's risk score. This page covers how destination profiles are created and kept up to date (by hand, by the daily sync and by the inbound alert webhook) and how they feed the rest of the app.

## Goal

Every country (or country and city) that travellers visit has a [Destination Risk Profile](../reference/destination-risk-profile.md) with six scores and written guidance, so that a Journey Plan gets a meaningful destination score.

## Prerequisites

- Roles: **TRM Manager** (read, write, create) or **Security Officer** (read, write, create, delete) or System Manager. Journey Manager and Journey Executive can read. The **Journey Security Officer** role has no permission on this DocType.
- Countries exist in the stock **Country** list (the Country field links to it).
- The [Travel Policy](../reference/travel-policy.md) exists (it is created at install); its **Risk Intelligence Provider** decides what the daily sync does.

## Steps

### 1. Create a profile

**Journey Management → Destination Risk Profile → Add Destination Risk Profile** (`/app/destination-risk-profile/new`).

![Destination Risk Profile form](../images/destination-risk-profile-01-form.png)

| Field | Notes |
|---|---|
| Country (required) | Link to Country. |
| City | Optional. With a city the record is named `<Country>-<City>` (for example `Kenya-Kisumu`); without one it is named after the country (`Kenya`). Naming is done in `autoname`, so the name cannot be changed by editing the fields later. |
| Overall Risk Level (required) | Low, Moderate, Medium, High, Extreme. **A label only**: it is not read by scoring, and the daily sync does not change it. Set it consistently with the scores. |
| Data Source | Free text, for example your analyst's name or the provider. |
| Last Updated | Set to the current time on every save. |
| Six scores | Political Stability, Security Threat, Crime Level, Health Risk, Natural Disaster Risk, Infrastructure Quality. Integers 1 to 10. For the first five a higher number is more dangerous; for **Infrastructure Quality** 10 is the best. A value of 0 or empty is accepted and means "not scored". Any other value outside 1-10 is refused: `<Label> must be between 1 and 10`. |
| Recommended Precautions, Cultural Considerations, Local Laws and Regulations | Rich text for briefers. |
| Emergency Numbers | Rows: service (Police, Ambulance, Fire, Embassy, Other), number (required), notes. |

![Destination Risk Profile form, lower part](../images/destination-risk-profile-02-form-part-2.png)

![Destination Risk Profile list](../images/destination-risk-profile-03-list.png)

### 2. Link it to journeys

In a Journey Plan's **Destinations** table, pick the profile in each row's **Destination Risk Profile** field. On submission the plan's destination score is the average of the linked profiles' scores (infrastructure inverted: `11 - score`, scaled to 0-100). Rows without a profile add nothing; if no row has a profile the destination score is 50. Full formula: [Risk-scored journey plan](./risk-scored-journey-plan.md#what-happens-in-the-background).

Worked example from the sandbox: the profile `Kenya-Kisumu` with its six scores gives a destination score of 46.67 on journey `JG-JP-2026-00017`, and the Risk Assessment `JG-RA-2026-00031` rates it Moderate.

### 3. Keep it current

There are three routes, and they interact:

| Route | What it does | Caveat |
|---|---|---|
| By hand | Edit the scores and save | Overwritten by the daily sync (next point) when the provider is Mock |
| Daily job `sync_risk_intelligence` | Asks the provider selected in Travel Policy for each profile's scores and saves changes | **With the default provider, Mock, every profile's six scores are replaced with random values around a per-country base every day**, including values you typed. With *International SOS* the job logs `International SOS integration not yet configured` for every profile and changes nothing. There is no switch to turn the job off except stopping the Scheduled Job Type `journey_management.tasks.sync_risk_intelligence` in Desk |
| Webhook `receive_threat_alert` | Lets an external provider push an alert | Writes comments and an Error Log; never changes scores. Requires `webhook_secret` in `site_config.json` |

See [Scheduled jobs](../administration/scheduled-jobs.md#sync_risk_intelligence-daily) for the job in detail and [Troubleshooting](../administration/troubleshooting.md#5-risk-scores-overwritten-daily-by-the-mock-provider).

To stop the random overwrite on a production site, in **Desk → Scheduled Job Type** open `journey_management.tasks.sync_risk_intelligence` and tick **Stopped**. [INFERENCE: the Scheduled Job Type form has a Stopped checkbox, and the sandbox record shows `stopped 0`; stopping it was not tried.]

### 4. Threat alerts by webhook (optional)

`POST /api/method/journey_management.api.webhook.receive_threat_alert`, `allow_guest`, JSON body with `provider`, `event_type` (`new_alert`, `update_alert`, `cancel_alert`), `country_code`, `alert_type`, `severity`, `title` (all required), plus optional `city`, `description`, `reference_id`, `issued_date`, `expiry_date`. The request must carry `X-Webhook-Signature`: the hex HMAC-SHA256 of the raw body using the `webhook_secret` from `site_config.json`. Without the secret, or with a wrong signature, the call fails with `Invalid webhook signature`. Example (shell; the site name, secret and body are yours):

```bash
BODY='{"provider":"test","event_type":"new_alert","country_code":"Kenya","alert_type":"Political Unrest","severity":"High","title":"Test alert"}'
SIG=$(printf '%s' "$BODY" | openssl dgst -sha256 -hmac "$WEBHOOK_SECRET" | sed 's/^.* //')
curl -X POST https://<site>/api/method/journey_management.api.webhook.receive_threat_alert \
  -H "Content-Type: application/json" -H "X-Webhook-Signature: $SIG" -d "$BODY"
```

[INFERENCE: built from the verification code in `api/webhook.py`; this exact command was not run, and it would add comments to live journeys in that country.]

What a `new_alert` does:

1. Adds an Info Comment `Threat Alert (<severity>): <title>` to every Destination Risk Profile whose **Country** equals `country_code`.
2. Adds an Info Comment to every **submitted** Journey Plan with `status` Approved or In Progress that has a destination row in that country.
3. Writes an Error Log `Threat Alert: <title>` as audit trail.

`update_alert` repeats the same processing; `cancel_alert` writes only an Error Log `Threat Alert Cancelled: <title>`. The match is against the Country **name** (for example `Kenya`), not an ISO code: send `Kenya`, not `KE`. Details and the failure modes are in [Notifications](../administration/notifications.md).

### 5. See the result

- [Destination Risk Trends](../reports/destination-risk-trends.md) lists every profile with its average score and the number of live journeys heading there. **Previous Score and Change are placeholders** (always 0 / equal to the current score), so the report shows no trend.
- Open a profile and read the **Comments** timeline for threat alerts.

![Destination Risk Trends report](../images/destination-risk-trends-01-report.png)

## What happens in the background

- `validate` checks the score range and stamps `last_updated`.
- The daily job runs `tasks.sync_risk_intelligence`; the provider class is picked in `api/risk_intelligence.get_risk_provider` from the Travel Policy.
- Two whitelisted methods, `fetch_country_risk(country_code)` and `fetch_active_alerts(country_code)`, return provider data on demand and need read permission on Destination Risk Profile. No screen calls them.

## Verify

- Save a profile with a score of 11: refused with `<Label> must be between 1 and 10`.
- Submit a journey that uses the profile: the Risk Assessment's destination score matches the average (see [Risk-scored journey plan](./risk-scored-journey-plan.md)).
- Run the sync once from the bench on a test site (`bench --site <site> execute journey_management.tasks.sync_risk_intelligence`) and check the profile's **Last Updated** and scores; expect them to change with the Mock provider.

## Common errors and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Scores change overnight | Mock provider | Stop the job or fill the scores after the run; see above |
| `Risk Sync Failed: <profile>` in Error Log | Provider error or a save failure | Read the Error Log message; with International SOS this is expected |
| Webhook returns `Invalid webhook signature` | No `webhook_secret`, missing header or wrong HMAC | Set the secret; sign the exact raw body |
| Webhook processed but nothing on journeys | Country not matched by name, or no submitted journey with Approved/In Progress `status` | Send the Country name; check the journey's `status` field |
| Destination score is 50 | No destination row has a profile | Link a profile in each row |

## Related pages

- [Reference index](../reference/README.md)
- [Destination Risk Profile](../reference/destination-risk-profile.md) · [Emergency Number](../reference/emergency-number.md)
- [Risk scoring (developer)](../developer/risk-scoring.md)
- [Destination Risk Trends](../reports/destination-risk-trends.md)
