---
title: POS Store
order: 20
---

`POS Store` represents a physical retail location that groups one or more POS Profiles. It provides the profile selection screen with store-level filtering and supplies warehouse and territory defaults for stock alerts and territory-based pricing.

![POS Store list view](../images/pos-store-01-list.png)

![POS Store form](../images/pos-store-02-form.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Coale POS |
| Single | No |
| Naming rule | By fieldname: `store_name` |
| Submittable | No |
| Track Changes | Yes |
| Title field | `store_name` |
| Editable grid | Yes |

## Fields

### Basic section (top of form)

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| Store Name | `store_name` | Data | ✅ | — | Unique name; becomes the document name. Appears as the store label on the profile selection screen and in session reports. |
| Status | `status` | Select | ✅ | Active | `Active`, `Inactive`, `Temporarily Closed`. Inactive stores are excluded from the profile selection screen. |
| Company | `company` | Link → Company | ✅ | — | Company this store belongs to. |
| Territory | `territory` | Link → Territory | — | — | Territory/region. Used to resolve territory-based price lists when no customer territory is set. |
| Store Code | `store_code` | Data | — | — | Short code for reporting and labels (e.g. `HQ`, `BR1`). Displayed in session summary views. |

### POS Configuration section

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| Warehouse | `warehouse` | Link → Warehouse | ✅ | — | Primary warehouse for this store's inventory. Used as the default stock source for items and stock alerts. |
| POS Profile | `pos_profile` | Link → POS Profile | — | — | Default POS Profile for this store. The profile selection screen groups profiles under this store. |
| Selling Price List | `selling_price_list` | Link → Price List | — | — | Price list used at this store; overrides the POS Profile's price list if set. |
| Currency | `currency` | Link → Currency | — | — | Display currency. Falls back to the Company's default currency. |

### Contact & Location section

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| Address | `address` | Small Text | — | — | Street address (freeform). Informational; not used in transactions. |
| City | `city` | Data | — | — | City name. |
| Phone | `phone` | Data (Phone) | — | — | Store phone number. |
| Email | `email` | Data (Email) | — | — | Store email address. |

### Operations section

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| Store Manager | `store_manager` | Link → User | — | — | Frappe user who manages this store. |
| Store Manager Name | `store_manager_name` | Data | — | — | Fetched from `store_manager.full_name`; read-only. |
| Opening Time | `opening_time` | Time | — | — | Informational; not enforced by the POS. |
| Closing Time | `closing_time` | Time | — | — | Informational; not enforced by the POS. |

### Notes section

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| Notes | `notes` | Text | — | — | Free text notes about the store. |

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✅ | ✅ | ✅ | ✅ |
| POS Manager | ✅ | ✅ | ✅ | ✅ |
| POS Cashier | ✅ | — | — | — |
| POS Sales Person | ✅ | — | — | — |

## Controller behaviour

`pos_store.py` has minimal logic: the controller inherits from `frappe.model.document.Document` without overriding any events. Validation and naming are handled entirely by the DocType's `naming_rule: By fieldname` configuration.

## How it integrates with the profile selection screen

`SelectProfile.vue` calls `coale_pos.api.pos.get_pos_profiles_for_user` which returns profiles with their associated store name. The frontend groups profiles by store and renders store-filter pills at the top of the list. A store with `Status = Inactive` is filtered out from the grouping.

## Related pages

- [POS Profiles and Stores](../getting-started/pos-profiles-and-stores.md)
- [POS Section](./pos-section.md)
- [Territory Price Lists](./territory-price-lists.md)
