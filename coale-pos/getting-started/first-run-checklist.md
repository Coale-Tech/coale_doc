---
title: First-run checklist
order: 50
---

Use this checklist after installing Coale POS and before placing the first real sale. Work through it top to bottom; later steps depend on earlier ones.

## 1. App installed and migrated

- [ ] `bench --site <site> install-app coale_pos` completed without errors.
- [ ] `bench --site <site> migrate` ran and loaded fixtures (custom fields, roles, workflows, print formats).
- [ ] Cashier UI loads at `/coale-pos/pos` without a 404 or blank page.
- [ ] **Coale POS Settings** single record exists in Desk.

## 2. Roles assigned to users

Every cashier, sales person and store manager needs at least one of the three POS roles. See [Roles and permissions](./roles-and-permissions.md) for the full permission model.

- [ ] Cashiers have **POS Cashier** role.
- [ ] Sales persons have **POS Sales Person** role (if using Order Mode).
- [ ] Store managers have **POS Manager** role.
- [ ] All POS users are listed under **Applicable For Users** on the POS Profile(s) they will use.

## 3. POS Profile configured

At least one POS Profile must exist and be fully configured. Check each of the following:

- [ ] **Company**, **Warehouse**, **Price List** are set.
- [ ] **Mode of Payment** table has at least Cash.
- [ ] **Write Off Account** and **Write Off Cost Center** are set (required for POS closing entry).
- [ ] Tax template is attached (or items have taxes defined).
- [ ] The **Coale POS Settings** section on the profile is filled: print method, offline mode settings.
- [ ] The profile is **not** disabled.

## 4. Items are available

- [ ] Items in ERPNext have **Is Sales Item** checked.
- [ ] Items have prices in the price list set on the POS Profile.
- [ ] Items have stock in the warehouse set on the POS Profile (or **Allow Negative Stock** is on).
- [ ] Optional: items have `custom_barcode` filled for barcode scanning, and `custom_pos_item_image` for the product grid.

## 5. Coale POS Settings reviewed

Open **Coale POS Settings** in Desk and confirm:

- [ ] **Default Print Method** matches your printer setup.
- [ ] **Enable Offline Mode** is on if you need offline resilience.
- [ ] **Auto-Sync Interval** is set to a sensible value (default 15 minutes).
- [ ] **Enable Secret Key Authentication** is on only if you want PIN prompts on sensitive operations.
- [ ] eTIMS integration is **off** unless `kenya_etims_compliance` is installed and configured. See [Enabling eTIMS](../workflows/enabling-etims.md).

## 6. POS Role Permission records exist

`POS Role Permission` records define what each role can do in the cashier UI. If the records do not exist, all users fall back to the minimal default permissions (can process payment and create orders; nothing else).

- [ ] A `POS Role Permission` record exists for **POS Cashier** (or whatever roles your cashiers hold).
- [ ] Verify `can_apply_discount`, `can_process_return`, `can_close_session`, etc. are set as intended.

## 7. POS Store (optional but recommended)

If your operation has a single physical location you can skip this. For multi-store or multi-section use:

- [ ] Create at least one [POS Store](../reference/pos-store.md) linked to the correct warehouse and POS Profile.
- [ ] Create [POS Section](../reference/pos-section.md) records if you need section-level session reporting (e.g. "Restaurant" vs. "Bar").

## 8. POS Secret Key records (if PIN auth is enabled)

If **Enable Secret Key Authentication** is on in Coale POS Settings:

- [ ] A [POS Secret Key](../reference/pos-secret-key.md) record exists for every staff member who will be prompted for a PIN.
- [ ] Each record has a unique POS User Name and a strong PIN in the **Secret Key** field.
- [ ] **Enabled** is checked.

## 9. Open a test session

1. Log in as a cashier user.
2. Go to `/coale-pos/pos`.
3. Select the POS Profile on the profile selection screen.
4. Enter opening cash and click **Open Session**.
5. Ring a test item, complete a cash payment, and verify:
   - [ ] A Sales Invoice is created in Desk (submit status, linked to the POS Opening Entry).
   - [ ] The receipt preview appears (or prints, if thermal/QZ Tray is configured).
6. Close the session and verify a POS Closing Entry is created.

## 10. Verify sync (if offline mode is on)

1. In the cashier UI, click the **Sync** icon in the sidebar.
2. Confirm the sync status shows 0 pending items.
3. Optionally disconnect from the network, ring a sale, reconnect, and confirm the invoice appears in Desk after the next sync.

## 11. eTIMS (Kenya only)

If you are operating in Kenya and have `kenya_etims_compliance` installed:

- [ ] Follow [Enabling eTIMS](../workflows/enabling-etims.md) before enabling the toggle in Coale POS Settings.
- [ ] Test one sandbox sale end-to-end with a Sandbox TIS device before switching to Production.

---

Once all boxes are checked the system is ready for live cashiers. Keep this page handy when onboarding additional stores or profiles.
