---
title: Mobile app administration
order: 70
---

How to install, connect, monitor and support the Android app that guards and supervisors use with Coale GuardaOps. For the code structure see [Developer: mobile app](../developer/mobile-app.md).

## What the app is

The Android app (Kotlin, minimum SDK 26, target SDK 35, version `1.0.0`, version code 1) is a native shell: native screens for check-in, check-out, incident reporting, team creation, standby pool, face enrollment and face verification, plus fragments that call the server's whitelisted methods. It stores the site URL, the API key pair and an offline database on the phone. Everything it shows comes from the site's [API](api-reference.md); there is no separate backend.

Permissions requested in the manifest: Internet, fine and coarse location, camera, send SMS, post notifications.

## Connecting a phone

1. **Site URL screen.** The user types the site address. A bare IP address, `localhost` or `10.0.2.2` gets `http://` prefixed; anything else gets `https://`. The app calls `/api/method/frappe.ping` (10 s timeout) and accepts the site only if the reply message is `pong`. Failure texts: `Please enter your site URL`, `Could not connect to site. Check the URL and try again.`, `Connection failed: <reason>`.
2. **Login screen.** The app posts the username and password to `coale_guardaops.api.auth.mobile_login`. The server authenticates like the Desk login, then returns the user's API key and secret, creating them if the user has none, and the full name. The phone keeps the key pair in encrypted preferences (AES-256) and sends `Authorization: token <key>:<secret>` on every call. On failure the server's message is shown (for example `Invalid login credentials`).
3. **Role lookup.** The app reads the first Role of the user starting with `GuardForce` and picks a bottom navigation set from it (table below). If the lookup fails or the user has none, the default set (the Ops Manager layout) is used.
4. **Device registration.** After login the app calls `register_device` with the Android ID, platform, OS version and app version. This creates or updates a [Mobile Device](../reference/mobile-device.md) record (name = device ID) linked to the user's Employee and sets its `last_seen`.
5. **Update check.** `check_app_update` is called with the app's version; see below.

The user must have an Employee record whose **User ID** is the login user, otherwise `register_device` and most mobile methods answer `No Employee record linked to your user account`.

### Session length

The phone treats a login as valid for 8 hours (`SESSION_TIMEOUT_MS`). After that the app returns to the login screen. This is enforced only on the phone: the API key and secret stay valid on the server until regenerated. To lock a lost phone out, regenerate the user's API secret in the User form or disable the user; that stops all calls made with the stored token.

`ConfigCache` also holds a `session_timeout_ms`, a face threshold and a geofence default with hard-coded fallbacks (8 h, 0.75, 200 m), but nothing in the code writes server values into them. In practice these values are fixed in the app; the radius that is actually enforced is the **Geofence Radius (meters)** on each [Client Site](../reference/client-site.md) (checked on the server), and the face threshold actually used is the one the face screen is launched with (default 0.75).

## Navigation by role

| Role | Bottom navigation |
|---|---|
| GuardForce Guard | Home, Roster, SOS, Profile |
| GuardForce Site Supervisor | Home, Team, Enroll, Incidents, More |
| GuardForce Ops Manager | Home, Coverage, Incidents, Reports, More |
| GuardForce Country Manager | Home, Overview, Incidents, Reports, More |
| GuardForce Regional Director | Home, KPIs, Escalations, Reports, More |
| GuardForce Admin | Home, Coverage, Incidents, Reports, More |
| none / other | Home, Coverage, Incidents, Reports, More |

The menu is only navigation: the server still checks permissions on every call. A user holding several GuardForce roles gets the layout of whichever role the lookup returns first (limit 1, no sort), so assign one primary role per mobile user.

## Offline behaviour and sync

Two background workers (Android WorkManager, require network):

| Worker | Schedule | Job |
|---|---|---|
| Offline action sync | every 15 minutes, plus one-off runs when connectivity returns | Sends queued actions in one batch to `coale_guardaops.api.sync.sync_offline_actions`, SOS first by design. Exponential back-off starting at 30 s; an action with 5 failed retries is marked failed. |
| Face template sync | every 6 hours, plus one-off runs on app launch | Downloads face templates for the configured site through `coale_guardaops.api.face.get_face_templates`, comparing the template hash to skip unchanged ones, and purges cached templates of employees no longer returned. |

