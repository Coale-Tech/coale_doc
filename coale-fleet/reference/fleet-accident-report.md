---
title: Fleet Accident Report
order: 300
---

A Fleet Accident Report records an accident involving a vehicle: when and where it happened, who was driving, how severe it was, the police report and the photos. It is the starting point of the damage assessment and the insurance claim.

![Fleet Accident Report with vehicle, driver, severity and description](../images/fleet-accident-report-01-form-a.png)

![Police report, photos and links to the assessment and claim](../images/fleet-accident-report-01-form-b.png)

- DocType: `Fleet Accident Report` (module Fleet Management), submittable.
- Naming: `naming_series:`.
- Track changes: yes.
- Linked DocTypes: Vehicle, [Driver](driver.md), [Trip](trip.md), Company, [Accident Photo](fleet-accident-report.md), [Trip Breakdown](trip-breakdown.md), [Fleet Work Order](fleet-work-order.md), [Fleet Damage Assessment](fleet-damage-assessment.md), [Fleet Insurance Claim](fleet-insurance-claim.md).

## Required details

Vehicle, Driver, Company, Accident Date, Status and Description are required. Status is Draft, Reported, Under Investigation or Closed; Severity is Minor, Moderate, Severe or Fatal.

Other details are optional: **Vehicle Driveable** (ticked by default), the location description with latitude, longitude and map position, weather (Clear, Rain, Fog, Snow, Other), road conditions (Dry, Wet, Icy, Gravel, Other) and the driver's statement. Tick **Police Report Filed** to show the report number, station, date and document. Add photos in the **Accident Photos** table.

The vehicle and driver names are filled in for you.

## Linking a trip

You can link the [Trip](trip.md) the vehicle was on. A new report accepts only a trip that is In Progress or Breakdown: `Linked trip must be In Progress or Breakdown`.

If **Vehicle Driveable** is unticked and a trip is linked, saving the new report creates a [Trip Breakdown](trip-breakdown.md) and a work order for the trip, stores them in **Breakdown Record** and **Work Order**, and shows `Trip Breakdown {0} and Work Order created due to undriveable vehicle`.

> **Unverified:** The breakdown created from an undriveable vehicle was not run on the verification site because no vehicle had a trip that was In Progress or in Breakdown. The demonstration reports have no linked trip.

## Creating the damage assessment

On a saved report that has no assessment and whose status is Reported or Under Investigation, choose **Actions > Create Damage Assessment**. The app creates a [Fleet Damage Assessment](fleet-damage-assessment.md) with status Pending, dated today, stores it in **Damage Assessment** and shows `Damage Assessment {0} created`. If one exists you see `Damage Assessment already exists: {0}`.

Create the assessment while the report is still a draft. The report is then submitted with its links in place.

The insurance claim is created from the assessment: see [Fleet Insurance Claim](fleet-insurance-claim.md).

![Fleet Accident Report list showing severity and status](../images/fleet-accident-report-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select |  | Series used to name the report. Options: `ACC-.YYYY.-.####`. Default `ACC-.YYYY.-.####`. Hidden. |
| Vehicle | `vehicle` | Link | Yes | Vehicle involved. Links to Vehicle. Shown in list view. |
| Vehicle Plate | `vehicle_plate` | Data |  | Licence plate. Read-only. Fetched from `vehicle.license_plate`. |
| Driver | `driver` | Link | Yes | Driver at the time. Links to [Driver](driver.md). |
| Driver Name | `driver_name` | Data |  | Name of the driver. Read-only. Fetched from `driver.full_name`. |
| Trip | `trip` | Link |  | Trip in progress, if any. It must be In Progress or Breakdown. Links to [Trip](trip.md). |
| Company | `company` | Link | Yes | Company. Links to Company. Default `{frappe.defaults.get_user_default('Company')}`. |
| Accident Date | `accident_date` | Datetime | Yes | Date and time of the accident. Default `Now`. Shown in list view. |
| Status | `status` | Select | Yes | Draft, Reported, Under Investigation or Closed. Options: `Draft`, `Reported`, `Under Investigation`, `Closed`. Default `Draft`. Shown in list view. |
| Severity | `severity` | Select |  | Minor, Moderate, Severe or Fatal. Options: `Minor`, `Moderate`, `Severe`, `Fatal`. Shown in list view. |
| Vehicle Driveable | `vehicle_driveable` | Check |  | Untick when the vehicle cannot continue. With a linked trip this creates a Trip Breakdown and a Fleet Work Order. Default `1`. |
| **Location** | | Section | | |
| Location Description | `location_description` | Data |  | Where it happened. |
| Latitude | `latitude` | Float |  | Latitude. |
| Longitude | `longitude` | Float |  | Longitude. |
| Geolocation | `geolocation` | Geolocation |  | Map location. |
| **Incident Details** | | Section | | |
| What Happened | `description` | Text Editor | Yes | What happened. |
| Weather Conditions | `weather_conditions` | Select |  | Weather. Options: (blank), `Clear`, `Rain`, `Fog`, `Snow`, `Other`. |
| Road Conditions | `road_conditions` | Select |  | Road surface. Options: (blank), `Dry`, `Wet`, `Icy`, `Gravel`, `Other`. |
| Driver Statement | `driver_statement` | Text Editor |  | Statement of the driver. |
| **Police Report** | | Section | | |
| Police Report Filed | `police_report_filed` | Check |  | Tick if a police report was filed. |
| Police Report Number | `police_report_number` | Data |  | Occurrence book or report number. Shown when `police_report_filed`. |
| Police Station | `police_station` | Data |  | Station. Shown when `police_report_filed`. |
| Police Report Date | `police_report_date` | Date |  | Date of the report. Shown when `police_report_filed`. |
| Police Report Document | `police_report_document` | Attach |  | Copy of the report. Shown when `police_report_filed`. |
| **Photos / Evidence** | | Section | | |
| Accident Photos | `accident_photos` | Table |  | Photos of the scene. Child table of [Accident Photo](fleet-accident-report.md). |
| **Related Records** | | Section | | |
| Breakdown Record | `breakdown_record` | Link |  | Trip Breakdown created for an undriveable vehicle. Links to [Trip Breakdown](trip-breakdown.md). Read-only. |
| Work Order | `work_order` | Link |  | Fleet Work Order created for an undriveable vehicle. Links to [Fleet Work Order](fleet-work-order.md). Read-only. |
| Damage Assessment | `damage_assessment` | Link |  | Damage Assessment created from this report. Links to [Fleet Damage Assessment](fleet-damage-assessment.md). Read-only. |
| Insurance Claim | `insurance_claim` | Link |  | Insurance Claim created from the assessment. Links to [Fleet Insurance Claim](fleet-insurance-claim.md). Read-only. |
| Amended From | `amended_from` | Link |  | Original document when this one is an amendment. Links to [Fleet Accident Report](fleet-accident-report.md). Read-only. |

### Accident photos

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Photo | `photo` | Attach Image | Yes | Image. Shown in list view. |
| Caption | `caption` | Data |  | Caption. Shown in list view. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| Fleet Manager | Yes | Yes | Yes | Yes | Yes | Yes |  |  |
| System Manager | Yes | Yes | Yes | Yes | Yes | Yes |  |  |

Accident photos: access follows the parent document.

## See also

- [Fleet Damage Assessment](fleet-damage-assessment.md) and [Fleet Insurance Claim](fleet-insurance-claim.md)
- [Accident Claims Summary](../reports/accident-claims-summary.md)
- [Driver](driver.md)
- [Accidents, damage and claims workflow](../workflows/accidents-damage-and-claims.md)
