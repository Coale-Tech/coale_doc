---
title: API reference
order: 410
---

Every whitelisted method of Coale Fleet, grouped by area, with its `/api/method/...` path, parameters, return value and who may call it.

## How to call a method

Send an authenticated HTTP request to `https://<your-site>/api/method/<dotted path>` with a token or session cookie. Use `GET` for read-only methods and `POST` with a JSON body for others.

```bash
curl -s -H "Authorization: token <api_key>:<api_secret>" \
  "https://<your-site>/api/method/coale_fleet.monitoring.api.monitoring_api.get_recent_events?limit=5"

curl -s -X POST -H "Authorization: token <api_key>:<api_secret>" \
  -H "Content-Type: application/json" \
  -d '{"event_names": ["<event id>"]}' \
  "https://<your-site>/api/method/coale_fleet.telematics.doctype.telematics_event.telematics_event.bulk_acknowledge_events"
```

Frappe wraps each result in `{"message": ...}`. Methods in the Mobile API catch their own errors and return `{"success": false, "message": ..., "error": ...}` instead of an HTTP error status.

Methods that belong to a document (a method defined on a DocType class and called on one record) are called through `frappe.client.run_doc_method` with the document name; the module-level functions listed in the DocType table below are called directly.

## Who may call a method

### Role gate (guard_api)

Before every request, `guard_api` checks calls to any `coale_fleet.*` method made by a signed-in, non-Guest user. The user must hold at least one of System Manager, Fleet Manager, Fleet User, Driver, HR Manager or HR User; otherwise the call is refused with the permission error `Not permitted`. Methods listed in the site's guest methods (`mobile_login` and `check_mobile_app_version`) skip the check. The same role set decides whether the Fleet app is shown to a user. Roles are explained in [Roles and permissions](../getting-started/roles-and-permissions.md).

### Method-level checks

| Methods | Extra requirement |
|---|---|
| Ruptela sync methods (`sync_vehicles_from_ruptela`, `link_events_to_trips`, `test_connection`, `sync_drivers_from_ruptela`, `refresh_device_data` and its alias `sync_device`, `sync_trips_from_ruptela`, `sync_ecodriving_data`, `sync_geozones_from_ruptela`, `sync_fuel_events_from_ruptela`, `fleet_settings.test_ruptela_connection`) | System Manager or Fleet Manager |
| `sync_vehicle_from_ruptela`, `sync_driver_from_ruptela_api` | Write permission on the record; makes requests to Ruptela |
| Read-only telematics helpers (`get_live_position`, `get_vehicle_track`, `get_device_events`, `get_fleet_positions`, `get_driver_behavior_summary`) | `guard_api` only; they read stored data and make no Ruptela call |
| `monitoring_api.get_all_vehicle_positions` | Read permission on Telematics Device |
| `monitoring_api.update_driver_behavior_stats` | Write permission on Driver |
| `telematics_event.bulk_acknowledge_events` | Write permission on Telematics Event |
| `dashboard_api.*`, `fleet_cost_analytics.*`, `fleet_department_analytics.*` | Read permission on the DocTypes the method reads |
| Chart sources (`cost_per_km_analysis`, `driver_score_timeline`, `fuel_variance_timeline`) | Read permission on the source DocType |
| `fuel_reconciliation_api.run_reconciliation` | Write permission on Fuel Entry |
| `fuel_reconciliation_api.save_settings` | Write permission on Fleet Settings, or System Manager; otherwise `Only System Managers or Fleet Managers can modify settings` |
| `coaching_workflow.recommend_coaching` | Write permission on the behavior log |
| `fleet_settings.sync_ruptela_objects` | No role check of its own; it calls the System Manager and Fleet Manager only `sync_vehicles_from_ruptela` |

Methods that make requests to Ruptela contact the live account configured in [Fleet Settings](../getting-started/fleet-settings.md). Call them only when you intend to run an import; see [Ruptela telematics](../workflows/ruptela-telematics.md).

## Restricted lookups

