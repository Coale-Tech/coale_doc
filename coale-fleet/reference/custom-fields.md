---
title: Custom Fields
order: 42
---

Coale Fleet extends ten ERPNext, HRMS and Frappe standard DocTypes with custom fields. The fields are shipped as fixtures, so they are created when the site is migrated and removed again when the app is uninstalled. They carry the fleet data that links Vehicle, Asset, Employee, Warehouse and the stock and purchasing documents to the Coale Fleet records.

## Summary

| DocType | Role in Coale Fleet |
|---|---|
| Vehicle | Main fleet record. Holds vehicle type, tyre configuration, cost totals, telematics identifiers and the linked fuel tank warehouse |
| Asset | Financial asset behind a vehicle, kept in step with the Vehicle by the app |
| Asset Maintenance | Maintenance plan, kept in step with preventive maintenance in Coale Fleet |
| Asset Maintenance Log | Maintenance history |
| Vehicle Log | ERPNext odometer and service log, written by trips |
| Employee | Driver details used by the Driver DocType |
| Warehouse | Marks fuel storage warehouses, fuel type, tank calibration chart and variance override |
| Stock Entry | Links fuel issues and receipts to trips, vehicles and fuel entries |
| Purchase Order | Links fuel and fleet purchases to vehicles |
| Purchase Invoice | Links fuel and fleet invoices to vehicles |

