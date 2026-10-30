---
title: Installation
order: 40
---

This page covers installing Coale POS on a Frappe bench, building the frontend, verifying the install, setting up the app as a PWA on desktops and mobile devices, and pointing administrators to the Android client.

## Prerequisites

| Requirement | Version |
|---|---|
| Frappe | v16 (v15 untested) |
| ERPNext | required (declared in `hooks.py`: `required_apps = ["erpnext"]`) |
| Node.js | 18 or later (for the frontend build) |
| Yarn | 1.x classic |
| Python | 3.11+ |

The optional [Kenya eTIMS Compliance](../../kenya-etims-compliance/README.md) app (`kenya_etims_compliance`) must be installed **before** enabling **Enable Kenya eTIMS Integration** in Coale POS Settings. The app installs and runs without it.

## 1. Install the app

```bash
cd /path/to/your/bench
bench get-app https://github.com/CoaleTech/coale_pos.git --branch develop
bench --site <your-site> install-app coale_pos
```

`after_install` in `coale_pos.setup.install` runs automatically and:

1. Sets the default order print format.
2. Ensures `POS Settings.invoice_type = "Sales Invoice"` so ERPNext accepts the invoices the app creates.
3. Syncs the **POS Dashboard** workspace and sidebar from the app's fixture files.
4. Creates the `Coale POS Settings` single record (if not already present, via fixtures).

> **Note:** `after_install` also calls `ensure_pos_core_permissions()` on `after_migrate`, which idempotently grants the three POS roles (`POS Cashier`, `POS Sales Person`, `POS Manager`) the DocType-level read/write/submit permissions they need to access ERPNext documents on behalf of cashiers (Items, Sales Invoices, POS Opening/Closing Entries, Customers, etc.). You do not need to configure role profiles manually.

## 2. Build the frontend

The cashier UI is a Vite/Vue build that must be compiled after the app is installed or updated:

```bash
cd apps/coale_pos/frontend
yarn install
yarn build
```

The output lands in `apps/coale_pos/coale_pos/public/coale-pos/` and is served by Frappe's static file handler at `/assets/coale_pos/coale-pos/`.

> **Development mode:** `yarn dev` starts the Vite dev server on port 5173. Set `VITE_FRAPPE_URL=http://127.0.0.1:8069` to proxy API calls to your bench.

## 3. Run bench migrate

```bash
bench --site <your-site> migrate
```

This loads the custom fields, roles, workflows, print formats, and other fixtures declared in `hooks.py`. Always run migrate after installing or upgrading the app.

## 4. Verify the install

### Check the app appears in the Desk app list

1. Log in to the Desk.
2. Open **Apps** (click the grid icon in the top bar).
3. You should see **Coale POS** with a shopping-bag icon. Click it to open `/coale-pos/pos`.

### Check the cashier UI loads

Navigate to `http://<your-site>/coale-pos/pos`. You should see the profile selection screen. If you see a 404 or an empty page:

- Confirm the frontend build ran successfully (`ls apps/coale_pos/coale_pos/public/coale-pos/`).
- Confirm the website route rules in `hooks.py` are active: `bench --site <site> clear-cache && bench restart`.

### Check Coale POS Settings exists

In Desk, search for **Coale POS Settings**. The single record should open. If it does not exist, run `bench --site <site> migrate` again.

## 5. Install as a PWA (desktop / tablet / phone)

The cashier UI is a Progressive Web App. Once the site is served over HTTPS (required by browsers for PWA install), a browser install prompt appears or you can install manually.

### Chrome / Edge on desktop

1. Navigate to `https://<your-site>/coale-pos/pos`.
2. Click the install icon in the address bar (↓ icon) and choose **Install**.
3. The app opens in a standalone window without browser chrome.

### Safari on iPad / iPhone

1. Navigate to `https://<your-site>/coale-pos/pos` in Safari.
2. Tap the **Share** button → **Add to Home Screen**.
3. The app icon appears on the home screen and opens full-screen.

### Chrome on Android

1. Navigate to the site in Chrome.
2. Tap the three-dot menu → **Add to Home Screen**.
3. Alternatively, wait for the browser's automatic "Add to Home Screen" banner.

> **HTTP vs HTTPS:** Service workers (required for offline mode) do not register on plain `http://` origins except `localhost`. Production deployments must use HTTPS. The PWA manifest is served at `/coale-pos/manifest.json`.

## 6. Android client

A native Android client is available for tablets and phones that need a more integrated experience (barcode scanner hardware, receipt printer Bluetooth, etc.).

Download the latest APK from the GitHub releases page:

```
https://github.com/CoaleTech/Coale_POS/releases
```

Minimum Android version: 7.0 (API 24). The client connects to the same site URL as the browser; point it to `https://<your-site>` during setup.

See [Android client](../administration/android-client.md) for configuration details.

## Post-install checklist

After installation, see the [First-run checklist](./first-run-checklist.md) for the steps to configure before cashiers start selling.
