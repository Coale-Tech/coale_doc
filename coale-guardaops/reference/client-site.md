---
title: Client Site
order: 10
---

The **Client Site** DocType is the master record for a location where the firm provides guarding: the customer it is billed to, the contract window, the GPS point and geofence radius used to validate check-ins, the guard posts that must be filled, the client contacts who receive incident e-mails, and the PIN a supervisor can use to override a failed face check. Almost every operational record (roster, deployment, standby pool, team, occurrence, mobile device) points back to a Client Site.

![Client Site form, top half: company, customer, GPS and contract sections, posts grid](../images/client-site-01-form-part1.png)

![Client Site form, bottom half: site contacts grid](../images/client-site-01-form-part2.png)

![Client Site list view](../images/client-site-03-list.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Site Name** | `site_name` | Data | Yes | Name of the site. Because the DocType is named from this field, it is also the record ID that other DocTypes link to. Unique. |
| **Company** | `company` | Link | Yes | Company that runs the contract. The mobile SOS fallback picks the first Active site of the employee's company when the guard has no deployment today. |
| **Customer** | `customer` | Link | Yes | Customer invoiced for the site. `coale_guardaops.api.billing.generate_invoices` takes the customer of each invoice from here (see [Known issues](../administration/troubleshooting.md)). |
| **Address** | `address` | Link |  | Optional link to an Address record. No code in the app reads it. |
| **Status** | `status` | Select | Yes | Sets the list and form indicator colour (green, orange, dark grey). The daily coverage task, the mobile client-site dropdown (`get_client_sites`) and the Contract Expiry report only include `Active` sites. Options: `Active`, `Suspended`, `Closed`. Default `Active`. |
| **Latitude** | `latitude` | Float |  | Latitude of the site centre; with longitude it is the reference point of the geofence check at check-in and of the **View Site on Map** button. Precision 8. |
| **Longitude** | `longitude` | Float |  | Longitude of the site centre. If either latitude or longitude is empty, the geofence check is skipped for deployments at this site. Precision 8. |
| **Geofence Radius (meters)** | `geofence_radius_meters` | Int |  | Maximum distance in metres between the guard and the site at check-in. A value of 0 or empty is treated as 200 by the check. Default `200`. |
| **Contract Start Date** | `contract_start_date` | Date |  | Start of the contract. Informational: no code in the app reads it. |
| **Contract End Date** | `contract_end_date` | Date |  | End of the contract. Drives **Contract Status**, the headline alert on the form and the Contract Expiry report. |
| **Contract Value** | `contract_value` | Currency |  | Value of the contract. Shown by the Contract Expiry report; not used in billing. |
| **Contract Status** | `contract_status` | Select |  | Calculated on every save from **Contract End Date**; do not edit by hand. See Behaviour. Options: `Active`, `Expiring`, `Expired`. Read-only. |
| **SLA Response Time (minutes)** | `sla_response_time_minutes` | Int |  | Contracted incident response time in minutes. Informational (shown in the Android app); the escalation task does not use it. |
| **SLA Document** | `sla_document` | Attach |  | Attachment of the signed SLA. Not read by any code. |
| **Special Requirements** | `special_requirements` | Small Text |  | Free-text instructions for guards at this site. Saving the record queues an automatic English/French translation into the hidden `special_requirements_en` and `special_requirements_fr` fields. |
| **Client Notification Level** | `client_notification_level` | Select |  | Which new occurrences at this site are e-mailed to the site contacts. The default is the text `None`, so no client e-mail is sent until you change it. Options: `All`, `High and Critical`, `Critical Only`, `None`. Default `None`. |
| **Contracted Daily Hours** | `contracted_daily_hours` | Float |  | Total guarding hours per day that the contract requires. Used by the Monthly Compliance report and the dashboard API in `api/reports.py`. Field help text: “Total contracted guarding hours per day for this site”. |
| **Contracted Posts Count** | `contracted_posts_count` | Int |  | Number of posts the contract requires. Informational (shown in the Android app). Field help text: “Number of contracted guard posts”. |
| **Supervisor PIN** | `supervisor_pin` | Password |  | Stored encrypted (Password field). `coale_guardaops.api.face.verify_supervisor_pin(client_site, pin)` decrypts it on the server and compares it with the PIN typed on the phone, so a supervisor can override a failed face verification. Field help text: “PIN for supervisor override when face verification fails”. |
| **Posts** | `posts` | Table |  | The guard posts of the site. Post names must match the names used on rosters and deployments. See [Guard Post](guard-post.md). |
| **Site Contacts** | `site_contacts` | Table |  | Client contacts. Rows with **Receives Notifications** ticked and an e-mail address get incident e-mails. See [Site Contact](site-contact.md). |
| **Special Requirements (EN)** | `special_requirements_en` | Small Text |  | Machine-maintained English version of **Special Requirements**; written by the translation job, not by users. Hidden on the form. |
| **Special Requirements (FR)** | `special_requirements_fr` | Small Text |  | Machine-maintained French version of **Special Requirements**; written by the translation job, not by users. Hidden on the form. |

Sections on the form, in order: **GPS & Geofencing**, **Contract Details**, **Contract Hours & Security**, **Guard Posts**, **Site Contacts**, **Translations**.

## Naming, type and linked DocTypes

Named by the value of the `site_name` field (`autoname = field:site_name`); that value must therefore be unique. Submittable: no. Track changes: on. Title field: `site_name`. Default sort: `modified` DESC.

Linked DocTypes: child tables [Guard Post](guard-post.md) (`posts`) and [Site Contact](site-contact.md) (`site_contacts`); links to the stock DocTypes **Company**, **Customer** and **Address**. Referenced by [Roster Schedule](roster-schedule.md), [Guard Deployment](guard-deployment.md), [Guard Team](guard-team.md), [Standby Pool](standby-pool.md), [Occurrence](occurrence.md) and [Mobile Device](mobile-device.md). The form dashboard groups **Operations** (Guard Deployment, Roster Schedule, Standby Pool) and **Incidents** (Occurrence).

> **Unverified in the sandbox:** the source defines the hidden fields `special_requirements_en` and `special_requirements_fr` and a **Translations** section. The sandbox database is behind the source and its Client Site form does not show them.

## Permissions

| Role | Read | Write | Create | Delete | Report | Export | Print | Email | Share |
|---|---|---|---|---|---|---|---|---|---|
| GuardForce Admin | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| GuardForce Ops Manager | Yes | Yes | Yes |  | Yes | Yes | Yes | Yes | Yes |
| GuardForce Site Supervisor | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Guard | Yes |  |  |  | Yes |  |  |  |  |
| GuardForce Country Manager | Yes |  |  |  | Yes | Yes | Yes |  |  |
| GuardForce Regional Director | Yes |  |  |  | Yes | Yes | Yes |  |  |

The DocType is not submittable, so Submit and Cancel do not apply.

## Behaviour

**Contract status** (`validate` calls `ClientSite.compute_contract_status`). If **Contract End Date** is empty the status is `Active`. Otherwise the end date is compared with today: before today gives `Expired`; 0 to 90 days ahead gives `Expiring`; later gives `Active`. **Status** is ignored, so a `Closed` site with a future end date still shows `Active`. In the screenshot the end date 31-01-2027 is 88 days after the capture date (04-11-2026), so the field reads `Expiring`.

**Form script** (`client_site.js`):
- The status indicator is green, orange or dark grey for `Active`, `Suspended`, `Closed`.
- **View Site on Map** appears when both coordinates are set and opens `https://www.google.com/maps?q=<lat>,<lng>` in a new tab.
- A red headline alert **Contract has expired!** shows when the end date is in the past; an orange alert **Contract expires on <date>** shows when it is 0 to 30 days away.

**Geofence.** `Guard Deployment.validate_geofence` returns without checking when the site has no latitude or longitude. Otherwise it throws `You are {0}m from the site. Must be within {1}m to check in.` when the Haversine distance exceeds the radius. See [Check-in and check-out](../workflows/check-in-and-check-out.md).

**Client notifications.** On insert of an [Occurrence](occurrence.md) the level decides whether an e-mail is sent: `All` for every severity, `High and Critical` for those two, `Critical Only` for `Critical`, `None` for nothing. Recipients are the **Site Contacts** rows with **Receives Notifications** ticked and an e-mail address. See [Incidents and SLA notifications](../workflows/incidents-and-sla-notifications.md).

**SOS SMS.** `_send_sos_sms` (see [SOS panic alert](../workflows/sos-panic-alert.md)) reads one Site Contact row of the site (limit 1, no explicit order) and sends an SMS only if that row has a phone number.

**Daily coverage.** `compute_daily_coverage` (06:00) loops over `Active` sites and, for each post, counts today's deployments in `Scheduled` or `Checked-In`. When the count is below `required_headcount` (or 1) it publishes the realtime event `coverage_gap`.

**Translation.** `doc_events` registers `utils.translation.enqueue_translation` on `Client Site.on_update`; changed **Special Requirements** text is queued on the `long` queue. See [Translation](../administration/translation.md).

**Mobile API.** `create_client_site(site_name, company, customer, latitude, longitude, geofence_radius_meters)` creates an `Active` site with `ignore_permissions=True` and throws `Client Site '{0}' already exists` for a duplicate name. `get_site_posts(client_site)` returns the post names and shift types.

## Related pages

- [Client sites and guard posts](../workflows/client-sites-and-guard-posts.md)
- [Guard Post](guard-post.md)
- [Site Contact](site-contact.md)
- [Contract Expiry report](../reports/contract-expiry.md)
- [Site Profitability report](../reports/site-profitability.md)
- [Translation](../administration/translation.md)
