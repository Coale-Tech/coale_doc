---
title: Mobile app
order: 40
---

Structure of the Android app in `mobile/android/` of the app repository, how it talks to the server, and what is and is not wired up. For operating it see [Mobile app administration](../administration/mobile-app-administration.md).

## Project facts

| Item | Value |
|---|---|
| Language and UI | Kotlin, view binding, Material components; fragments for most screens, activities for capture flows |
| Application id / package | set in `app/build.gradle.kts` (`applicationId`); the Kotlin package is under `src/main/java/com/<vendor>/guardaops` |
| SDK levels | min 26, target 35, compile 35 |
| Version | `versionName` 1.0.0, `versionCode` 1 |
| Build config fields | `API_BASE_URL` (debug `http://10.0.2.2:8046`, release placeholder `https://example.com`), `SITE_NAME` |
| Local storage | Room 2.7 over SQLCipher (`net.zetetic:android-database-sqlcipher`), database `guardaops_offline.db`, key from the Android keystore (`DatabaseKeyProvider`) |
| Background | WorkManager 2.9 |
| Face matching | on-device: Google ML Kit face detection (`face-detection` 16.1.7), TensorFlow Lite embedding model (`tensorflow-lite` 2.16.1), cosine similarity |
| Push | Firebase Cloud Messaging is disabled (dependency commented out) |
| Tests | `app/src/test/.../CosineSimilarityTest.kt` only |
| Languages | `res/values` (English) and `res/values-fr` (French); night theme resources exist |

[Unverified: the embedding model file itself was not inspected.]

## Source map (`src/main/java/com/<vendor>/guardaops/`)

| Folder / file | Contents |
|---|---|
| `SplashActivity`, `SiteUrlActivity`, `LoginActivity` | Launcher, site URL entry and validation, login. The splash routes to site URL, login or the main screen based on `SessionManager`. |
| `NativeMainActivity` | The main screen actually used: toolbar, role-based bottom navigation, fragment container; on create it registers the device and checks for updates. |
| `MainActivity`, `NativeBridge`, `NativeScreenLauncher`, `NativeResultViewModel` | An earlier WebView shell that loaded the web app at `/guardaops/...` and exposed device functions to JavaScript. **Not declared in the manifest**, so unreachable. |
| `RoleNavConfig` | Role to bottom-navigation map (see [Mobile app administration](../administration/mobile-app-administration.md#navigation-by-role)). |
| `SessionManager` | Site URL (plain prefs), API key, secret, user, role, employee, name (encrypted prefs), 8-hour session expiry, auth header `token <key>:<secret>`. |
| `api/FrappeApi.kt` | Minimal HTTP client: `callMethod(method, params)` posts JSON to `/api/method/<method>` with the auth header (15 s connect and read timeouts), throws `ApiException` with the status code on non-200. |
| `util/ErrorHandler.kt`, `DateFormatter.kt` | User-friendly error text, date formatting. |
| `fragments/` (29 files) | One fragment per screen: Dashboard, Roster, Coverage, Occurrences, OccurrenceDetail, Team, TeamDetail, ClientSites, ClientSiteDetail, DeploymentDetail, StandbyPool, Profile, SOS, Overview, KPI, Escalations, NoShowTracker, AttendanceReview, EnrollmentAudit, DeviceManagement, Sync, Audit, Config, More, Reports, DeploymentReport, HoursSummary, MonthlyCompliance, Reconciliation. |
| `CheckInActivity`, `CheckOutActivity`, `NewOccurrenceActivity`, `CreateDeploymentActivity`, `CreateGuardTeamActivity`, `CreateStandbyPoolActivity` | Form-style activities launched from fragments. |
| `face/` | `FaceEnrollActivity` (three angles), `FaceVerifyActivity`, `FaceDetectorHelper`, `FaceEmbeddingHelper`, `CosineSimilarity` (match when similarity is at least the threshold, default 0.75), `TemplateEncryption`. |
| `sync/` | `OfflineDatabase` (Room entities `offline_actions`, `roster_cache`, `template_cache` and their access objects), `OfflineSyncWorker`, `TemplateSyncWorker`, `ConfigCache`, `ConnectivityMonitor`. |
| `notification/` | `NotificationChannels` (five channels created at start) and a commented-out Firebase service. |
| `sms/SmsFallbackModule.kt` | Sends an SOS text through the phone's SMS manager. Not called. |
| `security/` | `IntegrityChecker` (root, debug, emulator, signature), `SecurityAudit` (logs results at start), `DatabaseKeyProvider`. |
| `mobile/shared/config/environments.json` | Shared environment configuration at the `mobile` level. [Unverified: not read and not referenced by the Android sources searched.] |

## Server calls used

The caller matrix in [Developer API reference](api-reference.md#who-calls-what) lists every method and which client uses it. The Android app uses 32 distinct custom methods, plus the generic `frappe.client.get`, `get_list`, `save`, `call` and `attach_file`.

## Screens by role

The bottom navigation per role is in the administration page. Screens reached from **More** or from inside other screens include client sites, deployment detail (with replacement approval), team detail (members, create team), standby pool (open deployments, available guards, assign, create pool), and the four KCC-format reports (deployment, hours summary, monthly compliance, reconciliation).

## Check-in flow in the app

1. Roster fragment lists the next 7 days from `get_my_roster`; each item carries the site's latitude, longitude and geofence radius.
2. Tapping Check In opens `CheckInActivity` with the deployment and the radius. It reads the last known GPS fix, computes the distance with the haversine formula and, outside the radius, shows a warning toast but does not block.
3. The guard may run face verification (`FaceVerifyActivity`) first; the result sets `face_verified` and `face_confidence`. A failed match allows three attempts in all (two retries); then a PIN override button appears and the PIN is checked on the server with `face.verify_supervisor_pin`. Each attempt is reported with `face.log_verification_attempt`.
4. An optional override spinner offers `Supervisor Override` or `Manual GPS`; the value is sent as `override_method`.
5. The app calls `mobile.check_in`. The server is the authority: outside the geofence and without an override it throws the distance error.

## Offline design versus the current code

Designed: queue actions with a `priority` (SOS first) in `offline_actions`, sync every 15 minutes and on connectivity restore with exponential back-off, cache rosters and face templates for offline verification.

Verified in the source (code read, not run):

- `OfflineSyncWorker` and `TemplateSyncWorker` are scheduled at app start and `ConnectivityMonitor` triggers a one-off sync.
- The only reader of the queue is the sync worker; no code inserts `OfflineAction` rows, and the screens call `FrappeApi.callMethod` directly.
- `ConfigCache.assignedSite` is only read, never set, so the template worker exits early.
- The roster cache entity has no readers.
- Face enrollment's activity result is not consumed (see [Troubleshooting](../administration/troubleshooting.md#known-issues)).

Treat offline operation as not working until a build proves otherwise.

## Building

```bash
cd apps/coale_guardaops/mobile/android
./gradlew assembleDebug       # or open the project in Android Studio
```

Set `API_BASE_URL` for your release build in `app/build.gradle.kts` before `assembleRelease`; the network security configuration permits cleartext HTTP and should be tightened for production. Firebase needs `google-services.json` and the commented dependency and plugin lines in the Gradle files, then the commented service class.

## Related

- [Mobile app administration](../administration/mobile-app-administration.md), [Web frontend](web-frontend.md), [Developer API reference](api-reference.md)
