---
title: Reference
order: 40
---

One page per DocType: naming, every field, permissions and the checks the form applies.

| Page | What it covers |
|---|---|
| [Trip](trip.md) | A Trip is one journey of a vehicle and driver, from planning through completion. |
| [Route](route.md) | A Route is a reusable journey between two locations: its distance, expected hours and fuel, planned stops, and the costs that normally come with it. |
| [Trip Expense Type](trip-expense-type.md) | A Trip Expense Type is a category of trip cost, such as Tolls or Driver Allowance, that carries the ledger account the cost is posted to when a trip is completed. |
| [Trip Breakdown](trip-breakdown.md) | A Trip Breakdown records a vehicle fault or accident during a Trip. |
| [Fleet Audit Log](fleet-audit-log.md) | Fleet Audit Log is an append-only record of security and configuration events in Coale Fleet: who changed Fleet Settings, which fuel tank warehouses were created for vehicles, which mobile logins succeeded, failed or were blocked, and errors returned by the Ruptela API. |
| [Custom Fields](custom-fields.md) | Coale Fleet extends ten ERPNext, HRMS and Frappe standard DocTypes with custom fields. |
| [Fleet Location](fleet-location.md) | A Fleet Location is a named place or geozone, such as a depot, a customer yard or a fuel station. |
| [Fleet Region](fleet-region.md) | A Fleet Region is a named area, such as a branch territory, that you can attach to routes to group them. |
| [Fuel Entry](fuel-entry.md) | A Fuel Entry records fuel moving in or out of a tank, or fuel bought at an outside station, and posts the matching stock movement when you submit it. |
| [Fuel Pump](fuel-pump.md) | A Fuel Pump is a dispenser attached to a fuel storage tank; it carries the meter that Daily Fuel Reconciliation reads and the running total of fuel issued through it. |
| [Tank Calibration Chart](tank-calibration-chart.md) | A Tank Calibration Chart turns a dip-stick reading into litres for one fuel tank, either from the tank's dimensions or from a table of measured points. |
| [Daily Fuel Reconciliation](daily-fuel-reconciliation.md) | A Daily Fuel Reconciliation compares how much fuel left a tank, by dip stick, with how much the pumps say they dispensed, and flags any difference. |
| [Vehicle Cost Summary](vehicle-cost-summary.md) | A Vehicle Cost Summary adds up what one vehicle cost over a period, by category, and compares the cost per kilometre with a benchmark. |
| [Fleet Cost Center](fleet-cost-center.md) | A Fleet Cost Center is a recurring overhead, such as a garage, an office or a software licence, together with the rule that spreads it over vehicles. |
| [Fleet Expense](fleet-expense.md) | A Fleet Expense records a one-off overhead cost, charged either to one vehicle or shared across the whole fleet. |
| [Tyre](tyre.md) | A Tyre is the record of one physical tyre: its specification, purchase details, tread depth, where it is fitted, how far it has run and what it has cost per kilometre. |
| [Tyre Position](tyre-position.md) | A Tyre Position is a named place for a tyre on a vehicle, such as Front Left (`FL`) or Drive 1 Right Outer (`D1RO`). |
| [Vehicle Tyre Configuration](vehicle-tyre-configuration.md) | A Vehicle Tyre Configuration is a reusable tyre layout, such as `6x4 Prime Mover` with eleven positions, that you assign to vehicles so that movements and inspections accept only positions the vehicle really has. |
| [Tyre Movement](tyre-movement.md) | A Tyre Movement is the submitted record of what happens to one or more tyres: fitting, removal, rotation, transfer to a warehouse, transfer to a retreader or disposal. |
| [Tyre Inspection](tyre-inspection.md) | A Tyre Inspection records the tread depth, pressure, wear and damage of every tyre on a vehicle, works out whether the vehicle passes, and raises a corrective Fleet Work Order when something needs attention. |
| [Tyre Retread](tyre-retread.md) | A Tyre Retread records a tyre sent to a retreader: when it left, when it is due back, what it costs and whether it passed the quality check. |
| [Fleet Work Order](fleet-work-order.md) | A Fleet Work Order is the job card for servicing or repairing a vehicle: the problem, the parts used from stock, the labour and garage costs, and the dates it was started and finished. |
| [Truck and Trailer Inspection](truck-and-trailer-inspection.md) | A Truck and Trailer Inspection is a pre-trip or periodic safety check of a truck or trailer: you go through a checklist built from a Truck Inspections Template, mark each point Pass, Fail or N/A, and an inspection with a Fail result raises a corrective Fleet Work Order. |
| [Truck inspection checklists](truck-inspection-checklists.md) | The checklist child tables are the rows inside a Truck Inspections Template and, in older records, inside a Truck and Trailer Inspection. |
| [Truck Inspections Template](truck-inspections-template.md) | A Truck Inspections Template is the master checklist for a vehicle type. |
| [Truck Driver](truck-driver.md) | A Truck Driver is a simple driver card from the older maintenance module: name, phone number, status and a table of document attachments. |
| [Truck Log](truck-log.md) | A Truck Log is a one-line status entry for a vehicle on a date: Idle, Under Maintenance, On Trip or Disabled. |
| [Driver](driver.md) | A Driver is the master record of a person who drives your vehicles: identity, licence, certificates, assigned vehicle, telematics identifiers, behaviour statistics and the compliance documents whose expiry Coale Fleet watches. |
| [Driver Behavior Log](driver-behavior-log.md) | A Driver Behavior Log holds one driver's telematics-based driving score for a day, week or month: event counts, component scores, distance driven, grade, rank and comparison with the fleet and with the previous period. |
| [Driver Performance Review](driver-performance-review.md) | A Driver Performance Review is the formal write-up of a driver's results for a period: score, grade and rank, driving statistics, event counts, areas to improve and recommendations. |
| [Coaching Session](coaching-session.md) | A Coaching Session records a meeting between a coach and a driver: why it was held, what was discussed, the actions agreed and the outcome. |
| [Driver Badge](driver-badge.md) | A Driver Badge is a recognition that drivers earn for safe, smooth or consistent driving. |
| [Driver Achievement](driver-achievement.md) | A Driver Achievement records that a driver earned a Driver Badge on a date, with the score or streak that qualified them. |
| [Fleet Alert](fleet-alert.md) | A Fleet Alert is a notification record that something needs attention: a document about to expire, a driver whose score is falling, fuel that does not add up, an overdue trip. |
| [Fleet Document Type](fleet-document-type.md) | A Fleet Document Type is a category of compliance document, such as a road licence, insurance certificate or medical certificate, with its default validity and reminder period. |
| [Fleet Accident Report](fleet-accident-report.md) | A Fleet Accident Report records an accident involving a vehicle: when and where it happened, who was driving, how severe it was, the police report and the photos. |
| [Fleet Damage Assessment](fleet-damage-assessment.md) | A Fleet Damage Assessment lists the damaged components of a vehicle after an accident, with the estimated repair cost of each, the assessor's recommendation and photos. |
| [Fleet Insurance Claim](fleet-insurance-claim.md) | A Fleet Insurance Claim tracks an insurance claim for an accident from filing to settlement: the amount claimed, the insurer's assessment, the settlement and the excess. |
| [Telematics Device](telematics-device.md) | A Telematics Device is one GPS tracker, identified by its IMEI, that is fitted to a vehicle and reports positions, events and sensor readings to Coale Fleet through the Ruptela integration. |
| [Telematics Event](telematics-event.md) | A Telematics Event is a single occurrence reported by a tracker, such as speeding, harsh braking, idling, a geofence crossing or a fuel drain, stored with its position, severity and an acknowledgement trail. |
| [Telematics Track Point](telematics-track-point.md) | A Telematics Track Point is one recorded position of a device, with speed, odometer, fuel level and engine data, kept for a limited number of days so that a vehicle's route can be replayed and fuel burned can be estimated. |
| [Mobile Session](mobile-session.md) | A Mobile Session records one sign-in of a driver or supervisor on a phone or tablet: who, which device, from which address, when it was last active and when it expires. |
| [Mobile Sync Queue](mobile-sync-queue.md) | A Mobile Sync Queue entry is one change made on a mobile device while offline (create, update, delete or sync) that is waiting to be applied on the server, with its payload, priority, status and retry count. |
| [Mobile Sync Log](mobile-sync-log.md) | A Mobile Sync Log entry is one line in the audit trail of mobile activity: which user did what (login, master data sync, trip sync, telematics sync, dashboard load, and so on), from which device and address, whether it worked and how long it took. |