## Vehicle fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Status | `status` | Select |  | Options: `Active`, `In Service`, `Under Maintenance`, `Out of Service`. Default `Active`. |
| **Vehicle Classification** | `vehicle_classification_section` | Section Break | | Layout. |
| Vehicle Type | `vehicle_type` | Select | Yes | Options: `Truck`, `Trailer`, `Light Vehicle`, `Bus`, `Motorcycle`. Default `Truck`. |
| Default Trailer | `default_trailer` | Link |  | Links to Vehicle. Shown when `eval:doc.vehicle_type=='Truck'`. |
| Trailer Plate | `default_trailer_plate` | Data |  | Read-only. Fetched from `default_trailer.license_plate`. Shown when `eval:doc.vehicle_type=='Truck'`. |
| **Asset Information** | `asset_section` | Section Break | | Layout. |
| Linked Asset | `asset` | Link |  | Link to ERPNext Asset for depreciation, valuation & maintenance Links to Asset. |
| Asset Name | `asset_name` | Data |  | Read-only. Fetched from `asset.asset_name`. |
| Asset Status | `asset_status` | Data |  | Read-only. Fetched from `asset.status`. |
| Purchase Amount | `gross_purchase_amount` | Currency |  | Read-only. Fetched from `asset.gross_purchase_amount`. |
| Current Value (After Depreciation) | `asset_value` | Currency |  | Read-only. Fetched from `asset.value_after_depreciation`. |
| **Telematics Integration** | `telematics_section` | Section Break | | Layout. |
| Telematics Device | `telematics_device` | Link |  | Links to [Telematics Device](telematics-device.md). |
| Device IMEI | `device_imei` | Data |  | Read-only. Fetched from `telematics_device.device_imei`. |
| Last Known Location | `last_known_location` | Geolocation |  | Read-only. |
| Last Location Update | `last_location_update` | Datetime |  | Read-only. |
| **Live Telematics Data** | `telematics_live_section` | Section Break | | Layout. |
| Current Speed (Km/h) | `last_speed` | Float |  | Read-only. |
| Ignition | `ignition_status` | Select |  | Options: (blank), `On`, `Off`, `Unknown`. Read-only. |
| Heading (deg) | `last_heading` | Float |  | Read-only. |
| Fuel Level (L) | `last_fuel_level` | Float |  | Read-only. |
| Odometer (Km) | `total_odometer` | Float |  | Read-only. |
| Engine Hours | `total_engine_hours` | Float |  | Read-only. |
| Current Driver | `current_driver` | Link |  | Currently driving (from telematics) Links to [Driver](driver.md). Read-only. |
| **Ruptela Data** | `ruptela_data_tab` | Tab Break | | Layout. |
| **Ruptela Object Information** | `ruptela_object_section` | Section Break | | Layout. |
| Sync from Ruptela | `sync_ruptela_btn` | Button |  | Fetch and update all Ruptela data fields for this vehicle |
| Object ID | `ruptela_object_id` | Data |  | Unique object identifier in Ruptela system Read-only. |
| Object Name | `ruptela_object_name` | Data |  | Read-only. |
| Device IMEI | `ruptela_imei` | Data |  | Read-only. |
| Last Data Time | `ruptela_last_data_time` | Datetime |  | Last time data was received from device Read-only. |
| Last Online Time | `ruptela_last_online_time` | Datetime |  | Last time device was online Read-only. |
| **Vehicle Parameters** | `ruptela_vehicle_params_section` | Section Break | | Layout. |
| Make | `ruptela_make` | Data |  | Read-only. |
| Model | `ruptela_model` | Data |  | Read-only. |
| VIN/Chassis Number | `ruptela_vin` | Data |  | Read-only. |
| Plate Number | `ruptela_plate_number` | Data |  | Read-only. |
| Fuel Type | `ruptela_fuel_type` | Data |  | Read-only. |
| Fuel Tank Capacity (L) | `ruptela_fuel_tank_capacity` | Float |  | Read-only. |
| Average Fuel Consumption | `ruptela_avg_fuel_consumption` | Float |  | Read-only. |
| **Last Coordinate Data** | `ruptela_coordinate_section` | Section Break | | Layout. |
| Latitude | `ruptela_latitude` | Float |  | Read-only. |
| Longitude | `ruptela_longitude` | Float |  | Read-only. |
| Altitude (m) | `ruptela_altitude` | Float |  | Read-only. |
| Coordinate Timestamp | `ruptela_coordinate_datetime` | Datetime |  | Read-only. |
| Speed (km/h) | `ruptela_speed` | Float |  | Read-only. |
| Direction (degrees) | `ruptela_direction` | Float |  | Read-only. |
| Satellites Count | `ruptela_satellites` | Int |  | Read-only. |
| HDOP | `ruptela_hdop` | Float |  | Horizontal Dilution of Precision Read-only. |
| **Device Status** | `ruptela_device_status_section` | Section Break | | Layout. |
| Ignition Status | `ruptela_ignition_status` | Select |  | Options: (blank), `ON`, `OFF`. Read-only. |
| Fuel Level (%) | `ruptela_last_fuel_level` | Float |  | Read-only. |
| Total Odometer (km) | `ruptela_total_odometer` | Float |  | Read-only. |
| Total Engine Hours | `ruptela_total_engine_hours` | Float |  | Read-only. |
| Battery Voltage (V) | `ruptela_battery_voltage` | Float |  | Read-only. |
| External Voltage (V) | `ruptela_external_voltage` | Float |  | Read-only. |
| **Driver Assignment** | `ruptela_driver_section` | Section Break | | Layout. |
| Driver ID | `ruptela_driver_id` | Data |  | Read-only. |
| Driver Name | `ruptela_driver_name` | Data |  | Read-only. |
| Assigned Driver ID | `ruptela_assigned_driver_id` | Data |  | Read-only. |
| Assigned Driver Name | `ruptela_assigned_driver_name` | Data |  | Read-only. |
| **Sync Information** | `ruptela_sync_info_section` | Section Break | | Layout. |
| Last Sync Timestamp | `last_telematics_sync` | Datetime |  | Read-only. |
| Sync Status | `telematics_sync_status` | Select |  | Options: (blank), `Active`, `Inactive`, `Error`. Read-only. |
| **Fleet Status** | `fleet_section` | Section Break | | Layout. |
| Availability | `availability_status` | Select |  | Options: `Available`, `On Trip`, `Reserved`, `In Maintenance`, `Unavailable`. Default `Available`. |
| Current Trip | `current_trip` | Link |  | Links to [Trip](trip.md). Read-only. |
| Current Trailer | `current_trailer` | Link |  | Links to Vehicle. Read-only. Shown when `eval:doc.vehicle_type=='Truck'`. |
| Paired Truck | `paired_truck` | Link |  | Links to Vehicle. Read-only. Shown when `eval:doc.vehicle_type=='Trailer'`. |
| Primary Driver | `primary_driver` | Link |  | Links to [Driver](driver.md). |
| Secondary Driver | `secondary_driver` | Link |  | Links to [Driver](driver.md). |
| Fleet Department | `fleet_department` | Link |  | Which fleet department operates this vehicle Links to Department. |
| Operating Region | `operating_region` | Link |  | Region/area of operation Links to [Fleet Region](fleet-region.md). |
| Fleet Type | `fleet_type` | Select |  | Options: `National`, `Local`. |
| Is Available | `is_available` | Check |  | Computed: unchecked when vehicle is on active trip or in maintenance Default `1`. Read-only. |
| **Cost Analytics** | `vehicle_analytics_section` | Section Break | | Layout. |
| Total Trip Cost | `total_trip_cost` | Currency |  | Read-only. |
| Total Distance (KM) | `total_distance_travelled` | Float |  | Read-only. |
| Avg Cost Per KM | `avg_cost_per_km` | Currency |  | Read-only. |
| Total Maintenance Cost | `total_maintenance_cost` | Currency |  | Read-only. |
| Total Accident Cost | `total_accident_cost` | Currency |  | Read-only. |
| **Maintenance Schedule** | `maintenance_section` | Section Break | | Layout. |
| Asset Maintenance Schedule | `asset_maintenance` | Link |  | Link to Asset Maintenance for scheduled maintenance Links to Asset Maintenance. |
| Next Service Due | `next_service_date` | Date |  |  |
| Next Service (Km) | `next_service_odometer` | Float |  |  |
| Last Service Date | `last_service_date` | Date |  |  |
| **Tyre Management** | `tyre_section` | Section Break | | Layout. |
| Tyre Configuration | `vehicle_tyre_config` | Link |  | Defines tyre positions for this vehicle type Links to [Vehicle Tyre Configuration](vehicle-tyre-configuration.md). |
| Total Tyre Positions | `total_tyre_positions` | Int |  | Read-only. Fetched from `vehicle_tyre_config.total_positions`. |
| Rotation Interval (Km) | `tyre_rotation_interval_km` | Float |  | Recommended km between tyre rotations Default `10000`. |
| Next Rotation (Km) | `next_tyre_rotation_km` | Float |  | Odometer reading for next tyre rotation |
| **Fuel Stock Management** | `fuel_stock_section` | Section Break | | Layout. |
| Fuel Item | `custom_fuel_item` | Link |  | Specific fuel item code for this vehicle (e.g., Diesel, Petrol) Links to Item. |
| Fuel Tank Warehouse | `fuel_tank_warehouse` | Link |  | Virtual warehouse representing this vehicle's fuel tank Links to Warehouse. Read-only. |
| **Fleet Documents** | `fleet_documents_section` | Section Break | | Layout. |
| Fleet Documents | `fleet_documents` | Table |  |  |
| **Cost Tracking** | `cost_tracking_section` | Section Break | | Layout. |
| Insurance Premium (Annual) | `insurance_premium` | Currency |  | Annual insurance premium amount |
| Road Tax (Annual) | `road_tax` | Currency |  | Annual road tax amount |
| Registration Fee (Annual) | `registration_fee` | Currency |  | Annual vehicle registration fee |
| Depreciation Rate | `depreciation_rate` | Percent |  | Annual depreciation rate percentage Default `0`. |
| Benchmark Cost Per KM | `benchmark_cost_per_km` | Currency |  | Target cost per kilometer for this vehicle Default `0`. |
| Annual Inspection Cost | `annual_inspection_cost` | Currency |  | Cost of annual vehicle inspection |
| **Alert Settings** | `cost_variance_threshold_section` | Section Break | | Layout. |
| Cost Variance Threshold % | `cost_variance_threshold_percent` | Float |  | Alert threshold for cost variance percentage Default `20`. |

