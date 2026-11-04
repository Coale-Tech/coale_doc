---
title: Logs and error messages
order: 40
---

Where to look when something goes wrong, and what each message the app produces means. Message texts are quoted from the source; placeholders appear as `<...>`.

## Where problems are recorded

| Place | What lands there |
|---|---|
| **Error Log** (Desk list, standard Frappe) | Exceptions the app catches and logs with `frappe.log_error`: titles are listed below. |
| **Scheduled Job Log** (standard) | Every scheduler run of the [jobs](scheduled-jobs.md) and its outcome. |
| **Email Queue** (standard) | Client occurrence e-mails and their delivery errors. |
| **SMS Log** (standard, if SMS Settings is configured) | SOS texts sent by the server. |
| [Face Verification Log](../reference/face-verification-log.md) | One row per face check-in attempt (kept for 12 months). |
| [Offline Sync Log](../reference/offline-sync-log.md) | Outcome of each action replayed from a phone. |
| [Translation Failure Log](../reference/translation-failure-log.md) | Fields whose automatic translation failed. Not visible on the sandbox site because its database predates this DocType. |
| Server log (`logs/<site>.log` and worker logs under the bench `logs` folder) | Info lines from `frappe.logger()`: push placeholder, data retention counts. |
| Android app | Android logcat only (tags such as `SmsFallback`, `OfflineSyncWorker`, `TemplateSyncWorker`, `IntegrityChecker`, `SecurityAudit`); nothing is uploaded to the server. |

## Error Log titles written by the app

The **Method** column of an Error Log row holds the title. For the Translation and Localization entries the app passes the sentence first and the label (`Translation`, `Localization`) second; Frappe's `log_error` only swaps these when the first argument is multi-line, so in the Error Log list those rows are titled with the sentence itself and the body contains just the word `Translation` or `Localization`. Search by the sentence.

| Error Log title | Raised by | Meaning and action |
|---|---|---|
| `Face Verification Log creation failed` | `check_in` (mobile API) | The check-in succeeded but the verification log row could not be created (for example a missing field on an outdated database). Run `bench migrate`. |
| `SOS SMS fallback failed` | `send_sos` | Unexpected error while preparing the SOS SMS. The SOS Occurrence exists. |
| `SOS SMS send failed` | `_send_sos_sms` | The SMS gateway rejected the message or SMS Settings is incomplete. Check **SMS Settings**. |
| `Occurrence notification failed for <occurrence>` | Occurrence after insert | The client e-mail could not be queued. Check the Email Account. |
| `DeepL API key not configured` (body: `Translation`) | `call_deepl` | `deepl_api_key` is missing from `site_config.json`. See [Translation](translation.md). |
| `DeepL translation failed: <error>` (body: `Translation`) | `call_deepl` | HTTP or response error from DeepL (timeout 10 s). |
| `Document <doctype>/<name> not found for translation` (body: `Translation`) | background translation job | The record was deleted before the job ran. |
| `Translation error for <doctype>/<name>.<field>: <error>` (body: `Translation`) | background translation job | Any other failure; a Translation Failure Log row is also written. |
| `send_localized_message failed for user <user>: <error>` (body: `Localization`) | localisation helper | Language lookup or string formatting failed; the untranslated template is used. |

## Messages shown to users

### Check-in, check-out and deployments

| Message | When |
|---|---|
| `This deployment is not assigned to you` | The caller is not the deployment's employee (mobile API check-in and check-out). |
| `Can only check in for today's deployment` / `Can only check out for today's deployment` | Deployment date is not today (mobile API). |
| `Cannot check in from status '<status>'. Deployment must be Scheduled or No-Show.` | Check-in on a Checked-In, Checked-Out or other status. |
| `Cannot check out from status '<status>'. Guard must be Checked-In first.` | Check-out before check-in, or twice. |
| `You are <n>m from the site. Must be within <r>m to check in.` | GPS outside the geofence and no override method given. The radius is the site's **Geofence Radius (meters)**, default 200. |
| `No Employee record linked to your user account` | The logged-in user has no Employee with that `user_id`. |
| `Client Site '<name>' not found` | `create_deployment` with an unknown site. |

![A Desk message "You are 4102075m from the site. Must be within 250m to check in."](../images/check-in-and-check-out-02-desk-geofence-error.png)

The Desk **Check In** button on a Guard Deployment calls `coale_guardaops.api.mobile.check_in` with `latitude: 0, longitude: 0` hard-coded in `guard_deployment.js`. For a site that has coordinates the check is therefore always made from latitude 0, longitude 0 and fails with this message (the sandbox example above is 4,102,075 m from a site with a 250 m radius). Desk check-in only works for sites without coordinates; otherwise check in through the app.

### Rosters, teams, standby

| Message | When |
|---|---|
| `Period End must be after Period Start` | Saving a [Roster Schedule](../reference/roster-schedule.md) with end on or before start. |
| `Employee <name> is assigned to multiple posts on <day> for shift <shift>` | The same employee appears on two roster lines for the same weekday and shift type. |
| `Created <n> deployment records` | Info after `publish()`. |
| `<name> is already in team '<team>' for the same site and shift.` | [Guard Team](../reference/guard-team.md) member conflict. |
| `<name> is not available` | Standby guard row is not `Available`. |
| `Guard row not found` | Standby row name does not exist on the pool. |
| `Cannot assign to deployment in '<status>' status. Only Scheduled or No-Show deployments can receive replacements.` | Standby assignment to a deployment in another status. |
| `Assigned <name> to <deployment>` | Info after a successful standby assignment. |
| `This deployment is not a replacement` | `approve_replacement` on a deployment whose `is_replacement` is 0. |

### Biometrics

| Message | When |
|---|---|
| `Biometric consent is required before face enrollment` | Enrollment without a consent record. |
| `Consent has been withdrawn. Cannot enroll.` | The linked consent is withdrawn. |
| `Consent does not belong to this employee` | Consent and enrollment name different employees. |
| `Active enrollment already exists: <name>. Revoke it first.` | A second Active enrollment for the same employee through the form. The API method revokes the old one automatically instead. |
| `Active consent already exists for <employee>: <name>` | A second non-withdrawn consent of the same type. |
| `No active biometric consent found` | Withdrawal with no consent; or `No active biometric consent found for <employee>` when enrolling. |
| `No supervisor PIN configured for this site` / `Invalid PIN` | Returned (not thrown) by the PIN verification. |

### Other

| Message | When |
|---|---|
| `Select a Guard Kit first` | The `populate_from_kit` method called on a Guard Asset Issue with no kit selected (no Desk button calls it). |
| `No active Client Site found. Please contact your administrator.` | SOS from a user with no deployment today when the system has no Active Client Site. |
| `Unknown action type: <type>` | Offline sync with an unrecognised action (reported as `failed` in the result). |
| `deployment_name is required` | Offline sync payload without a deployment (reported as `failed`). |
| `Client Site '<name>' already exists` | Quick-creating a site with an existing name. |
| `Invalid login credentials` | Wrong user or password at `mobile_login` (Frappe core text). |

## Error texts on the phone

The Android app maps failures to short messages (`ErrorHandler`): `No internet connection` (host unreachable or connection refused), `Server timeout — try again`, `Session expired — please login again` (HTTP 403), `Not found` (404), `Server error — please try again` (500), `Something went wrong` (any other status or exception). HTTP 417 validation errors from the server, such as the geofence message, are therefore shown as `Something went wrong` by this helper unless the screen reads the server message itself.

## Related

- [Troubleshooting](troubleshooting.md), [Scheduled jobs](scheduled-jobs.md), [Notifications](notifications.md)
