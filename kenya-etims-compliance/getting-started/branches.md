---
title: Branches
order: 60
---

# Branches

KRA registers every place of business of a taxpayer as a **branch** (KRA abbreviation `bhf`). Each branch has a two-character ID, `bhfId`. The head office is `00`. Every eTIMS call carries the `bhfId` of the branch it is made for, in the request headers. Device credentials, invoice numbering, stock release numbers and stores warehouses are all kept per branch.

The app models a branch with these DocTypes:

| DocType | Role in branch setup |
|---|---|
| [Tax Branch Office](../reference/tax-branch-office.md) | The branch ID as a record (`name = branch_id`). Target of the `User Permission` that assigns a user to a branch. Linked from `custom_tax_branch_office` on Sales Invoice, Purchase Invoice and Warehouse |
| [TIS Device Initialization](../reference/tis-device-initialization.md) | One OSCU/VSCU device per branch: PIN, `branch_id`, serial number, API mode, communication key, invoice counters, default warehouses |
| [TIS Communication Key](../reference/tis-communication-key.md) | A copy of each branch's communication key. Written on device initialisation, never read |
| [eTIMS Branch User](../reference/etims-branch-user.md) | A KRA branch user (`saveBhfUser`) linked to a Frappe login |
| [eTIMS Branch Information](../reference/etims-branch-information.md) | A search sheet that lists the branches KRA holds for a PIN (`selectBhfList`) |

## How the app decides a user's branch

The same rule is coded in three places: `KRAClient._get_user_branch_id()` (`utils/kra_client.py`), `eTIMS.get_user_branch_id()` (`utils/etims_utils.py`) and `validate_branch_access()` (`utils/permissions.py`):

1. The `for_value` of the user's **User Permission** with **Allow** = `Tax Branch Office` and **Is Default** ticked.
2. If there is none: the `branch_id` of the only `TIS Device Initialization` with **Active** ticked, when there is exactly one.
3. Otherwise there is no branch (`None`).

The branch then selects the device: `KRAClient` loads `tin`, `bhfId` and `cmcKey` from the **active** `TIS Device Initialization` with that `branch_id`, and the URL from that device's `api_mode` (see [Sandbox and Production](sandbox-and-production.md)).

Consequences:

- A single-branch site works without any User Permission, as long as exactly one device is active.
- A site with two or more active devices needs a default `Tax Branch Office` User Permission for **every** user who submits eTIMS documents. Without it, `KRAClient` returns the "No active TIS Device Initialization" error, and Bin updates on submit are skipped (`custom_methods/bin.py` returns early when there is no branch).
- The branch is taken from the **user who submits**, not from the document. On submit, Sales Invoice and Purchase Invoice write the resolved branch into `custom_tax_branch_office`. Reports and reconciliation filter on that field.
- Stock Entry is the exception. For a **Material Receipt** the branch is the Stock Entry's `custom_target_tax_branch_office`, and without it nothing is sent. Transfers compare the `custom_tax_branch_office` of the source and target warehouses to detect an inter-branch transfer (`check_if_interbranch` in `custom_methods/stock.py`). See [Stock movements](../workflows/stock-movements.md).

### Assigning a user to a branch

The [Setup Wizard](setup-wizard.md) step 4 does this for the user running the wizard: it creates a User Permission with `allow = Tax Branch Office`, `for_value = <branch>` and `is_default = 1`, if one with the same user and value does not exist yet. For other users, create the User Permission yourself in **User Permission** (`/app/user-permission/new`):

| Field | Value |
|---|---|
| User | the Frappe login |
| Allow | `Tax Branch Office` |
| For Value | the branch ID, for example `00` |
| Is Default | ticked |

