---
title: K9 Health Summary
order: 90
---

Intended to give one row per K9 with health status, weight and weight status, medical visit count, medical leave days, last vet visit and next vaccination date.

> **Defect on the sample site:** the report fails with `MySQLdb.OperationalError: (1054, "Unknown column 'return_date' in 'SELECT'")`. The medical-leave subquery uses `return_date` and `start_date`; `K9 Medical Leave` has `from_date` and `to_date`. A second mismatch follows: the query selects `k9.last_veterinary_visit` while the K9 Profile field is `last_vet_visit`. No screenshot is provided because only the error dialog renders.

## Who can run it

Roles on the Report: K9 System Manager, K9 Unit Commander, K9 Veterinarian, K9 Auditor. Like every Frappe report it also requires the `report` permission on the reference DocType (`frappe.has_permission(ref_doctype, "report")`, `frappe/desk/query_report.py`).

## Filters

None.

## Intended columns

| Column | Intended source |
|---|---|
| K9 | `K9 Profile.k9_name` (link). |
| Status, Health Status | `K9 Profile.status`, `health_status`. |
| Weight (kg), Weight Status | `current_weight_kg`, `weight_status`. |
| Med Visits | Count of submitted K9 Medical Records of the K9. |
| Med Leave Days | Sum of days between the leave start and its end (today when open). |
| Last Vet Visit | `K9 Profile.last_veterinary_visit` (does not exist). |
| Next Vax | Maximum `next_vaccination_date` from K9 Weight Log (also not a field of that DocType; the profile field is `next_vaccination_due`). |

## Workaround

Use the K9 Profile **Health** tab, the K9 Medical Record and K9 Medical Leave list views, and the [K9 Court Pack Generator](./k9-court-pack-generator.md) health block.

## Related pages

- [K9 Medical Record](../reference/k9-medical-record.md), [K9 Medical Leave](../reference/k9-medical-leave.md)
- [Troubleshooting](../administration/troubleshooting.md)
- [Reports index](./README.md)
