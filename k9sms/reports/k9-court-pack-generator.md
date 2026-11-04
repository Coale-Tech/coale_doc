---
title: K9 Court Pack Generator
order: 40
---

Assembles a one-K9 evidence summary for legal proceedings: identity, handler, specializations, valid certifications, health dates, the five most recent incident reports and the three most recent deployments. The report is the data source of the court pack described in the incident workflow.

![K9 Court Pack Generator report for a sample K9](../images/k9-court-pack-generator-01-report.png)

## Who can run it

The Report has no Role rows, and `Report.is_permitted()` returns True when no role is set (`frappe/core/doctype/report/report.py`). Access is therefore decided by the `report` permission on K9 Profile only.

## Filters

| Filter | Type | Required | Description |
|---|---|---|---|
| **K9 Profile** | Link -> K9 Profile | Yes | The K9 to summarise. Without it the server throws `Please select a K9 Profile to generate court pack` (the filter is also `reqd` in `k9_court_pack_generator.js`). |

## Columns and rows

Two columns: **Section** (200 px) and **Detail** (400 px). Rows are produced in this order:

| Block | Rows | Source |
|---|---|---|
| K9 Basic Information | Call Name, Official Name, Breed, Date of Birth, Current Age, Sex, Color/Markings, Microchip ID, Current Status | K9 Profile |
| Handler Information | Current Handler, Backup Handler | K9 Profile (`current_handler`, `backup_handler`, shown as Employee ids) |
| Training & Certification | `Specializations` (comma-separated, `None` when empty); one `Certification - <specialization>` row per certification with status `Valid` ("Certified: <date>, Expires: <date>"); `Active Certifications: None` when there are none | K9 Profile Specialization, K9 Certification |
| Health Information | Last Vet Visit, Next Vaccination Due, Dietary Restrictions | K9 Profile (`last_vet_visit`, `next_vaccination_due`, `dietary_restrictions`) |
| Recent Incident History | Up to 5 rows `Incident - <date>`, newest first; `Recent Incidents: None` when empty | K9 Incident Report |
| Deployment Statistics | `Total Deployments` (submitted count), then up to 3 `Recent Deployment - <start>` rows, newest first | K9 Deployment (`docstatus = 1`) |

Blank-`section` rows are spacers between blocks.

## Export

Use **Menu -> Export** or **Print**. There is also a print format `K9 Court Pack` on K9 Profile (Jinja); see [Incident reports and court pack](../workflows/incident-reports-and-court-pack.md).

## Related pages

- [Incident reports and court pack workflow](../workflows/incident-reports-and-court-pack.md)
- [K9 Incident Report](../reference/k9-incident-report.md)
- [Reports index](./README.md)
