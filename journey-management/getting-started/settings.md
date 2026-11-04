---
title: Settings and Configuration
order: 20
---

Journey Management has three settings DocTypes (Travel Policy, Push Notification Settings, Alert Configuration), relies on two stock Frappe settings (SMS Settings, e-mail) and reads three keys from `site_config.json`. This page lists every one of them, says which DocType or file configures what, and says what each value actually changes in the running code. Where a setting is stored but not used, the page says so: do not promise the client behaviour that is not wired.

## Where each thing is configured

| What you want to control | Where | Used by code today |
|---|---|---|
| Risk score weights, rating thresholds, risk-intelligence provider | **Travel Policy** (single) | Yes |
| Check-in frequency per risk level, risk appetite, policy document | Travel Policy | Stored only |
| Firebase push credentials and per-event ticks | **Push Notification Settings** (single) | Credentials and ticks are read by `push_utils`, which nothing calls: no push is sent |
| Per-alert channels, priority, escalation, conditions | **Alert Configuration** (one record per alert) | Only for the grace-period query, which fails |
| SMS gateway (Twilio or another HTTP gateway) | Stock **SMS Settings** | Yes: SOS, geofence breach, missed check-in messages |
| Outgoing e-mail | Stock **Email Account** (default outgoing) and `mute_emails` in `site_config.json` | Yes: SOS and missed-check-in e-mails |
| Webhook shared secret for threat alerts | `webhook_secret` in `site_config.json` | Yes |
| International SOS credentials | `isos_api_key`, `isos_base_url` in `site_config.json` | Read by a placeholder adapter that always raises |
| Google Maps key | `google_maps_api_key` in `site_config.json` (per `INSTALL.md`) | **No**: nothing reads it |
| Who can do what | Roles on users | See [Roles and permissions](./roles-and-permissions.md) |

## Travel Policy

Menu: **Journey Management → Travel Policy** (`/app/travel-policy`). A single record; the install hook creates it. Full field table: [Travel Policy reference](../reference/travel-policy.md).

![Travel Policy form](../images/travel-policy-01-form.png)

| Field | Fieldname | Default after install | What it does |
|---|---|---|---|
| Policy Name, Policy Version, Effective Date | `policy_name`, `policy_version`, `effective_date` | empty | Documentation of the policy. Mandatory on the form. Not read by code |
| Risk Appetite | `risk_appetite` | | Low / Moderate / High. Stored; not read by any code path |
| Approved By, Policy Document | `approved_by`, `policy_document` | | Stored; not read |
| Destination Risk Weight | `destination_risk_weight` | 0.6 | Weight of the destination score in the overall score. Read at Journey Plan submit |
| Traveler Risk Weight | `traveler_risk_weight` | 0.4 | Weight of the traveller score. The two weights must add up to 1.0 (tolerance 0.01) or the save fails with `Destination Risk Weight and Traveler Risk Weight must sum to 1.0` |
| Low / Moderate / Medium / High Risk Threshold | `low_risk_threshold` ... `high_risk_threshold` | 20 / 40 / 60 / 80 | A score below Low is **Low**, below Moderate is **Moderate**, below Medium is **Medium**, below High is **High**, otherwise **Extreme**. All four are required and must ascend: `Risk thresholds must be in ascending order: Low < Moderate < Medium < High` |
| Check-in Frequency (Low Risk), (High Risk) | `check_in_frequency_low`, `check_in_frequency_high` | | Stored; the frequency used at run time is the one typed on each Journey Plan |
| Risk Intelligence Provider | `risk_intelligence_provider` | Mock | `Mock` or `International SOS`. Read by the daily risk sync and the two provider API methods |

Rules that surprise people (see [Risk scoring algorithm](../developer/risk-scoring.md)):

- A weight or threshold of `0` is replaced by the built-in default (the code uses `value or default`), so you cannot set a weight to exactly zero.
- Changing the policy does **not** re-score existing Risk Assessments. Scores are calculated once, when a Journey Plan is submitted.
- **Mock provider overwrites data.** With `Mock` selected, the daily `sync_risk_intelligence` job replaces the six sub-scores of every Destination Risk Profile with random numbers around a base value. Switch the provider only if you want that (training and demonstrations), and take care in production: see [Destination risk intelligence](../workflows/destination-risk-intelligence.md). `International SOS` is a placeholder that raises `International SOS integration not yet configured`.

## Push Notification Settings

Menu: **Journey Management → Push Notification Settings**. A single record created disabled. Reference: [Push Notification Settings](../reference/push-notification-settings.md).

![Push Notification Settings form](../images/push-notification-settings-01-form.png)

| Field | Fieldname | Meaning |
|---|---|---|
| Enable Push Notifications | `enable_push_notifications` | Master switch. When ticked, Firebase Project ID and Firebase Server Key become mandatory (`Firebase Project ID is required when push notifications are enabled.`, `Firebase Server Key is required when push notifications are enabled.`) |
| Firebase Project ID, Server Key (Password), Sender ID | `firebase_project_id`, `firebase_server_key`, `firebase_sender_id` | Credentials for Firebase Cloud Messaging. Obtain them from the Firebase console (create a Firebase project first, as `INSTALL.md` says) |
| Notify on Check-in Reminder / SOS Alert / Geofence Breach / Incident / Journey Status Change | `notify_on_*` | Default ticked. Read by `send_alert_push` |

> **Not connected.** No code in the app calls `send_alert_push` or `send_push_notification`, and the Vue portal never calls `register_device_token`. Enabling push sends nothing today; see [Notifications](../administration/notifications.md). The [Device Token](../reference/device-token.md) DocType holds the tokens a future client would register.

## Alert Configuration

