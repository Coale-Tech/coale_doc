---
title: Driver
order: 260
---

A Driver is the master record of a person who drives your vehicles: identity, licence, certificates, assigned vehicle, telematics identifiers, behaviour statistics and the compliance documents whose expiry Coale Fleet watches.

![Driver form showing personal details, licence and vehicle assignment](../images/driver-01-form-a.png)

![Driver form continued with behaviour scores and compliance documents](../images/driver-01-form-b.png)

- DocType: `Driver` (module Fleet Management), standard.
- Naming: `naming_series:`.
- Title field: `full_name`.
- Track changes: yes.
- Linked DocTypes: Gender, Employee, [Driver Certification](driver.md), Vehicle, [Telematics Device](telematics-device.md), [Fleet Document](fleet-document-type.md).

## Required details

First Name, Licence Number and Licence Expiry are required. The licence class is one of A1, A2, A3, B1, B2, B3, C1, C, CE, CD, D1, D2, D3, E, F and G. Status is Active, On Leave, Suspended or Terminated.

## What happens when you save

- **Full Name** is built from the first, middle and last names.
- If **Employee** is set and that Employee is not active, you see `Warning: Employee {0} is not active (Status: {1})`.
- One Employee can belong to only one driver: `Employee {0} is already linked to Driver {1}`.
- An expired licence stops the save: `Driver license has expired on {0}`. A licence that expires within 30 days saves with `Warning: Driver license expires in {0} days`.
- Setting the status to **Terminated** clears **Primary Vehicle** and **Current Vehicle**, with the message `Primary vehicle assignment cleared due to termination`.
- Saving a driver marks the linked Employee as a driver and stores the driver record on the Employee. Deleting the driver clears both again.

## Documents and certifications

Two tables keep compliance records:

- **Certifications** hold training certificates: name, issuing authority, issue and expiry dates and the scan. See the table below.
- **Documents** hold licence-style documents such as the Medical Certificate or PSV licence, each linked to a [Fleet Document Type](fleet-document-type.md). The daily document check sets each row's status to Valid, Expiring Soon or Expired and raises a [Fleet Alert](fleet-alert.md).

Daily jobs also write notifications for licences, certifications and medical certificates about to expire, using **Document Expiry Reminder Days** from [Fleet Settings](../getting-started/fleet-settings.md). The job that suspends drivers with an expired licence sets them to Suspended and clears their vehicles. See [Drivers and documents](../workflows/drivers-and-documents.md).

## Behaviour statistics

The speeding, braking, cornering, acceleration and idling counts, the six component scores and the **Behavior Score** are read-only. They are filled from telematics events and the [Driver Behavior Log](driver-behavior-log.md) process. **Update Performance Stats** (the whitelisted method `update_performance_stats`) recalculates total trips and total distance from submitted trips.

## Helper functions

