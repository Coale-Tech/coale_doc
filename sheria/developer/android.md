---
title: Android
order: 60
---

Sheria has a native Android app in the `android/` folder of the app. It is a separate Kotlin project (Jetpack Compose) that signs in to your site, reads and writes records through the same server methods as the [web app](frontend.md), and adds phone features: biometric unlock, hearing reminders, offline reading of cached lists and hand-offs to the dialler, maps, calendar and WhatsApp.

This page describes the Android project in `apps/sheria/android`.

## Project facts

| Item | Value |
|---|---|
| Application id and namespace | `tech.coale.sheria` |
| Version | `versionName` 1.0, `versionCode` 1 |
| SDK levels | `minSdk` 26, `targetSdk` 36, `compileSdk` 36 |
| Language and tools | Kotlin 2.2.0 with the Compose plugin, Android Gradle Plugin 8.11.1, Java 17 |
| Modules | One module, `:app` |
| UI | Jetpack Compose with Material 3 and extended icons (Compose BOM 2025.06.01), `activity-compose` 1.10.1 |
| Networking | OkHttp 4.12.0 |
| Background work | WorkManager 2.10.1 and Kotlin coroutines 1.10.2 |

## Build

From `apps/sheria/android`:

| Command | Result |
|---|---|
| `./gradlew assembleDebug` | Debug APK. Allows plain HTTP, so you can point it at a local bench. |
| `./gradlew assembleRelease` | Release APK with code shrinking and resource shrinking (`proguard-rules.pro`). HTTPS only. |

Two local files are needed and are not committed:

- `local.properties` holds `sdk.dir`, the path to your Android SDK.
- `keystore.properties` holds the release signing details under the keys `storeFile`, `storePassword`, `keyAlias` and `keyPassword`. Keep the keystore file and this file out of version control and out of backups you share.

## Manifest

- Permissions: `INTERNET`, `USE_BIOMETRIC`, `POST_NOTIFICATIONS`.
- `MainActivity` is the only screen entry (single task per top, `adjustResize`).
- `ReminderReceiver` handles the hearing-reminder alarms and is not exported.
- A file provider with authority `<applicationId>.files` shares generated PDFs from `cache/share`.
- The debug build turns on cleartext traffic; the release build does not.

## Source map

All files are in `app/src/main/java/tech/coale/sheria/`.

| File | Contents |
|---|---|
| `App.kt` | The theme, the `Route` list, `MainActivity`, the root and the shell with the drawer and bottom tabs. |
| `Api.kt` | The HTTP client: sign-in, CSRF, cookies, caching and every server call. |
| `Home.kt` | Onboarding, the sign-in screen, Today and Calendar. |
| `Generic.kt`, `Screens.kt` | Generic list, detail and form screens. |
| `Modules.kt` | Per-DocType presets (list filters), detail tabs and action buttons. |
| `Settings.kt` | Profile, notifications, biometric lock, reminders, data import, e-filing status and admin settings. |
| `Reminders.kt` | Hearing reminders. |
| `Actions.kt`, `Activity.kt`, `Misc.kt`, `Premium.kt`, `Kit.kt` | Hand-offs to other apps, comments and activity, profile and login helpers, extra screens and shared widgets. |

## Sign-in and sessions

1. The sign-in screen asks for **Server**, **Email** and **Password**; **Change server** edits the server later. The server defaults to `https://`.
2. The app posts to `/api/method/login` with `usr` and `pwd`, then loads `https://<server>/sheria` and reads the CSRF token from the page. This is why the user must be allowed into the web app: a user without one of the four staff roles cannot finish signing in. See [Frontend access](../getting-started/frontend-access.md).
3. Cookies and the CSRF token are stored in the app's private preferences, and every request carries `X-Frappe-CSRF-Token`.
4. If the server answers 403, the app checks `frappe.auth.get_logged_user`; if the session is gone it shows "Session expired" and signs out. Signing out clears the cache.

## Data and offline