Menu: **Journey Management → Alert Configuration**. One record per alert rule. Reference: [Alert Configuration](../reference/alert-configuration.md).

![Alert Configuration form](../images/alert-configuration-01-form.png)

| Field | Fieldname | Meaning |
|---|---|---|
| Alert Name (unique) | `alert_name` | Record name |
| Alert Type | `alert_type` | Geofence Breach, Missed Check-in, SOS Activated, Incident Reported, Schedule Deviation |
| Is Enabled | `is_enabled` | Default ticked |
| Priority | `priority` | Low, Medium, High, Critical (default High) |
| Send Email / Send SMS / Send Push | `send_email`, `send_sms`, `send_push` | Defaults 1 / 0 / 0. Ticking Send SMS requires an SMS gateway URL in SMS Settings, otherwise `SMS Gateway URL is not configured in SMS Settings. Please configure SMS Settings before enabling SMS notifications.` |
| Email Template, Escalation Minutes, Escalate to Role | `email_template`, `escalation_minutes` (default 30), `escalate_to_role` | Stored |
| Applies to Risk Rating, Custom Condition | `applies_to_risk_rating` (default All), `custom_condition` (Python) | Stored; the condition is never evaluated |

**What the code does with it.** The only reader is `tracking._get_grace_period_minutes()`, which looks up the enabled record of type *Missed Check-in* and selects `grace_period_minutes` and `escalation_delay_minutes`. The DocType has neither column, so the query fails with `OperationalError 1054 Unknown column 'grace_period_minutes'` and the overdue check-in job stops before it examines any journey. **SOS, geofence and e-mail/SMS routing never consult Alert Configuration.** The sandbox record `DOCS Missed Check-in Escalation` is a disabled sample. Details: [Overdue check-in escalation and SOS](../workflows/overdue-check-in-escalation-and-sos.md) and [Troubleshooting](../administration/troubleshooting.md#known-issues-verified-on-the-sandbox).

## SMS Settings (stock Frappe)

Menu: **Desk → SMS Settings**. The app sends SMS through Frappe's own sender, so it needs at least the **SMS Gateway URL**, the message and receiver parameter names and any static parameters your provider needs. The module header documents a Twilio set-up:

| SMS Settings field | Value |
|---|---|
| SMS Gateway URL | `https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Messages.json` |
| Message Parameter | `Body` |
| Receiver Parameter | `To` |
| Static parameters | `From` = your sender number; `Username` = account SID; `Password` = auth token |

Recipients are users with the roles **TRM Manager** and **Security Officer** that have a **Mobile No** on their User record. If the gateway URL is empty the send is skipped and an Error Log titled `SMS Alert Skipped — SMS Gateway Not Configured` is written. Full behaviour and message texts: [Notifications](../administration/notifications.md).

## E-mail

Alerts for SOS and missed check-ins are sent with `frappe.sendmail(..., now=True)` to every user holding **TRM Manager** or **Security Officer**. Set a default outgoing **Email Account** (Desk → Email Account). A site with `"mute_emails": 1` in `site_config.json` sends nothing; the documentation sandbox is configured that way.

## Site configuration keys

Edit `sites/<site-name>/site_config.json` (or use `bench --site <site-name> set-config <key> <value>`) and restart the bench so workers reload it.

```json
{
  "webhook_secret": "YOUR_SECRET",
  "isos_api_key": "...",
  "isos_base_url": "https://api.internationalsos.com",
  "google_maps_api_key": "YOUR_KEY"
}
```

| Key | Read by | Notes |
|---|---|---|
| `webhook_secret` | `api/webhook.py` `_verify_webhook_signature` | **Required to accept threat alerts.** Without it every call to `receive_threat_alert` is rejected and an Error Log `Webhook Security Configuration Missing` is written. The provider signs the raw request body with HMAC-SHA256 using this secret and sends the hex digest in the `X-Webhook-Signature` header. Share the secret with the provider |
| `isos_api_key`, `isos_base_url` | `InternationalSOSAdapter.__init__` | The adapter is a placeholder; every method raises `International SOS integration not yet configured`. `isos_base_url` defaults to `https://api.internationalsos.com` |
| `google_maps_api_key` | nothing | `INSTALL.md` lists it for the Command Center. No Python, JavaScript or HTML file in the app reads it (searched for `google_maps`, `maps.googleapis`), and the Command Center map panel is a static placeholder that mentions a "Journey Management Settings" page that does not exist. Setting the key changes nothing |

## Verify

1. Open Travel Policy: weights add to 1.0, thresholds ascend, Policy Name and Version filled in.
2. Submit a test Journey Plan ([Risk-scored journey plan](../workflows/risk-scored-journey-plan.md)) and check that the created Risk Assessment uses your weights.
3. For SMS: Desk → SMS Settings → send a test message to a number you own, before enabling any alert that depends on it.
4. For webhooks: see the signed-request example in [Destination risk intelligence](../workflows/destination-risk-intelligence.md#threat-alerts-by-webhook).

## Common errors and fixes

| Symptom | Fix |
|---|---|
| `Destination Risk Weight and Traveler Risk Weight must sum to 1.0` | Make the weights add up to 1.0 |
| `Risk thresholds must be in ascending order: Low < Moderate < Medium < High` | Reorder the thresholds |
| `All risk threshold fields are required` | A threshold is empty |
| Destination scores change by themselves every day | Provider is `Mock`; see above |
| `Webhook Security Configuration Missing` in Error Log | Set `webhook_secret` |
| `SMS Gateway URL is not configured in SMS Settings...` when saving an Alert Configuration | Configure SMS Settings first, or untick Send SMS |
| Command Center map shows "Google Maps integration requires API key configuration" whatever you configure | Not implemented; see the table above |
