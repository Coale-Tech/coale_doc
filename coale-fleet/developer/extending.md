---
title: Extending
order: 75
---

Supported ways to add to Coale Fleet from your own app without editing it.

## Add fields

Add Custom Fields to a Coale Fleet DocType from your own app's fixtures or Customize Form. Keep your fields in your own module so that uninstalling Coale Fleet (which removes only its own Custom Fields) does not touch them. The fields Coale Fleet itself adds to ERPNext are in [Custom Fields](../reference/custom-fields.md).

## React to events

Register your own handler in your app's `hooks.py`:

```python
doc_events = {
    "Trip": {"on_update_after_submit": "my_app.fleet.on_trip_change"},
    "Fuel Entry": {"on_submit": "my_app.fleet.on_fuel_entry"},
}
```

Frappe runs every app's handler for the same event, so these do not replace Coale Fleet's own logic. Trip completion is performed by the whitelisted method `complete_trip` and therefore changes fields with `db_set`; use the realtime events `trip_started`, `trip_completed` and `fleet_alert` (see [Trip to Accounting](trip-to-accounting.md)) or the Journal Entry and Fleet Alert records that completion creates as your integration points.

## Add scheduled work

Declare the job in your app's `hooks.py` under `scheduler_events`. Read thresholds with the cached accessor `coale_fleet.utils.fleet_config.get_fleet_settings_cached()` and write failures to Error Log.

## Add an API method

Whitelist a function in your app and keep the fleet permission model:

```python
import frappe
from coale_fleet.api.permission import FLEET_ROLES

@frappe.whitelist()
def my_report():
    frappe.only_for(list(FLEET_ROLES))
    ...
```

The `before_request` guard only covers method paths that start with `coale_fleet.`, so a method in your own app must check roles itself, as above.

## Add a trip expense category

Create a **Trip Expense Type** with an expense account. Completing a trip posts to that account; no code is needed.

## Add a report

Create a Script Report in your module with reference DocType from Coale Fleet and add roles that match the DocType permissions; see [Reports](../reports/README.md).

## Telematics vendors

The Ruptela client is isolated in `telematics/utils/api_client.py` and `telematics/api/ruptela_api.py`. Another vendor needs its own sync job that writes Telematics Device, Telematics Event and Telematics Track Point records; the rest of the app reads only those DocTypes.
