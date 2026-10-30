---
title: Android Client
order: 40
---

Coale POS ships a native Android companion app (`android/`) alongside the web PWA. It is a full Kotlin/Compose application that communicates with the same Frappe backend as the browser frontend. The Android app is aimed at tablet- or phone-mounted tills where a dedicated app experience, background sync, and hardware peripheral integration are preferred over a browser tab.

## Architecture overview

The Android project uses a standard multi-module Gradle layout:

| Module | Purpose |
|---|---|
| `app` | Application shell, dependency injection (Hilt), navigation (Jetpack Compose Navigation) |
| `domain` | Pure Kotlin use-cases and domain models; no Android framework dependencies |
| `data` | Repository implementations, Retrofit-based remote data sources, Room local DB, offline sync workers (`androidx.work`) |
| `presentation` | Compose screens, ViewModels, UI state |
| `core` | Shared utilities, result types, coroutine helpers |
| `design-system` | Inter font, Material 3 tokens, shared Compose components |

The app targets **Android 7.0 (API 24)** and above; the build target is **API 37** (`compileSdk = 37`). Source: `android/app/build.gradle.kts`.

## Build requirements

| Tool | Required version |
|---|---|
| Android Studio | Hedgehog (2023.1.1) or newer |
| Gradle | 9.6.1 (shipped via Gradle wrapper `android/gradlew`) |
| JDK | 21 (Kotlin JVM toolchain configured to 21) |
| Kotlin | As declared in `android/gradle/libs.versions.toml` |
| minSdk | 24 (Android 7.0) |

Core Compose dependencies are managed through the BOM (`compose.bom`), Hilt for DI, and WorkManager for background sync. See `android/gradle/libs.versions.toml` for pinned versions.

## Building a debug APK

```bash
cd /path/to/bench/apps/coale_pos/android

# First build (downloads dependencies)
./gradlew assembleDebug

# APK output location
ls app/build/outputs/apk/debug/
```

The debug build uses the `.debug` application ID suffix (`com.coaletech.coalepos.debug`), so it installs alongside a release build on the same device.

## Building a release APK

Release builds require a keystore. Create `android/keystore.properties`:

```properties
storeFile=/path/to/your.keystore
storePassword=<storePassword>
keyAlias=<keyAlias>
keyPassword=<keyPassword>
```

Then build:

```bash
./gradlew assembleRelease
# Output: app/build/outputs/apk/release/app-release.apk
```

If `keystore.properties` is absent, the release build falls back to the debug keystore (useful for internal testing; **do not distribute a release APK signed with the debug key**).

## Pointing the app at a site

The Android app reads the Frappe site URL from its persistent settings (stored in the `data` layer's Room database and/or `DataStore`). On first launch the app shows a configuration screen where the cashier enters:

| Field | What to enter |
|---|---|
| Site URL | Full URL including scheme, e.g. `https://pos.yourcompany.com` |
| Username | Frappe user email, e.g. `cashier@yourcompany.com` |
| Password | Frappe password |

The app authenticates via Frappe's standard `POST /api/method/login` and stores the session cookie for subsequent requests. All API calls target the same `coale_pos.api.*` whitelist methods used by the web frontend.

For LAN-only deployments (no public DNS), use the local IP or mDNS name:

```
http://192.168.1.100:8069
```

> **Unverified:** The exact UI labels and configuration screen layout were not confirmed by running the Android app. The fields above are inferred from the `data/` module Retrofit setup and the `remote/` data source files under `android/data/src/main/kotlin/com/coaletech/coalepos/data/remote/`.

## Offline sync

The Android app uses `androidx.work.WorkManager` to schedule background sync jobs. These are separate from the Frappe scheduler; they run on the device and call the same `coale_pos.api.offline_sync.*` endpoints as the browser PWA. See [offline-architecture.md](../developer/offline-architecture.md) for the sync protocol.

## Version

Current version code: `3`, version name: `1.2.0`. Source: `android/app/build.gradle.kts` lines 19–20.

## App icon

The launcher icon is shipped in `android/app/src/main/res/mipmap-*/`. A helper script `android/tools/set_app_icon.sh` can replace the icon for white-label builds.

## CHANGELOG

The Android app maintains its own `android/CHANGELOG.md` with a version history. Consult that file for breaking changes between Android app versions and matching backend API version requirements.

## Known issues

> **Known issue:** The `android/local.properties` file stores the Android SDK path (`sdk.dir`). This file is not committed to the repository. Each developer must create it locally pointing to their Android SDK installation (Android Studio creates it automatically when you open the project).
