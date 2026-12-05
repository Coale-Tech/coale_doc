---
title: Dairy Permit
order: 160
---

A licence or permit (for example a KDB licence or public health permit) attached to a farm site or collection center, with its issue and expiry dates and an automatic status.

**Module:** Settlements and Compliance. **Kind:** standard.

![Dairy Permit list](../images/dairy-permit-01-list.png)

![Dairy Permit expiring within 30 days](../images/dairy-permit-02-form.png)

## Naming

Named by the value of the `permit_no` field. Title field: `permit_no`.

## Field reference

Layout fields (section, column, tab breaks) are omitted.

### General

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Permit Type** | `permit_type` | Select | v |  | KDB Permit, Public Health Permit, NEMA Permit, Transport Permit, Other | List view. |
| **Permit No** | `permit_no` | Data | v |  |  | List view. Unique. |
| **Company** | `company` | Link | v |  | -> Company | List view. |
| **Farm Site** | `farm_site` | Link |  |  | -> Farm Site |  |
| **Collection Center** | `collection_center` | Link |  |  | -> Collection Center |  |
| **Issue Date** | `issue_date` | Date |  |  |  |  |
| **Expiry Date** | `expiry_date` | Date |  |  |  |  |
| **Issuing Authority** | `issuing_authority` | Data |  |  |  |  |
| **Status** | `status` | Select |  | Draft | Draft, Active, Expiring Soon, Expired, Suspended, Renewed | Read-only. List view. |
| **Attachment** | `attachment` | Attach |  |  |  |  |
| **Remarks** | `remarks` | Small Text |  |  |  |  |

### Renewal

| Field label | Fieldname | Type | Req. | Default | Options | Notes |
|---|---|---|---|---|---|---|
| **Renewal Alert Days** | `renewal_alert_days` | Int |  | 90 |  | Stored value. The daily job uses fixed day marks; see Scheduled jobs. |
| **Renewal Cost** | `renewal_cost` | Currency |  |  |  |  |
| **Renewed Permit** | `renewed_permit` | Link |  |  | -> Dairy Permit | Link to the new permit issued on renewal |
| **Renewal Notes** | `renewal_notes` | Small Text |  |  |  |  |

## Permissions

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Print |
|---|---|---|---|---|---|---|---|---|---|---|
| System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy System Manager | v | v | v | v |  |  |  | v | v | v |
| Dairy Compliance Officer | v | v | v | v |  |  |  | v | v | v |
| Dairy Operations Manager | v |  |  |  |  |  |  |  |  |  |
| Farm Supervisor | v |  |  |  |  |  |  |  |  |  |
| Dairy Executive | v |  |  |  |  |  |  | v | v | v |

## Linked DocTypes

- `Company` (stock Frappe/ERPNext DocType): via `company`
- [Farm Site](farm-site.md): via `farm_site`
- [Collection Center](collection-center.md): via `collection_center`

## Behaviour

- `validate()` requires a Farm Site or Collection Center, checks the company links and the date order, then sets `Status`: Suspended is kept; no expiry gives Draft (no issue date) or Active; an expiry date in the past gives Expired; within 30 days gives Expiring Soon; otherwise Active.
- The form shows an "expiring within 30 days" banner for Expiring Soon permits.
- The daily job also updates statuses and creates ToDo reminders. See [Scheduled jobs](../administration/scheduled-jobs.md).

## Validation messages

| Message | When |
|---|---|
| A Dairy Permit must be linked to either a Farm Site or a Collection Center. | Neither link is set |
| Expiry Date cannot be earlier than Issue Date. | Dates reversed |
| Farm Site {0} belongs to company {1}, not {2}. | Farm site company differs |
| Collection Center {0} belongs to company {1}, not {2}. | Center company differs |

## Related pages

- [Permits and compliance](../workflows/permits-and-compliance.md)
