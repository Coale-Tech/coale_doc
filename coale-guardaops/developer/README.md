---
title: Developer
order: 70
---

For engineers who extend, integrate with or maintain Coale GuardaOps. Everything here was read from the app source (`apps/coale_guardaops`); behaviour not confirmed in code is marked as unverified on the page concerned.

| Page | What it covers |
|---|---|
| [Architecture and data flow](architecture.md) | Components, how a check-in, an SOS and a roster publication move through the system, module layout. |
| [Hooks explained](hooks.md) | Every entry in `hooks.py`: fixtures, scheduler, document events, install, website routes. |
| [Web frontend](web-frontend.md) | The Vue 3 SPA at `/guardaops`: structure, all routes and screens, which are in the built bundle on the sandbox, adding a screen. |
| [Mobile app](mobile-app.md) | The Android project: modules, offline queue, face verification, what is and is not connected. |
| [API reference (developer)](api-reference.md) | Calling conventions, authentication, the caller matrix and realtime events. Per-method detail is in [Administration: API reference](../administration/api-reference.md). |
| [Extending and testing](extending.md) | Where each kind of change goes, adding permission checks, existing tests and how to run them. |

## Orientation in one paragraph

One Frappe app serves Desk (24 DocTypes, 7 script reports, a workspace), a Vue web app, and an Android app. Clients talk to whitelisted methods in `coale_guardaops/api/`, which mostly bypass DocType permissions and resolve the caller through `Employee.user_id`. Business rules live in DocType controllers (hours, replacement flag, geofence, severity, standby assignment) and in seven scheduler jobs. Read the known defects in [Troubleshooting](../administration/troubleshooting.md#known-issues) before building on the billing, kit-provisioning, roster-publish or enrollment paths.

## Related

- [Administration](../administration/README.md), [Reports](../reports/README.md), [DocType reference](../reference/README.md)
