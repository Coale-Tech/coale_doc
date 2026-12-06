---
title: Error Messages
order: 62
---

This page lists the validation and permission messages that Coale Fleet raises, grouped by the form or action that raises them. Text in braces such as `{0}` is replaced with the value from your record. Messages are translated when a translation exists.

For the Ruptela connection and background jobs see [Troubleshooting](troubleshooting.md); for where details are recorded see [Logs](logs.md).

## How messages appear

| Where | What you see |
|---|---|
| Desk form | A dialog titled with the message; the document is not saved or submitted |
| Desk button action | A dialog with the message; nothing is changed |
| SPA | The message text returned by the server |
| REST/RPC call | HTTP 417 (validation) or 403 (permission) with the message in `_server_messages` |

## Messages

| Message | Raised by | When | What to do |
|---|---|---|---|
| `Not permitted` | Trip actions, API guard | The user lacks write (or read) permission on Trip, or has no fleet role when calling a `coale_fleet.*` method | Give the user the Fleet Manager role or the Trip permission they need |
| `{0} not available: {1}` | Lookups API | A lookup asked for a DocType or field that is not on the allowed list | Request only Company, Warehouse, Supplier, Employee, Item or Account with the listed fields |
| `Only Trucks can have a default trailer assigned` | Vehicle | A vehicle that is not a Truck has a Default Trailer | Clear Default Trailer or change Vehicle Type to Truck |
| `Default trailer must be a vehicle with type 'Trailer'. {0} is a {1}` | Vehicle | The Default Trailer is not of type Trailer | Pick a Vehicle whose Vehicle Type is Trailer |
| `Work Order must be submitted before starting` | Fleet Work Order | Start Work pressed on a draft work order | Submit the work order first |
| `Work Order must be In Progress to complete` | Fleet Work Order | Complete Work pressed when the status is not In Progress | Start the work order first |
| `Work Order must be started using the Start Work button before completing` | Fleet Work Order | Completing a work order that has no Started On time | Use Start Work, then complete |
| `Inspection must be submitted before starting` | Truck and Trailer Inspection | Start pressed on a draft inspection | Submit the inspection first |
| `Inspection must be Submitted or In Progress to complete` | Truck and Trailer Inspection | Complete pressed in another status | Check the inspection status |
| `Invalid period_type: {}` | Driver behavior analytics API | A period type other than the supported values was passed | Pass Daily, Weekly or Monthly |
| `Only System Managers or Fleet Managers can modify settings` | Settings API (SPA) | A user without write permission on Fleet Settings saves from the SPA | Use a Fleet Manager or System Manager account |
| `Invalid settings format` | Settings API (SPA) | The settings payload is not an object | Send a JSON object of field names and values |
| `Failed to save settings: {}` | Settings API (SPA) | Saving Fleet Settings from the SPA raised an error; the text of the error follows | Read the detail, fix the value, save again |
| `Invalid last_sync format. Please provide a valid ISO datetime string.` | Mobile API | The `last_sync` argument is not an ISO date-time | Send a value such as `2026-12-05T10:30:00` |
| `Driver {} is not active. Cannot create coaching session.` | Coaching Session | The driver's status is not Active | Re-activate the driver or choose another |
| `Follow-up date cannot be before session date` | Coaching Session | Follow Up Date is earlier than Session Date | Correct the dates |
| `A reconciliation already exists for {0} on {1}` | Daily Fuel Reconciliation | A second reconciliation for the same tank and date | Open the existing record |
| `No active calibration chart found for warehouse {0}. Please create one first.` | Daily Fuel Reconciliation, Tank Calibration Chart | The tank has no active Tank Calibration Chart | Create and activate a chart; see [Fuel Pumps and Tank Calibration](../workflows/fuel-pumps-and-tank-calibration.md) |
| `Closing volume {0} L cannot exceed tank capacity {1} L` | Daily Fuel Reconciliation | The closing dip converts to more than the tank capacity | Re-check the dip reading or the capacity |
| `Closing meter reading for pump {0} cannot be less than previous reading` | Daily Fuel Reconciliation | A pump's closing meter is below its opening meter | Correct the meter readings |
| `Variance Explanation is required when variance status is {0}` | Daily Fuel Reconciliation | Status is Warning or Critical, the explanation is empty and Require Variance Explanation is on | Enter the explanation |
| `Employee {0} is already linked to Driver {1}` | Driver | The employee already has a Driver record | Open the existing driver |
| `Driver license has expired on {0}` | Driver | The driver's licence expiry date is in the past | Enter the renewed licence expiry |
| `This badge was already awarded to this driver in the last 30 days` | Driver Achievement | The same badge was awarded to the driver within 30 days | No action needed |
| `Badge {} is not active` | Driver Achievement | The badge is switched off | Activate the Driver Badge |
| `Please set at least one award criterion (Score, Days, or Events)` | Driver Badge | All three criteria are empty | Set Required Score, Days or Events |
| `Overall Score must be between 0 and 100` | Driver Performance Review | Overall Score is outside 0-100 | Correct the score |
| `Driver {} is not active` | Driver Performance Review | The driver's status is not Active | Choose an active driver |
| `Damage Assessment already exists: {0}` | Fleet Accident Report | Create Damage Assessment pressed twice | Open the linked assessment |
| `Linked trip must be In Progress or Breakdown` | Fleet Accident Report | The trip is in another status when the report is created | Link a trip that is In Progress or in Breakdown |
| `Cost Per KM is required for Per KM allocation` | Fleet Cost Center | Allocation Method is Per KM and Cost Per KM is empty | Enter Cost Per KM |
| `Cost Per Day is required for Per Day allocation` | Fleet Cost Center | Allocation Method is Per Day and Cost Per Day is empty | Enter Cost Per Day |
| `Monthly Overhead Cost is required for Fixed Amount allocation` | Fleet Cost Center | Allocation Method is Fixed Amount and the amount is empty | Enter Monthly Overhead Cost |
| `Insurance Claim already exists: {0}` | Fleet Damage Assessment | Create Insurance Claim pressed twice | Open the linked claim |
| `Vehicle is required when Allocation Method is Direct` | Fleet Expense | Direct allocation with no Vehicle | Select the vehicle |
| `Latitude and Longitude are required for Circle geozones` | Fleet Location | Geozone Type is Circle and a coordinate is empty | Enter both coordinates |
| `Radius must be greater than 0 for Circle geozones` | Fleet Location | Circle with no radius | Enter Radius (m) |
| `Polygon Coordinates are required for Polygon geozones` | Fleet Location | Polygon with no coordinates | Enter the coordinate list |
| `Polygon must have at least 3 coordinate pairs` | Fleet Location | Fewer than 3 points | Add points |
| `Invalid polygon coordinates JSON: {}` | Fleet Location | Polygon Coordinates is not valid JSON | Use a list of [lat, lng] pairs |
| `Cannot link fuel to Trip {0} with status {1}` | Fuel Entry | The trip is Completed or Cancelled | Link a Draft, Planned or In Progress trip |
| `At least one fuel item is required` | Fuel Entry | No rows in Items | Add an item row |
| `Warehouse {0} is not configured as fuel storage. Enable 'Is Fuel Storage' in Warehouse settings.` | Fuel Entry | The warehouse is not a fuel tank | Tick Is Fuel Storage Tank on the Warehouse |
| `Warehouse {0} is not configured as fuel storage` | Fuel Entry | An item row uses a non-fuel warehouse | Use a fuel warehouse |
| `Odometer reading {0} km cannot be less than the previous reading {1} km` | Fuel Entry | The odometer is below the vehicle's last reading | Correct the reading |
| `Insufficient fuel in {0}. Available: {1}L, Required: {2}L` | Fuel Entry | The tank holds less fuel than the entry issues | Receive fuel into the tank or reduce the quantity |
| `No active calibration chart found for warehouse {0}` | Tank Calibration Chart | A dip conversion is requested for a tank with no active chart | Create an active chart |
| `At least 2 calibration points are required for measured calibration` | Tank Calibration Chart | Fewer than two dip/volume rows | Add rows |
| `Duplicate dip readings are not allowed` | Tank Calibration Chart | Two rows have the same dip | Remove duplicates |
| `Tank Diameter is required for cylindrical tanks` | Tank Calibration Chart | Cylindrical tank with no diameter | Enter Tank Diameter |
| `Tank Length is required for horizontal cylindrical tanks` | Tank Calibration Chart | Horizontal cylinder with no length | Enter Tank Length |
| `Tank Height is required for vertical cylindrical tanks` | Tank Calibration Chart | Vertical cylinder with no height | Enter Tank Height |
| `Length, Width, and Height are required for rectangular tanks` | Tank Calibration Chart | Rectangular tank with a missing dimension | Enter all three |
| `Volume must increase with dip reading. Check point at {0}` | Tank Calibration Chart | A volume is not larger than the previous row's | Correct the table |
| `Trip must be In Progress to mark as breakdown` | Trip Breakdown | Reporting a breakdown on a trip that is not In Progress | Start the trip first |
| `Trip must be In Progress to create a breakdown record` | Trip Breakdown | New breakdown for a trip in another status | Use a trip that is In Progress or in Breakdown |
| `Can only create resumption for active breakdowns` | Trip Breakdown | Resumption requested when the breakdown is not Active | Check the breakdown status |
| `Resumption trip already exists: {0}` | Trip Breakdown | Resumption created twice | Open the linked trip |
| `Work order already exists: {0}` | Trip Breakdown | Work order created twice | Open the linked work order |
| `Tyre status cannot be changed directly from {0} to {1}. Use Tyre Movement to change tyre status.` | Tyre | Status changed by hand to or from In Service, Spare, Retreading or Disposed | Create a Tyre Movement |
| `Please select a vehicle first` | Tyre Inspection | Fetch Tyres pressed with no vehicle | Select the vehicle |
| `Tyre {0} is not currently installed on vehicle {1}. It is on {2}` | Tyre Inspection | An inspected tyre is fitted elsewhere | Inspect tyres of this vehicle only |
| `Invalid tyre position '{0}' for vehicle {1}. Valid positions: {2}` | Tyre Movement | To Position is not in the vehicle's tyre configuration | Pick a listed position |
| `Vehicle is required for {0}` | Tyre Movement | Install, Remove or Rotate without a vehicle | Select the vehicle |
| `To Position is required for tyre {0} in {1}` | Tyre Movement | Install or Rotate row without a To Position | Select the position |
| `Tyre {0} is not available for installation. Current status: {1}` | Tyre Movement | The tyre is not New or Spare | Choose an available tyre |
| `Tyre {0} is already installed on vehicle {1}` | Tyre Movement | The tyre is fitted to another vehicle | Remove it first |
| `Tyre {0} is not in service. Current status: {1}` | Tyre Movement | Remove or Rotate for a tyre that is not In Service | Check the tyre status |
| `Tyre {0} is not installed on vehicle {1}` | Tyre Movement | The tyre is not on the selected vehicle | Select the correct vehicle |
| `Tyre {0} cannot be sent for retread. Current status: {1}` | Tyre Movement | Only Spare or In Service tyres can go to retread | Remove the tyre first |
| `Tyre {0} has reached maximum retread count ({1})` | Tyre Movement | Retread count has reached Max Retreads | Dispose of the tyre |
| `Tyre {0} must be in 'Retreading' status. Current status: {1}. Use Tyre Movement to transfer the tyre to retread first.` | Tyre Retread | The tyre was not sent to retread through Tyre Movement | Send it to retread with a Tyre Movement |
| `Tyre {0} has already been retreaded {1} times (max: {2}). Cannot retread again.` | Tyre Retread | Retread count has reached the maximum | Dispose of the tyre |
| `Period Start cannot be after Period End` | Vehicle Cost Summary | Dates are reversed | Correct the period |
| `Duplicate position code '{}'. Each position must have a unique code.` | Vehicle Tyre Configuration | The same position code appears twice | Use unique codes |
| `Distance must be greater than 0 km` | Route | Distance is zero or negative | Enter the route distance |
| `Origin and Destination cannot be the same location` | Route, Trip | Origin equals Destination | Choose different locations |
| `Trip must be submitted before starting` | Trip | Start Trip on a draft trip | Submit the trip |
| `Trip must be in Planned status to start` | Trip | Start Trip when the trip is not Planned | Check the status |
| `Trip must be In Progress to complete` | Trip | Complete Trip when the trip is not In Progress | Start the trip first |
| `Cannot add expenses to trip with status: {0}` | Trip | Expense added to a trip that is not In Progress or Completed | Use an active or completed trip |
| `Cannot issue fuel for trip with status: {0}` | Trip | Fuel requested for a trip that is not Draft, Planned or In Progress | Use an open trip |
| `No payable/cash account found. Please set 'Payable Account' on the Trip or 'Default Cash Account' on Company {0}.` | Trip completion | The expense journal has no credit account | Set Payable Account on the trip or the company's Default Cash Account |
| `Row {0}: No expense account found for expense type '{1}'. Please set an expense account on the Trip Expense Type.` | Trip completion | An expense row has no account and its type has none | Set the Expense Account on the Trip Expense Type |
| `Trip Expense Type 'Fuel' is required for external station fuel accounting. Please create a Trip Expense Type named 'Fuel' with an expense account.` | Trip completion | External station fuel is present and the Fuel expense type has no account | Set the account on Trip Expense Type Fuel |
| `Vehicle is required to sync from Ruptela` | Trip | Sync from Ruptela with no vehicle | Select the vehicle |
| `No active telematics device found for vehicle {0}` | Trip | The vehicle has no linked Telematics Device with a Ruptela object id | Sync devices from Fleet Settings |
| `Failed to sync from Ruptela: {0}` | Trip | The Ruptela call returned an error; the detail follows | Read the detail |
| `Fuel Pump is required for Internal Tank fueling` | Trip | Internal fuel request with no pump | Select the Fuel Pump |
| `No fuel item specified and Fuel Pump {0} has no default fuel item configured` | Trip | No item chosen and the pump has no default item | Set the pump's default fuel item |
| `Fuel Item is required for External Station fueling` | Trip | External fuel with no item | Select the item |
| `Rate per Liter is required for External Station fueling` | Trip | External fuel with no rate | Enter the rate |
| `Invalid status transition from {0} to {1}. Use the Start Trip or Complete Trip buttons.` | Trip | Status changed by hand to a state that is not allowed | Use the Start Trip or Complete Trip buttons |
| `Trip already has linked Fuel Entries. Remove the 'Fuel' expense row to avoid double-counting fuel costs.` | Trip | A Fuel expense row exists on a trip that has fuel entries | Delete the Fuel expense row |
| `Planned End Date cannot be before Planned Start Date` | Trip | Dates are reversed | Correct the dates |
| `Driver {0} is not active (Status: {1})` | Trip | The chosen driver is not Active | Pick an active driver |
| `Vehicle {0} is not a Trailer (Type: {1})` | Trip | The Trailer field points to a vehicle that is not a Trailer | Pick a trailer |
| `Invalid report type` | Trip reports API | An unknown report type was exported | Use trip_summary, fuel_efficiency, expenses or driver_performance |
| `Ruptela API Key is required when integration is enabled` | Fleet Settings | Integration enabled with no key | Enter the key |
| `Sync interval must be at least 5 minutes` | Fleet Settings | Sync Interval below 5 | Enter 5 or more |
| `Track history retention must be at least 1 day` | Fleet Settings | Retention below 1 | Enter 1 or more |
| `Telematics integration is not enabled` | Telematics API client | A Ruptela call is made while the integration is off | Enable it in Fleet Settings |
| `Telematics API key is not configured` | Telematics API client | A Ruptela call is made with no key | Enter the key in Fleet Settings |