Because this is a standard Frappe User Permission, it also restricts what the user can see in every DocType that links to `Tax Branch Office` (Frappe's own user-permission rules, not app code).

## Branch isolation

`validate_branch_access(doc)` in `utils/permissions.py` is the only branch-isolation check. It is called from one place: `eTIMS Stock Release Number.validate`, and only when **Enable RBAC** is on in [eTIMS Settings](etims-settings.md).

- `Administrator`, **System Manager**, **eTIMS Administrator** and **eTIMS Manager** always pass.
- Any other user without a branch (rule above) gets `Permission Denied: You must be assigned to a Tax Branch Office. Please contact your administrator.`
- If the document's `tax_branch_office` differs from the user's branch: `Permission Denied: You do not have access to branch <doc branch>. Your assigned branch is <user branch>.`

The **Enforce Branch Isolation** and **Allow Cross-Branch Operations** settings are read by `is_branch_isolation_enforced()` and `is_cross_branch_allowed()`, but nothing calls those functions. Changing them has no effect. Sales and Purchase Invoices are not branch-checked at all. See [Roles and Permissions](roles-and-permissions.md).

## Branch users (eTIMS Branch User)

KRA keeps its own list of users per branch. The app registers them with `saveBhfUser`. Item registration also uses these records: `_get_branch_user()` in `custom_methods/item.py` looks for a **saved** (`saved = 1`) Branch User whose `system_user` or `user_id` is the item's owner or last modifier, and sends its `user_name` and `kra_user_id`.

![New eTIMS Branch User form on the documentation site (older schema: Registration ID and Modifier ID, no KRA User ID or System User)](../images/etims-branch-user-02-form.png)

The form on your site may differ from the steps below. The app ships two conflicting definitions of this DocType; see the schema note on [eTIMS Branch User](../reference/etims-branch-user.md).

To register one:

1. Open **eTIMS Branch User** (`/app/etims-branch-user/new`).
2. Fill **User ID** (becomes the record name), **KRA User ID** (at most 20 characters), **Password**, **In Use (Y/N)** (`Y` or `N`) and **System User** (the Frappe login). **User Name** is fetched from the user's full name. **Registration Name** and **Modifier Name** default to `admin`.
3. Optionally fill **Address**, **Contact**, **Authority Code** and **Remark**. These are hidden once **Saved** is ticked.
4. Save, then click **Register User**. KRA's reply is shown in a dialog. On success **Saved** is ticked and the button does nothing more.

`password`, `contact`, `authority_code` and `used_unused` must each be at most 20 characters, or the button stops with **Field too long for KRA** before calling KRA. The field list, validation messages and the request details are on [eTIMS Branch User](../reference/etims-branch-user.md).

> **Unverified:** not exercised (production device). Registration behaviour is described from the code only.

## Looking up branches at KRA

Open **eTIMS Branch Information**, enter the **Pin** and a **Data From Datetime**, and click **Search**. The branches KRA returns are listed in **Branch Details** with their `bhfId`, name, status, county and manager. Details and known issues: [eTIMS Branch Information](../reference/etims-branch-information.md).

## Adding a branch

1. Get the branch ID (`bhfId`) and the device serial number for the branch from KRA. **eTIMS Branch Information** shows the branch IDs KRA knows for your PIN.
2. Create a **Tax Branch Office** with **Branch ID** = the `bhfId`. The wizard's step 3 creates it automatically; the TIS Device Initialization form does not.
3. Create a **TIS Device Initialization**: Company, Branch ID, Device Serial Number, API Mode. Save, then click **Initialize Device**. Tick **Active**. KRA returns the communication key and device IDs ([TIS Device Initialization](../reference/tis-device-initialization.md)).
4. Set **Default Sales Warehouse** and **Default Stores Warehouse** on the device, and set **Tax Branch Office** on the branch's warehouses. Stock lookups use the `custom_tax_branch_office` of Stores warehouses first (`resolve_stores_warehouse` in `custom_methods/bin.py`).
5. Give every user of that branch a default `Tax Branch Office` User Permission. Once two devices are active, the single-device fallback no longer applies.
6. Register the branch's users in **eTIMS Branch User** if your KRA setup requires it.

## Related pages

- [Setup Wizard](setup-wizard.md)
- [Sandbox and Production](sandbox-and-production.md)
- [Roles and Permissions](roles-and-permissions.md)
- [TIS Device Initialization](../reference/tis-device-initialization.md), [Tax Branch Office](../reference/tax-branch-office.md)