`coale_fleet.api.lookups.get_list(doctype, fields, filters, order_by, limit_start, limit_page_length)` serves the SPA's pickers for Company, Warehouse, Supplier, Employee, Item and Account. It returns only the fields allowed for each DocType, at most 1000 rows. Other requests are refused with a permission error: `DocType not available: <name>` or `Field not available: <fields>`. `coale_fleet.api.defaults.get_default_currency` returns the system default currency, because fleet roles cannot read Global Defaults.

## Methods by module

Return values are abbreviated; the shape of each result is described on the report and workflow pages linked from [SPA and API reports](../reports/spa-and-api-reports.md) and [Ruptela telematics](../workflows/ruptela-telematics.md).

### Defaults

Module `coale_fleet.api.defaults`. Call `/api/method/coale_fleet.api.defaults.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_default_currency` | none | `frappe.db.get_default('currency')` |

### Restricted lookups

Module `coale_fleet.api.lookups`. Call `/api/method/coale_fleet.api.lookups.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_list` | `doctype, fields=None, filters=None, order_by=None, limit_start=0, limit_page_length=100` | `frappe.get_all(doctype, fields=fields, filters=filters, orde` |

### Alerts

Module `coale_fleet.fleet_management.api.alerts_api`. Call `/api/method/coale_fleet.fleet_management.api.alerts_api.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `create_alert` | `alert_type, severity, message, trip=None, vehicle=None, driver=None, **kwargs` | `{success,alert_name} \| {success,error}` |
| `get_active_alerts` | `limit=50, alert_type=None, severity=None, vehicle=None` | `alerts` |
| `acknowledge_alert` | `alert_name` | `{success} \| {success,error}` |
| `resolve_alert` | `alert_name, resolution_notes=None` | `{success} \| {success,error}` |

### Badge Engine

Module `coale_fleet.fleet_management.api.badge_engine`. Call `/api/method/coale_fleet.fleet_management.api.badge_engine.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_driver_badges` | `driver_name` | `badges` |

### Coaching Workflow

Module `coale_fleet.fleet_management.api.coaching_workflow`. Call `/api/method/coale_fleet.fleet_management.api.coaching_workflow.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `recommend_coaching` | `driver_name, period_log_name` | `recommendations` |
| `create_coaching_from_performance_review` | `review_name` | `{success,session} \| {success,message}` |

### Dashboard

Module `coale_fleet.fleet_management.api.dashboard_api`. Call `/api/method/coale_fleet.fleet_management.api.dashboard_api.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_dashboard_data` | none | `data` |
| `get_avg_cost_per_km` | `filters=None` | `{value,fieldtype,route_options,route}` |

### Driver Behavior Analytics

