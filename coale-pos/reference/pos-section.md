---
title: POS Section
order: 30
---

`POS Section` names a logical area within a store (for example "Front Counter", "Restaurant", "Drive-Through", "Service Bay"). It is assigned to a POS Opening Entry at session start when the POS Profile has **Enable Section Support** turned on. Sessions tagged with a section can be filtered separately in session reconciliation and sales reports.

![POS Section list view](../images/pos-section-01-list.png)

## DocType properties

| Property | Value |
|---|---|
| Module | Coale POS |
| Single | No |
| Naming rule | By fieldname: `section_name` |
| Allow rename | Yes |
| Submittable | No |
| Track Changes | No |
| Editable grid | Yes |
| Title field | `section_name` |

## Fields

| Label | Fieldname | Type | Req | Default | Description |
|---|---|---|---|---|---|
| Section Name | `section_name` | Data | ✅ | — | Unique; becomes the document name. Shown in the session opening dialog when section support is enabled on the POS Profile. |
| Section Type | `section_type` | Select | ✅ | — | `Retail`, `Restaurant`, or `Service`. Used as a filter in reports. |
| POS Profile | `pos_profile` | Link → POS Profile | — | — | If set, this section is associated with one specific profile. Leave blank to allow the section to be selected on any profile. |

## Permissions

| Role | Read | Write | Create | Delete |
|---|---|---|---|---|
| System Manager | ✅ | ✅ | ✅ | ✅ |
| POS Manager | ✅ | ✅ | ✅ | ✅ |

## How to enable section support

1. Open the relevant **POS Profile** in Desk.
2. Scroll to the **Coale POS Settings** section.
3. Check **Enable Section Support**.
4. Optionally set a **Default Section** (pre-fills the field at session opening).
5. Save the profile.

When a cashier opens a session for this profile, the session opening dialog displays a **Section** selector. The chosen value is stored in `POS Opening Entry.custom_section`.

## Controller behaviour

`pos_section.py` contains no overrides; the controller is a plain `Document` subclass. The DocType enforces uniqueness on `section_name` via the `unique: 1` field property.

## Related pages

- [POS Store](./pos-store.md)
- [POS Profiles and Stores](../getting-started/pos-profiles-and-stores.md)
- [Opening a session](../workflows/opening-a-session.md)