On the server each action replayed from a phone writes an [Offline Sync Log](../reference/offline-sync-log.md) (if the phone's device ID is a registered Mobile Device) with status `Synced`, `Failed` or `Conflict`. A deployment already checked in is reported as synced with the note `already_checked_in`, so replays are safe.

> **Verified gaps in the Android source (code read, not run on a device):**
> - Nothing in the app code writes the assigned site into the local config (`assignedSite` is only read). Because the template worker returns immediately when no assigned site is stored, templates are not downloaded by this worker in the source as it stands, so offline face verification has no cached templates. Verify on a real device before relying on offline face matching.
> - The offline database access object for queued actions is read only by the sync worker; no screen in the source inserts into it. Check-in, check-out and incident screens call the server directly, so offline queuing is likely to be inactive. [Inference: from a search for the queue insert calls; confirm on a device by switching to flight mode and recording an incident.]
> - Face enrollment results are not sent to the server by any Android code (see [Troubleshooting](troubleshooting.md#known-issues), item 11).
> - The SOS SMS fallback module exists but nothing calls it (see [Troubleshooting](troubleshooting.md#known-issues)).

## Push notifications

The Android project defines five notification channels (SOS Alerts, Shift Reminders, No-Show Warnings, Incident Updates, Sync Status) but the Firebase messaging service is entirely commented out, the Firebase dependency is disabled in the build file and the server's `send_push_notification` only counts devices and writes a log line. No push message is delivered today. See [Notifications](notifications.md).

## Updating the app

`check_app_update(current_version)` is guest-callable. It returns `update_available: false` unless a DocType **GuardForce Settings** exists with a `latest_app_version`. That DocType is not part of the sandbox database (and not among the module's DocTypes in the source tree that were read); without it the method never offers an update. When it exists, a version different from the phone's offers a **Download** link built from `<site url><download_url>`; the default download URL is a hard-coded `/files/...-GuardaOps-v1.0.0.apk` path in `check_app_update`. [Unverified: GuardForce Settings fields beyond `latest_app_version` and `app_download_url` are not defined in this repository.]

To distribute an update: upload the APK to the site's Files, make it public, and set the two settings fields if the DocType has been created.

## Building and signing

The debug build points at `http://10.0.2.2:8046` (the emulator's host address); the release build placeholder is `https://example.com` and must be replaced before building. The app is entered by typing the site URL, so the build-time value is only a fallback. The network security configuration permits **cleartext HTTP** for all hosts ("for development"); tighten it before shipping outside a test environment so the API token is never sent over plain HTTP.

Local database: SQLCipher-encrypted Room database `guardaops_offline.db` with a key derived from the Android keystore. If opening fails the app deletes and recreates the database, which discards queued offline actions.

## Device security checks

On launch the app runs an integrity audit (rooted, debug build, emulator, signature validity). It only writes warnings to the device log; it does not block the app and nothing is sent to the server. The audit's own comment says findings flag the device in Face Verification Log, but no such upload exists in the code.

## Supporting a user

| Symptom | Check |
|---|---|
| Cannot add the site | URL reachable from the phone; reply to `/api/method/frappe.ping` is `pong`; HTTPS certificate valid. |
| Login fails | User enabled, password correct, `Invalid login credentials` otherwise; user must be able to reach the API (not blocked by IP restriction). |
| Logged in but "No Employee record linked to your user account" | Set **User ID** on the Employee form. |
| Check-in refused with the distance message | Site latitude/longitude missing or wrong, or radius too small; see [Client Site](../reference/client-site.md). |
| Device not listed | Open the app once online after login; look in [Mobile Device](../reference/mobile-device.md). `last_seen` shows the last registration, which happens at login and app start, not on every sync. |
| Guard sees an empty roster | `get_my_roster` returns deployments for today and the next 7 days for the Employee linked to the user. Publish the roster; see [Roster Schedule](../reference/roster-schedule.md). |

## Related

- [API reference](api-reference.md), [Notifications](notifications.md), [Data retention](data-retention.md)
- [Developer: mobile app](../developer/mobile-app.md)