Other parts of the app use `get_available_drivers` (Active drivers not on an In Progress trip), `get_driver_user` (the user who signs in as the driver, from the Employee or the driver's email) and `get_driver_for_user` (the reverse).

![Driver list filtered to demonstration drivers](../images/driver-02-list.png)

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Series | `naming_series` | Select | Yes | Series used to name the driver. Options: `DRV-.YYYY.-.####`. Default `DRV-.YYYY.-.####`. |
| First Name | `first_name` | Data | Yes | First name. |
| Middle Name | `middle_name` | Data |  | Middle name. |
| Last Name | `last_name` | Data |  | Last name. |
| Full Name | `full_name` | Data |  | Built from the name parts on save. Read-only. Shown in list view. |
| Status | `status` | Select |  | Active, On Leave, Suspended or Terminated. Terminated clears the vehicle assignments. Options: `Active`, `On Leave`, `Suspended`, `Terminated`. Default `Active`. Shown in list view. |
| Image | `image` | Attach Image |  | Photo. |
| **Details** | | Section | | |
| Gender | `gender` | Link |  | Gender. Links to Gender. |
| Date of Birth | `date_of_birth` | Date |  | Date of birth. |
| Cell Number | `cell_number` | Data |  | Mobile number. Validated as Phone. |
| Email | `email` | Data |  | Email address. Used to send performance reviews. Validated as Email. |
| Employee | `employee` | Link |  | HR Employee record for this driver. One employee can be linked to one driver. Links to Employee. |
| **License Information** | | Section | | |
| License Number | `license_number` | Data | Yes | Driving licence number. Unique. |
| License Class | `license_class` | Select |  | Licence class. Options: `A1`, `A2`, `A3`, `B1`, `B2`, `B3`, `C1`, `C`, `CE`, `CD`, `D1`, `D2`, `D3`, `E`, `F`, `G`. |
| License Expiry Date | `license_expiry` | Date | Yes | Licence expiry date. An expired licence blocks saving; one expiring within 30 days shows a warning. Shown in list view. |
| Issuing Authority | `issuing_authority` | Data |  | Authority that issued the licence. |
| License Document | `license_document` | Attach Image |  | Scan of the licence. |
| **Certifications** | | Section | | |
| Certifications | `certifications` | Table |  | Training certificates held by the driver. Child table of [Driver Certification](driver.md). |
| **Medical Information** | | Section | | |
| Last Medical Exam | `last_medical_exam` | Date |  | Date of the latest medical examination. |
| Medical Certificate Expiry | `medical_certificate_expiry` | Date |  | Medical certificate expiry date. |
| Blood Group | `blood_group` | Select |  | Blood group. Options: (blank), `A+`, `A-`, `B+`, `B-`, `O+`, `O-`, `AB+`, `AB-`. |
| Emergency Contact Name | `emergency_contact_name` | Data |  | Emergency contact. |
| Emergency Contact Number | `emergency_contact_number` | Data |  | Emergency contact number. Validated as Phone. |
| **Assigned Vehicles** | | Section | | |
| Primary Vehicle | `primary_vehicle` | Link |  | Vehicle normally driven. Cleared when the driver is terminated or suspended for an expired licence. Links to Vehicle. |
| **Telematics Integration** | | Section | | |
| Ruptela Driver ID | `ruptela_driver_id` | Data |  | Driver ID on the Ruptela platform. |
| iButton/RFID ID | `ibutton_id` | Data |  | Driver identification key number. |
| Currently Driving | `current_vehicle` | Link |  | Vehicle being driven now, from telematics. Links to Vehicle. Read-only. |
| Current Device | `current_device` | Link |  | Telematics device in use. Links to [Telematics Device](telematics-device.md). Read-only. |
| Last Activity | `last_activity` | Datetime |  | Last telematics activity. Read-only. |
| **Performance** | | Section | | |
| Total Trips | `total_trips` | Int |  | Trips driven. Default `0`. Read-only. |
| Total Distance (Km) | `total_distance_km` | Float |  | Distance driven in km. Default `0`. Read-only. |
| Driver Score | `driver_score` | Rating |  | Manual star rating. |
| Last Incident Date | `last_incident_date` | Date |  | Date of the latest incident. Read-only. |
| **Driver Behavior (from Telematics)** | | Section | | |
| Behavior Score | `behavior_score` | Float |  | Latest behaviour score, 0 to 100. Read-only. Shown in list view. |
| Speeding Events | `speeding_events` | Int |  | Default `0`. Read-only. |
| Harsh Braking | `harsh_braking_events` | Int |  | Default `0`. Read-only. |
| Harsh Cornering | `harsh_cornering_events` | Int |  | Default `0`. Read-only. |
| Harsh Acceleration | `harsh_acceleration_events` | Int |  | Default `0`. Read-only. |
| Idling Events | `idling_events` | Int |  | Default `0`. Read-only. |
| Period | `behavior_period` | Data |  | Period the behaviour statistics cover. Default `Last 30 days`. Read-only. |
| **Ecodriving Scores (from Ruptela)** | | Section | | |
| Acceleration Score | `acceleration_score` | Float |  | Score 0-100 for acceleration behavior Read-only. |
| Braking Score | `braking_score` | Float |  | Score 0-100 for braking behavior Read-only. |
| Cornering Score | `cornering_score` | Float |  | Score 0-100 for cornering behavior Read-only. |
| Speeding Score | `speeding_score` | Float |  | Score 0-100 for speed compliance Read-only. |
| Idling Score | `idling_score` | Float |  | Score 0-100 for idling behavior Read-only. |
| Fuel Efficiency Score | `fuel_efficiency_score` | Float |  | Score 0-100 for fuel efficiency Read-only. |
| **Additional Information** | | Section | | |
| Total Driving Hours | `total_driving_hours` | Float |  | Total driving hours from telematics Read-only. |
| Tachograph ID | `tachograph_id` | Data |  | Digital tachograph card number. |
| **Documents** | | Section | | |
| Documents | `documents` | Table |  | Compliance documents with expiry tracking, such as medical certificate and PSV licence. Child table of [Fleet Document](fleet-document-type.md). |

### Certifications

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Certification Name | `certification_name` | Data | Yes | Name of the certificate, for example Defensive Driving. Shown in list view. |
| Issuing Authority | `issuing_authority` | Data |  | Body that issued it. Shown in list view. |
| Issue Date | `issue_date` | Date |  | Date issued. Shown in list view. |
| Expiry Date | `expiry_date` | Date |  | Date it expires. A daily job reminds you before this date. Shown in list view. |
| Certificate Document | `certificate_document` | Attach |  | Scanned certificate. |

### Documents

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Document Type | `document_type` | Link | Yes | Fleet Document Type. Links to [Fleet Document Type](fleet-document-type.md). Shown in list view. |
| Document Number | `document_number` | Data | Yes | Number on the document. Shown in list view. |
| License Categories | `license_categories` | Data |  | Licence categories covered. Used for driver documents. Shown when `eval:doc.parenttype=='Driver'`. |
| Issuing Authority | `issuing_authority` | Data |  | Issuer. |
| Issue Date | `issue_date` | Date | Yes | Date issued. Shown in list view. |
| Expiry Date | `expiry_date` | Date | Yes | Expiry date; the daily job sets Status from it. Shown in list view. |
| Renewal Reminder Days | `renewal_reminder_days` | Int |  | Days before expiry when the document counts as Expiring Soon. Copied from the document type by the daily job. Read-only. |
| Cost to Company | `documentcost_to_company` | Currency |  | Cost of the document to the company. Shown when `eval:doc.parenttype=='Vehicle'`. |
| Status | `status` | Select |  | Valid, Expiring Soon or Expired. Set by the daily job. Options: `Valid`, `Expiring Soon`, `Expired`. Read-only. Shown in list view. |
| Attachment | `attachment` | Attach |  | Scanned document. |
| Renewal Cost | `renewal_cost` | Currency |  | Cost of the latest renewal. |
| Initial Cost | `initial_cost` | Currency |  | Cost when first obtained. |
| Total Cost | `total_cost` | Currency |  | Initial plus renewal cost. Read-only. |
| Notes | `notes` | Small Text |  | Notes. |
| Alert Created | `alert_created` | Check |  | Set when the daily job has raised an alert for this document. Default `0`. Read-only. Hidden. |
| Last Alert Date | `last_alert_date` | Date |  | Date of the latest alert. Read-only. Hidden. |

The status, reminder days and alert fields in the documents table are set by the daily job, not by you.

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  |  | Yes | Yes | Yes |
| Fleet Manager | Yes | Yes | Yes |  |  |  | Yes | Yes |

Certifications and documents: access follows the parent document.

## See also

- [Fleet Document Type](fleet-document-type.md) and [Fleet Alert](fleet-alert.md)
- [Driver Behavior Log](driver-behavior-log.md), [Driver Performance Review](driver-performance-review.md) and [Coaching Session](coaching-session.md)
- [Driver Achievement](driver-achievement.md)
- [Drivers and documents workflow](../workflows/drivers-and-documents.md)