## Asset fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Vehicle Information** | `vehicle_section` | Section Break | | Layout. |
| Is Vehicle Asset | `is_vehicle` | Check |  | Check if this asset is a vehicle |
| Linked Vehicle | `vehicle` | Link |  | Links to Vehicle. Shown when `eval:doc.is_vehicle`. |
| Registration Number | `vehicle_registration` | Data |  | Read-only. Fetched from `vehicle.license_plate`. Shown when `eval:doc.is_vehicle`. |
| Current Odometer | `vehicle_odometer` | Float |  | Read-only. Fetched from `vehicle.last_odometer`. Shown when `eval:doc.is_vehicle`. |

## Asset Maintenance fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Fleet Management** | `fleet_section` | Section Break | | Layout. |
| Vehicle | `vehicle` | Link |  | Linked Vehicle (auto-set from Asset) Links to Vehicle. |
| Schedule by Odometer | `schedule_by_odometer` | Check |  |  |
| Odometer Interval (Km) | `odometer_interval` | Float |  | Shown when `eval:doc.schedule_by_odometer`. |
| Next Due Odometer (Km) | `next_due_odometer` | Float |  | Shown when `eval:doc.schedule_by_odometer`. |

## Asset Maintenance Log fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Fleet Management** | `fleet_section` | Section Break | | Layout. |
| Fleet Work Order | `fleet_work_order` | Link |  | Links to [Fleet Work Order](fleet-work-order.md). |
| Odometer at Service (Km) | `odometer_reading` | Float |  |  |

## Vehicle Log fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Trip | `trip` | Link |  | Links to [Trip](trip.md). |
| Driver | `driver` | Link |  | Links to [Driver](driver.md). |
| **Telematics Data** | `telematics_section` | Section Break | | Layout. |
| Telematics Fuel Level (L) | `telematics_fuel_level` | Float |  | Read-only. |
| Fuel Variance (L) | `fuel_variance` | Float |  | Difference between manual entry and telematics Read-only. |
| Start Location | `location_start` | Geolocation |  |  |
| End Location | `location_end` | Geolocation |  |  |

## Employee fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Driver Information** | `driver_section` | Section Break | | Layout. |
| Is Driver | `is_driver` | Check |  |  |
| Driver Record | `driver_record` | Link |  | Links to [Driver](driver.md). Shown when `eval:doc.is_driver`. |
| License Number | `license_number` | Data |  | Shown when `eval:doc.is_driver`. |
| License Expiry | `license_expiry` | Date |  | Shown when `eval:doc.is_driver`. |

