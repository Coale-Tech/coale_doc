---
title: POS Profiles and Stores
order: 70
---

A **POS Profile** is an ERPNext core document that defines one checkout lane. Coale POS adds a set of custom fields to it and introduces two companion DocTypes — **POS Store** and **POS Section** — for multi-location organisation. This page explains each layer and how they connect.

## POS Profile

Open a POS Profile at **Desk → POS Profile** or via the search bar. The standard ERPNext fields (Company, Warehouse, Price List, Mode of Payment, taxes, users) are documented in the ERPNext manual. This section covers only the fields that Coale POS adds.

![POS Profile with Coale POS Settings section](../images/pos-profiles-01-form.png)

### Custom fields added by Coale POS

These fields appear in the **Coale POS Settings** section on the POS Profile form (inserted after `applicable_for_users`). They are loaded as Custom Fields in `coale_pos/fixtures/custom_field.json`.

#### Offline and barcode

| Label | Fieldname | Type | Default | Effect |
|---|---|---|---|---|
| Enable Offline Mode | `custom_enable_offline_mode` | Check | 1 | Activates the IndexedDB sync queue for this profile's sessions. When off, the cashier UI operates online-only. |
| Max Offline Days | `custom_max_offline_days` | Int | 7 | Profile-level override; the global setting in Coale POS Settings also applies. |
| Enable Barcode Input Field | `custom_enable_barcode_field` | Check | 1 | Shows the barcode keyboard-wedge input in the POS item grid. |
| Enable Camera Scanner | `custom_enable_camera_scanner` | Check | 1 | Enables the camera barcode scanner button. |

#### Printing

| Label | Fieldname | Type | Default | Effect |
|---|---|---|---|---|
| Receipt Print Method | `custom_print_method` | Select (`Browser`, `Thermal`, `QZ Tray`) | Browser | Overrides the global default for this profile. `Browser` opens a print dialog. `Thermal` POSTs raw ESC/POS to the URL below. `QZ Tray` uses the QZ Tray desktop app. |
| Thermal Printer URL | `custom_thermal_printer_url` | Data | — | HTTP endpoint for the ESC/POS print server (e.g. `http://localhost:8080/print`). Required when method is `Thermal`. |
| QZ Printer Name | `custom_qz_printer_name` | Data | — | Exact printer name as reported by QZ Tray. |
| QZ Host | `custom_qz_host` | Data | localhost | QZ Tray WebSocket host. |
| QZ Certificate | `custom_qz_certificate` | Long Text | — | QZ signing certificate (PEM). Leave empty for unsigned/local mode. |
| QZ Private Key | `custom_qz_private_key` | Password | — | QZ signing private key (PEM). Leave empty for unsigned/local mode. |

#### Session and section

| Label | Fieldname | Type | Default | Effect |
|---|---|---|---|---|
| Enable Session Management | `custom_enable_session_management` | Check | 1 | Requires a POS Opening Entry before the cashier can ring sales. Disable only for self-checkout kiosks that skip formal sessions. |
| Session Supervisor Role | `custom_session_supervisor_role` | Link → Role | — | A user holding this role can approve session actions that require supervisor sign-off. |
| Enable Section Support | `custom_enable_section_support` | Check | 0 | Shows the Section selector at session opening. |
| Default Section | `custom_default_section` | Link → POS Section | — | Pre-fills the Section field at session opening. |

#### Variance tracking

| Label | Fieldname | Type | Default | Effect |
|---|---|---|---|---|
| Cash Variance Threshold (%) | `custom_cash_variance_threshold` | Percent | 5 | Shows a warning on session close if the cash difference exceeds this percentage. |
| Cash Variance Account | `custom_cash_variance_account` | Link → Account | — | GL account for posting cash over/short entries. Required if GL posting is on. |
| Enable Variance GL Posting | `custom_enable_variance_gl` | Check | 1 | Creates a Journal Entry for cash variances when the session is closed. |

#### eTIMS (Kenya)

| Label | Fieldname | Type | Default | Effect |
|---|---|---|---|---|
| Enable eTIMS Signing | `custom_enable_etims_signing` | Check | 0 | Added by `kenya_etims_compliance`; only visible when that app is installed. When on, submitted invoices from this profile are signed with KRA. See [Enabling eTIMS](../workflows/enabling-etims.md). |

### Profile selection screen

When a cashier navigates to `/coale-pos/pos` (or `/coale-pos/pos/select-profile`), the `SelectProfile.vue` component fetches the profiles assigned to that user.

![Profile selection screen showing POS Profiles grouped by store](../images/getting-started-01-select-profile.png)

- Profiles are grouped by **POS Store** if stores exist and the user has more than one store available. Store pills appear at the top for filtering.
- The right panel shows the currently selected profile details (store, warehouse, opening balance) and the **Open Session** / **Continue Session** button.
- If the network is down, the "Offline" badge appears in the top-right corner. Previously cached profile data is used.

## POS Store

**POS Store** (`pos_store`) is a Coale POS DocType that represents a physical retail location. It groups one or more POS Profiles and records warehouse, territory, contact details and operating hours.

See [POS Store reference](../reference/pos-store.md) for all fields.

**Why use POS Store?** On the profile selection screen, profiles associated with the same store are grouped visually under the store name, making it easier to choose the right till in a multi-counter environment. The store's warehouse and territory also provide defaults for stock alerts and territory-based pricing.

### Creating a POS Store

1. Go to **Desk → POS Store → New**.
2. Fill in **Store Name** (unique; becomes the document name), **Company**, and **Warehouse**.
3. Link a **POS Profile** if this store has a single profile. For multi-profile stores, set the store on each profile's record instead.
4. Set **Status** to `Active`.
5. Save.

## POS Section

**POS Section** (`pos_section`) is a light DocType that names an area within a store (e.g. "Front Counter", "Restaurant", "Drive-Through"). It is used to split sessions by area for reporting.

See [POS Section reference](../reference/pos-section.md) for all fields.

Enable section support on the POS Profile (`custom_enable_section_support = 1`) to show the section selector at session opening. The chosen section is stored in `POS Opening Entry.custom_section`.

## Territory Price Lists

Coale POS can apply different price lists to customers based on their territory. A child table field `custom_price_list` (type `Territory Price Lists`) is added to the **Territory** DocType. List one or more price lists that apply to that territory.

When the cashier selects a customer, the customer's territory hierarchy is walked and the matching price list is applied to the invoice. See [Territory Price Lists reference](../reference/territory-price-lists.md) for details.
