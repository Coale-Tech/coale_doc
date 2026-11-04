---
title: K9 Certification Status
order: 80
---

Intended to list every certification with its dates, days until expiry, status and certifier, filterable by K9, specialization, status and date range.

> **Defect on the sample site:** the report fails with `MySQLdb.OperationalError: (1054, "Unknown column 'cert.certified_by' in 'SELECT'")`. The query selects `cert.certified_by`, but the `K9 Certification` DocType has no such field; the certifier is stored in `certifying_body` (Data). No screenshot is provided because only the error dialog renders. Fixing the report means selecting `cert.certifying_body` and changing the column definition (`certified_by`, Link to User) accordingly.

## Who can run it

The Report has no Role rows (`Report.is_permitted()` returns True when none are set); access follows the `report` permission on K9 Certification.

## Filters (declared in the script, `get_filters`)

| Filter | Type | Options |
|---|---|---|
| K9 Profile | Link | K9 Profile |
| Specialization | Link | K9 Specialization |
| Status | Select | (blank), Valid, Expiring Soon, Expired |
| From Date | Date | applies to `certification_date >=` |
| To Date | Date | applies to `certification_date <=` |

> **Unverified:** the report JSON has an empty `filters` list and no JavaScript file, so the Desk filter bar shows none of these; `get_filters()` is not wired to the UI.

## Columns

K9 Profile (link), Call Name, Specialization (link), Certification Date, Expiry Date, Days Until Expiry (Int), Status, Certified By. Data come from an inner join of `K9 Certification` and `K9 Profile`, ordered by `expiry_date` ascending.

## Workaround

Use the [K9 Certification list view](../reference/k9-certification.md) with a Status filter, or [K9 Training Compliance Report](./k9-training-compliance-report.md), which exposes the same dates and statuses.

## Related pages

- [K9 Certification](../reference/k9-certification.md)
- [Troubleshooting](../administration/troubleshooting.md)
- [Reports index](./README.md)