## Warehouse fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Fuel Storage Configuration** | `fuel_storage_section` | Section Break | | Layout. |
| Is Fuel Storage Tank | `is_fuel_storage` | Check |  | Enable to use this warehouse as a fuel tank |
| Is Fuel Pump | `is_fuel_pump` | Check |  | Enable if this warehouse is a fuel pump/dispenser for trip fueling |
| Fuel Type | `fuel_type` | Select |  | Options: (blank), `Diesel`, `Petrol`, `LPG`. Shown when `eval:doc.is_fuel_storage \|\| doc.is_fuel_pump`. |
| Tank Capacity (Liters) | `tank_capacity_liters` | Float |  | Shown when `eval:doc.is_fuel_storage`. |
| Minimum Level (Liters) | `minimum_fuel_level` | Float |  | Alert when fuel falls below this level Shown when `eval:doc.is_fuel_storage`. |
| Linked Fuel Pump | `fuel_pump` | Link |  | Links to [Fuel Pump](fuel-pump.md). Shown when `eval:doc.is_fuel_storage`. |
| Calibration Chart | `calibration_chart` | Link |  | Active dip-to-volume calibration chart for this tank Links to [Tank Calibration Chart](tank-calibration-chart.md). Shown when `eval:doc.is_fuel_storage`. |
| Variance Threshold Override (%) | `variance_threshold_override` | Float |  | Leave blank to use Fleet Settings default Shown when `eval:doc.is_fuel_storage`. |
| Last Reconciliation Date | `last_reconciliation_date` | Date |  | Read-only. Shown when `eval:doc.is_fuel_storage`. |

## Stock Entry fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Fleet Management** | `fleet_section` | Section Break | | Layout. |
| Vehicle | `vehicle` | Link |  | Links to Vehicle. |
| Trip | `trip` | Link |  | Links to [Trip](trip.md). |
| Fleet Work Order | `fleet_work_order` | Link |  | Links to [Fleet Work Order](fleet-work-order.md). |
| Fuel Entry | `fuel_entry` | Link |  | Links to [Fuel Entry](fuel-entry.md). |
| Tyre Movement | `tyre_movement` | Link |  | Links to [Tyre Movement](tyre-movement.md). |

## Purchase Order fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Fleet Management** | `fleet_section` | Section Break | | Layout. |
| Vehicle | `vehicle` | Link |  | Links to Vehicle. |
| Fleet Work Order | `fleet_work_order` | Link |  | Links to [Fleet Work Order](fleet-work-order.md). |

## Purchase Invoice fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Fleet Management** | `fleet_section` | Section Break | | Layout. |
| Vehicle | `vehicle` | Link |  | Links to Vehicle. |
| Fuel Entry | `fuel_entry` | Link |  | Links to [Fuel Entry](fuel-entry.md). |
| Fleet Expense Category | `fleet_expense_category` | Select |  | Options: (blank), `Garage Facility`, `Utilities`, `Equipment`, `Tools`, `Administrative`, `IT Software`, `Other`. |
| Fleet Department | `fleet_department` | Link |  | Links to Department. |
| **Fleet Management** | `fleet_section` | Section Break | | Layout. |
| Vehicle | `vehicle` | Link |  | Links to Vehicle. |
| Fuel Entry | `fuel_entry` | Link |  | Links to [Fuel Entry](fuel-entry.md). |
| Add Multiple Items | `custom_add_multiple_items` | Button |  |  |
| **ETR Data** | `etr_data` | Tab Break | | Layout. |
| ETR Invoice Number | `etr_invoice_number` | Data |  |  |
| Is Filed | `is_filed` | Check |  | Read-only. |

The Purchase Invoice export also carries a few site-level fields that are not part of the fleet data model (the ETR section and the Add Multiple Items button).

## Required field on Vehicle

**Vehicle Type** is mandatory (Truck, Trailer, Light Vehicle, Bus, Motorcycle). Existing Vehicle records created before the app was installed need a type before they can be saved again. Business rules tied to the type:

| Rule | Message |
|---|---|
| Only a Truck may have a Default Trailer | `Only Trucks can have a default trailer assigned` |
| The Default Trailer must be of type Trailer | `Default trailer must be a vehicle with type 'Trailer'. {0} is a {1}` |
| Trailers have no fuel tank | No fuel tank warehouse is created for a Trailer |

## Property setters

Property Setters in the Fleet Management, Route Management, Telematics and Coale Fleet modules are also exported with the app and adjust standard field properties (labels, options and visibility) on the DocTypes above.

## Related

- [Vehicles and Assets](../workflows/vehicles-and-assets.md)
- [Installation](../getting-started/installation.md)