- Requests time out after 60 seconds, or after 8 seconds when a cached copy exists.
- GET responses are stored in the app's cache folder. If the network fails the cached copy is shown with the banner "Offline · last updated …" and a **Retry** button.
- Lists and records come from `/api/resource/<DocType>`, `frappe.client.get_count` and `frappe.client.submit`. Other calls: `frappe.desk.form.load.getdoctype`, `frappe.desk.search.search_link`, `sheria.api.get_dashboard_data`, `get_calendar_events`, `get_case_activities`, `get_report_data`, `search_employees`, `sheria.api_comments.list_comments` and `add_comment`, the invoicing methods `generate_invoice_from_legal_fees`, `create_case_sales_order` and `get_case_billing_status`, workflow calls (`frappe.model.workflow.get_transitions`, `apply_workflow`) and notification read calls.
- Because it uses `/api/resource`, the app is limited by the same Frappe permissions as Desk. Unlike the web app it does not use the Sheria DocType allow-list.

## Navigation

- Bottom tabs: **Today**, **Cases**, **Calendar**, **Fees**.
- Drawer groups: Business, Legal Practice, Client Services, Briefing (Daily briefs, Staff instructions), **Contracts & e-sign** (Contracts, Signature requests, Cloud sync, Conveyancing, Legal opinions, Legislative drafts), IP, Investigation and Counsel, Reports and Account.
- Contract detail tabs: Overview, Milestones, Versions, Signatures. Contract list presets: Draft, Active, Expiring.
- Signature request detail tabs: Overview, Signers. List presets: Sent, Signed, Declined.
- Conveyancing request detail tabs: Overview, Checklist (read-only).

## Actions

| Record | Button | Shown when | Effect |
|---|---|---|---|
| Contract | **For approval** | Status Draft or Under Review | Submits it for approval. |
| Contract | **Approve** and **Reject** | Status Pending Approval | Records the decision. |
| Contract | **Send for signature** | The contract's **Signature Request** field is empty | Opens a [Document Signature Request](../reference/document-signature-request.md) form pre-filled with the contract's DocType, name and title. Saving that form does not send it. |
| Signature request | **Send** | Status Draft | Calls `send_for_signature`, which sets the request to Sent and hands it to the provider; the Internal provider emails the signers. |
| Signature request | **Void** | Status Sent or Partially Signed | Voids it. |
| Attendance Fee Note | Submit, approve, reject | By status | Calls `submit_note`, `approve_note` or `reject_note`. |

Pressing **Send** or **Approve** on a live site can email people. Test against a sandbox site.

## Hearing reminders

1. A WorkManager job runs every 3 hours when the network is available, and once when the app starts.
2. It reads Scheduled Case Hearings for the next 14 days and sets alarms (`setAndAllowWhileIdle`, so timing is approximate): 18:00 the evening before, and two hours before the hearing, or 07:30 when the hearing has no time.
3. Notifications use the channel **Hearing reminders**. Tapping one opens the Legal Case; a **Directions** action appears when the hearing has a court.
4. Alarms are lost when the phone restarts and return at the next sync. Reminders are turned on or off in **Settings**.

## Settings screen

Profile, Notifications, biometric unlock (a lock screen using the system biometric prompt), the reminder switch, **Data import** (Legal Case, Case Hearing, Legal Fee, Customer and Contract) and e-filing status. System Manager and Legal Admin also see General, brand and billing, WhatsApp, Voice and daily brief, and AI review settings.

## Hand-offs to other apps

Phone dialler, SMS, WhatsApp (`wa.me` links), email, maps directions (`geo:`), calendar insert, and **share as PDF**, which downloads `frappe.utils.print_format.download_pdf` into `cache/share` and shares it through the file provider.

## Related pages

- [Frontend](frontend.md)
- [Frontend access](../getting-started/frontend-access.md)
- [E-signature](../workflows/e-signature.md)
- [Contracts](../workflows/contracts.md)
- [Hearings and reminders](../workflows/hearings-and-reminders.md)
