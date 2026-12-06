---
title: Fleet Document Type
order: 295
---

A Fleet Document Type is a category of compliance document, such as a road licence, insurance certificate or medical certificate, with its default validity and reminder period. The Documents tables on [Driver](driver.md) and on the vehicle use these types.

![Fleet Document Type for a road licence](../images/fleet-document-type-01-form.png)

- DocType: `Fleet Document Type` (module Fleet Management), standard.
- Naming: `field:document_name`.
- Title field: `document_name`.
- Track changes: yes.

## Fields that matter

- **Applies To**: Vehicle, Driver, Trailer or All. It tells users which documents to track for which asset.
- **Mandatory** marks documents every asset must hold.
- **Renewal Reminder Days** (30) is the reminder period for documents of this type. The daily check uses the value on the document row and falls back to 30 days when the row is empty.
- **Default Validity (Days)** (365) is guidance for the people entering documents; the app does not calculate expiry dates from it.
- **Regulatory Body**: NTSA, KRA, IRA, KEBS or Other.

Eight types are installed: First Aid Certificate, Defensive Driving Certificate, Vehicle Inspection, Road License, Vehicle Insurance, Medical Certificate, PSV License and Driver's License. Add your own for any other document you must keep current.

The document has no controller logic: types are plain reference data, and the status of each document (Valid, Expiring Soon, Expired) is set by the daily document check described in [Fleet Alert](fleet-alert.md).

![Fleet Document Type list](../images/fleet-document-type-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Document Name | `document_name` | Data | Yes | Name of the document type. It is the record name. Unique. Shown in list view. |
| Document Category | `document_category` | Select | Yes | Group of the document type. Options: `Vehicle Compliance`, `Driver Compliance`, `Insurance`, `Permit`, `Certification`, `Other`. Shown in list view. |
| Applies To | `applies_to` | Select | Yes | Vehicle, Driver, Trailer or All. Options: `Vehicle`, `Driver`, `Trailer`, `All`. |
| Is Mandatory | `is_mandatory` | Check |  | Tick when every vehicle or driver of that kind must hold the document. |
| Default Validity Days | `default_validity_days` | Int |  | Typical validity in days. Default 365. Default `365`. |
| Renewal Reminder Days | `renewal_reminder_days` | Int |  | Days before expiry to remind. Default 30. Default `30`. |
| Issuing Authority | `issuing_authority` | Data |  | Usual issuer. |
| Regulatory Body | `regulatory_body` | Select |  | Regulator. Options: `NTSA`, `KRA`, `IRA`, `KEBS`, `Other`. |
| Description | `description` | Small Text |  | Notes. |
| Is Active | `is_active` | Check |  | Untick to retire the type. Default `1`. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| Fleet Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |

## See also

- [Driver](driver.md) and [Fleet Alert](fleet-alert.md)
- [Truck Driver](truck-driver.md)
- [Drivers and documents workflow](../workflows/drivers-and-documents.md)