Module `coale_fleet.fleet_management.api.driver_behavior_analytics`. Call `/api/method/coale_fleet.fleet_management.api.driver_behavior_analytics.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `generate_driver_behavior_logs` | `period_type='Daily', target_date=None` | `{created,skipped,errors,created_logs,skipped_drivers,error_details,target_date,period_type}` |
| `get_driver_behavior_trend` | `driver_name, period_type='Monthly', months=12` | `{trend_data,summary}` |
| `get_fleet_behavior_leaderboard` | `period_type='Monthly', limit=10` | `{top_performers,needs_improvement,period_date,total_drivers} \| {top_performers,needs_improvement,period_date}` |
| `get_driver_behavior_summary` | `driver_name, period_type='Monthly', periods=6` | `{driver,period_type,periods_analyzed,average_score,best_score,worst_score,total_distance,total_trips,total_fu...` |
| `get_fleet_average_score` | `period_type, date` | `result[0].avg_score if result else None` |
| `get_fleet_comparison_chart_data` | `period_type='Monthly', months=6` | `chart_data` |

### Driver Behavior Charts

Module `coale_fleet.fleet_management.api.driver_behavior_charts`. Call `/api/method/coale_fleet.fleet_management.api.driver_behavior_charts.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_event_type_distribution_chart_data` | `period_type='Monthly', months=1` | `{labels,values}` |
| `get_behavior_grade_distribution_chart_data` | `period_type='Monthly', months=1` | `{labels,values}` |
| `get_dashboard_summary` | none | `{total_drivers,avg_fleet_score,critical_alerts,active_coaching}` |

### Driver Performance Reports

Module `coale_fleet.fleet_management.api.driver_performance_reports`. Call `/api/method/coale_fleet.fleet_management.api.driver_performance_reports.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `generate_monthly_driver_performance_report` | `month=None` | `{generated,reviews}` |

### Cost analytics

Module `coale_fleet.fleet_management.api.fleet_cost_analytics`. Call `/api/method/coale_fleet.fleet_management.api.fleet_cost_analytics.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_fleet_running_cost_report` | `start_date, end_date, group_by='vehicle'` | `{period,fleet_totals,vehicle_costs,summary}` |
| `get_cost_trends` | `vehicle, months=12` | `list(reversed(trends))` |

### Department analytics

Module `coale_fleet.fleet_management.api.fleet_department_analytics`. Call `/api/method/coale_fleet.fleet_management.api.fleet_department_analytics.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_department_cost_summary` | `department=None, start_date=None, end_date=None` | `{departments,period}` |

### Fuel reconciliation and settings

Module `coale_fleet.fleet_management.api.fuel_reconciliation_api`. Call `/api/method/coale_fleet.fleet_management.api.fuel_reconciliation_api.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_google_maps_api_key` | none | `frappe.conf.get('google_maps_api_key') or ''` |
| `get_settings` | none | `{google_maps_api_key,app_name,default_language,dark_mode_default,timezone,date_format,time_format,default_dis...` |
| `save_settings` | `settings` | `{message}` |
| `run_reconciliation` | `period='month'` | `{success,message,updated,errors,period,date_range}` |

### Mobile API

Module `coale_fleet.fleet_management.api.mobile_api`. Call `/api/method/coale_fleet.fleet_management.api.mobile_api.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `mobile_login` | `username, password` | `{success,message,error} \| {success,message,data,session_id} \| {success,message,error,attempts_remaining}` |
| `mobile_logout` | none | `{success,message} \| {success,message,error}` |
| `sync_master_data` | `last_sync=None` | `{success,data,permissions} \| {success,message,error}` |
| `sync_trips` | `last_sync=None, limit=50, offset=0` | `{success,data,pagination,sync_timestamp} \| {success,message,error} \| {success,message}` |
| `sync_telematics_data` | `last_sync=None, limit=100` | `{success,events,devices,sync_timestamp} \| {success,message,error}` |
| `create_trip_mobile` | `trip_data` | `{success,message,trip_id,trip_name} \| {success,message} \| {success,message,error}` |
| `update_trip_status_mobile` | `trip_id, status, location_data=None` | `{success,message,trip_id} \| {success,message} \| {success,message,error}` |
| `upload_trip_attachment_mobile` | `trip_id, attachment_data, filename` | `{success,message,file_url,file_name} \| {success,message} \| {success,message,error}` |
| `get_mobile_dashboard` | none | `{success,data} \| {success,message,error}` |
| `log_mobile_sync_event` | `event_type, event_data=None, device_info=None` | `{success} \| {success,error}` |
| `check_mobile_app_version` | `current_version, platform='unknown'` | `{success,compatible,update_available,update_required,latest_version,min_version,force_update,release_notes} \...` |

### Trip Reports screen

Module `coale_fleet.fleet_management.api.trip_reports`. Call `/api/method/coale_fleet.fleet_management.api.trip_reports.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_trip_report` | `date_range='last_30_days', vehicle='', driver=''` | `{totalTrips,totalDistance,totalFuel,avgFuelEfficiency,trips,expenseLabels,expenseData,fuelEfficiencyLabels,fu...` |
| `get_driver_performance_report` | `date_range='last_30_days', driver=''` | `{drivers,stats}` |
| `get_vehicle_utilization_report` | `date_range='last_30_days', vehicle=''` | `{vehicles,stats,total_period_days}` |
| `get_cost_analysis_report` | `date_range='last_30_days', vehicle='', driver=''` | `{total_distance,total_fuel_cost,total_expenses,total_cost,cost_per_km,fuel_cost_per_km,expense_cost_per_km,fu...` |
| `get_operational_efficiency_report` | `date_range='last_30_days'` | `{total_trips,completed_trips,completion_rate,on_time_trips,on_time_rate,avg_trip_duration,efficiency_trends,t...` |

### Route management reports

Module `coale_fleet.route_management.trip_reports`. Call `/api/method/coale_fleet.route_management.trip_reports.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_trip_summary_report` | `from_date, to_date, vehicle=None, driver=None, route=None` | `{filters,summary,trips}` |
| `get_fuel_efficiency_report` | `from_date, to_date, group_by='vehicle'` | `{filters,fleet_average_efficiency,groups,variance_summary,total_trips_analyzed}` |
| `get_expense_report` | `from_date, to_date, group_by='trip'` | `{filters,total_expenses,groups,total_items}` |
| `get_driver_performance_report` | `from_date, to_date, driver=None` | `{filters,drivers,total_drivers}` |
| `export_report` | `report_type, from_date, to_date, format='xlsx'` | `{report_type,data,export_format,message}` |

### Cost Per Km Analysis

Module `coale_fleet.fleet_management.dashboard_chart_source.cost_per_km_analysis.cost_per_km_analysis`. Call `/api/method/coale_fleet.fleet_management.dashboard_chart_source.cost_per_km_analysis.cost_per_km_analysis.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get` | `chart_name=None, chart=None, no_cache=None, filters=None, from_date=None, to_date=None, timespan=None, time_interval=None, heatmap_year=None` | `{labels,datasets,type}` |

### Driver Score Timeline

Module `coale_fleet.fleet_management.dashboard_chart_source.driver_score_timeline.driver_score_timeline`. Call `/api/method/coale_fleet.fleet_management.dashboard_chart_source.driver_score_timeline.driver_score_timeline.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get` | `chart_name=None, chart=None, no_cache=None, filters=None, from_date=None, to_date=None, timespan=None, time_interval=None, heatmap_year=None` | `{labels,datasets,type}` |

### Fuel Variance Timeline

Module `coale_fleet.fleet_management.dashboard_chart_source.fuel_variance_timeline.fuel_variance_timeline`. Call `/api/method/coale_fleet.fleet_management.dashboard_chart_source.fuel_variance_timeline.fuel_variance_timeline.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get` | `chart_name=None, chart=None, no_cache=None, filters=None, from_date=None, to_date=None, timespan=None, time_interval=None, heatmap_year=None` | `{labels,datasets,type}` |

### Monitoring

Module `coale_fleet.monitoring.api.monitoring_api`. Call `/api/method/coale_fleet.monitoring.api.monitoring_api.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `get_fleet_overview` | none | `{vehicles,stats,recent_events}` |
| `get_all_vehicle_positions` | none | `vehicles` |
| `get_recent_events` | `limit=20` | `events` |
| `get_vehicle_details` | `vehicle_name` | `{vehicle,telemetry,recent_events,current_trip}` |
| `get_driver_summary` | `driver_name=None` | `drivers \| drivers[0]` |
| `get_fuel_pump_status` | none | `pumps` |
| `get_trip_summary` | `status=None, from_date=None, to_date=None` | `{trips,summary}` |
| `refresh_vehicle_data` | `vehicle_name` | `result \| {success,message}` |
| `update_driver_behavior_stats` | none | `{success,message}` |
| `get_geofence_alerts` | none | `events` |
| `get_fuel_alerts` | none | `sorted(alerts, key=lambda x: x['time'], reverse=True)` |

### Ruptela telematics

Module `coale_fleet.telematics.api.ruptela_api`. Call `/api/method/coale_fleet.telematics.api.ruptela_api.<method>`.

| Method | Parameters | Returns |
|---|---|---|
| `sync_vehicles_from_ruptela` | none | `{success,message,created,updated,drivers_updated,errors} \| {success,message}` |
| `link_events_to_trips` | none | `{success,message}` |
| `test_connection` | `api_url=None, api_key=None, account_id=None` | `{success,message} \| {success,message,objects_count}` |
| `sync_drivers_from_ruptela` | none | `{success,message,created,updated,skipped,errors} \| {success,message} \| sync_drivers_from_objects()` |
| `get_live_position` | `device_name` | `{device,vehicle,location,speed,fuel_level,ignition,heading,odometer,engine_hours,driver,driver_score,last_syn...` |
| `get_vehicle_track` | `device_name, from_time, to_time` | `{device,vehicle,from_time,to_time,track,geojson,total_points}` |
| `get_device_events` | `device_name, from_time=None, to_time=None, event_type=None, severity=None` | `{device,events,total}` |
| `get_fleet_positions` | none | `{devices,total}` |
| `refresh_device_data` | `device_name` | `{success,message}` |
| `sync_device` | `device_name` | `refresh_device_data(device_name)` |
| `get_driver_behavior_summary` | `driver=None, vehicle=None, from_date=None, to_date=None` | `{speeding_events,harsh_braking_events,harsh_acceleration_events,harsh_cornering_events,idling_events,fuel_dra...` |
| `sync_trips_from_ruptela` | `device_name=None, from_date=None, to_date=None` | `{success,message,created,updated,errors} \| {success,message}` |
| `sync_ecodriving_data` | `driver_name=None` | `{success,message,updated,errors} \| {success,message}` |
| `sync_geozones_from_ruptela` | none | `{success,message,created,updated,errors} \| {success,message}` |
| `sync_fuel_events_from_ruptela` | `from_date=None, to_date=None` | `{success,message,created,errors} \| {success,message}` |
| `sync_vehicle_from_ruptela` | `vehicle_name` | `{success,message,data} \| {success,message}` |
| `sync_driver_from_ruptela_api` | `driver_name` | `{success,message,data} \| {success,message}` |


## DocType methods

These functions are defined in the DocType's module (for example `coale_fleet.fleet_maintainance.doctype.fleet_work_order.fleet_work_order.start_work`). Method names that take `self` run on a document and are called through `run_doc_method`. Behaviour is described on the matching reference page.

| DocType | Methods |
|---|---|
| Fleet Work Order | `get_item_rate`, `start_work`, `complete_work` |
| Truck And Trailer Inspection | `get_inspection_template_for_vehicle`, `populate_inspection_items`, `start_inspection`, `complete_inspection` |
| Daily Fuel Reconciliation | `get_pumps_for_tank`, `get_previous_reconciliation` |
| Driver | `get_available_drivers`, `update_performance_stats` |
| Driver Badge | `award_badge_to_driver` |
| Fleet Accident Report | `create_damage_assessment` |
| Fleet Alert | `acknowledge_alert`, `resolve_alert` |
| Fleet Cost Center | `test_allocation` |
| Fleet Damage Assessment | `create_insurance_claim` |
| Fuel Entry | `get_valuation_rate`, `get_fuel_item_details`, `get_fuel_balance` |
| Tank Calibration Chart | `get_active_chart_for_warehouse`, `calculate_volume_from_dip` |
| Trip Breakdown | `get_available_vehicles_for_reassignment`, `create_breakdown_from_trip`, `create_resumption_trip`, `create_work_order` |
| Tyre Inspection | `get_vehicle_tyres_for_inspection`, `fetch_vehicle_tyres` |
| Tyre Retread | `get_tyres_in_retread`, `get_overdue_retreads` |
| Vehicle Cost Summary | `generate_cost_summary` |
| Trip | `start_trip`, `complete_trip`, `add_trip_expense`, `issue_fuel_for_trip`, `get_active_trips`, `get_vehicle_odometer_info`, `get_trip_summary` |
| Fleet Settings | `test_ruptela_connection`, `sync_ruptela_objects` |
| Telematics Event | `acknowledge_event`, `bulk_acknowledge_events`, `get_unacknowledged_events` |

## See also

- [SPA and API reports](../reports/spa-and-api-reports.md)
- [Mobile app and offline sync](../workflows/mobile-offline-sync.md)
- [Scheduled jobs](scheduled-jobs.md)
- [Hooks and configuration](../developer/hooks-and-configuration.md)
- [Error messages](error-messages.md)
