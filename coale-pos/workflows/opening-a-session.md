---
title: Opening a Session
order: 220
---

Every shift at the till starts with a POS Opening Entry. Coale POS enforces one active session per cashier per POS Profile. This page explains what happens when you open a session from both the cashier UI and the ERPNext Desk, and what the back-end creates behind the scenes.

## Prerequisites

- A [POS Profile](../reference/pos-store.md) has been configured with at least one payment method.
- The cashier's ERPNext user account holds the **POS Cashier** role and is listed in the POS Profile's **Applicable User** table.
- No other submitted POS Opening Entry for the same profile is already in status **Open** (the system will reuse it rather than create a duplicate).

## Opening from the cashier UI

### 1. Navigate to the profile selection screen

Go to `/coale-pos/pos/select-profile`. The app loads a list of POS Profiles the logged-in user may access.

![Select POS Profile screen](../images/getting-started-01-select-profile.png)

The page calls `coale_pos.api.pos.get_pos_profiles` and `coale_pos.api.store_management.get_stores` in parallel. If any profile already has a session in status **Open** for this user the app goes directly to `/coale-pos/pos` and skips the dialog.

### 2. Click a profile card

The system calls `coale_pos.api.session_management.get_current_session`. If an open session is found the app reconnects to it silently. If no session exists the **Open Session** panel (or modal on narrow viewports) appears.

### 3. Enter opening balances

`SessionOpeningForm` (`frontend/src/components/SessionOpeningForm.vue`) displays:

| Field | Purpose |
|---|---|
| **Company** | Read-only once the profile is selected; inherited from the POS Profile. |
| **POS Profile** | Read-only; the card you clicked. |
| **Warehouse** | Inherited from POS Profile; displayed for reference. |
| **Opening date** | Today's date, display only. |
| **Opening balance** table | One row per payment method configured on the profile. Enter the physical cash (or other tender) already in the drawer before the shift begins. |

Leave amounts at zero if you do not count the float before opening.

### 4. Click **Open Session**

The form calls `coale_pos.api.session_management.initialize_pos_session` with:

- `pos_profile` — profile name
- `company` — company from the profile
- `payment_balances` — JSON dict of `{mode_of_payment: opening_amount}` for every method

**Back-end flow** (`session_management.py`, `initialize_pos_session`):

1. Calls `require_pos_access(pos_profile, capability="can_open_session")` — aborts if the user lacks the capability.
2. Checks for an existing `POS Opening Entry` in status **Open** for this profile; if found and its `docstatus = 1`, returns it immediately (no duplicate).
3. If a stuck draft with `docstatus = 0` and no linked invoices is found, deletes it and proceeds.
4. Builds a `POS Opening Entry` document with `balance_details` rows populated from the POS Profile's payment methods and the amounts you entered.
5. Calls `doc.insert()` then `doc.submit()`.
6. Publishes a `pos_session_opened` realtime event to the cashier's user.
7. Caches the session in Redis under the key `pos_session_{user}_{pos_profile}` (24-hour TTL).
8. Returns `{"success": true, "opening_entry": "<name>"}`.

### 5. The POS opens

After a successful response the app calls `posStore.initializeSession(profileName)` which fetches items, pricing rules, customers, tax templates, and bundles for offline caching.

![Main POS screen after opening](../images/opening-a-session-02-pos-main.png)

The top bar shows **Session Active** and the profile name.

## Opening from the ERPNext Desk

A supervisor can open a session without using the cashier UI:

1. Go to **Desk → POS Opening Entry → New**.
2. Set **POS Profile**, **Company**, **User** and the `balance_details` table.
3. Save and **Submit**.

![POS Opening Entry list](../images/opening-a-session-03-pos-opening-entry-list.png)

![POS Opening Entry form](../images/opening-a-session-04-pos-opening-entry-form.png)

The `on_pos_opening_submit` doc event (`session_management.py`) publishes `pos_session_opened` and caches the session when the entry is submitted from the Desk.

## Custom fields added by Coale POS

Coale POS adds the following fields to the stock `POS Opening Entry` doctype (see [Custom Fields on Stock DocTypes](../reference/custom-fields-on-stock-doctypes.md)):

| Field | Fieldname | Purpose |
|---|---|---|
| Supervisor User | `custom_supervisor_user` | Manager who authorised this opening; defaults to the cashier. |
| Section | `custom_section` | POS Section the till belongs to. |
| Offline ID | `custom_offline_id` | UUID assigned by the browser when the opening was created offline. |
| Offline Created At | `custom_offline_created_at` | Timestamp from the device when created offline. |
| Has Variance | `custom_has_variance` | Set to 1 when the closing journal entry records a cash variance. |

## Session reuse and concurrency

- One submitted Opening Entry per `(user, pos_profile)` combination may be **Open** at a time.
- If two cashiers use the same POS Profile, `_can_join_session` checks whether the second user is listed in the profile's **Applicable User** table; if so, they share the same session.
- If another session for the same profile but a different user is already open the second cashier may join or the system returns an error depending on the profile's settings.

## Verification

After opening, confirm:

- `/coale-pos/pos` loads with **Session Active** in the header.
- **Desk → POS Opening Entry** shows a submitted entry with status **Open**.
- Redis cache key `pos_session_<user>_<profile>` exists (visible in the bench console with `frappe.cache().get_value(...)`).

## Common errors

| Error | Cause | Fix |
|---|---|---|
| `You do not have permission to open POS sessions` | The user lacks the `can_open_session` capability on their [POS Role Permission](../reference/pos-role-permission.md). | Add the user to the POS Profile or grant the capability. |
| `A session is already open for this POS Profile` | A submitted Opening Entry with status **Open** already exists. | Reuse the existing session or close it first from the Desk. |
| `Draft session has linked sales and cannot be auto-recovered` | A draft `POS Opening Entry` exists with `docstatus = 0` and linked invoices. | Submit or cancel it manually from the Desk before opening a new session. |
| `Failed to connect to server` (cashier UI) | The `get_pos_profiles` API call failed, often due to session expiry. | Reload the page; the user may need to log back in. |
