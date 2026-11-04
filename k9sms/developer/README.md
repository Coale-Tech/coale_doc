---
title: Developer guide
order: 70
---

Technical reference for extending K9 Management System (`k9sms`), a Frappe app that requires `frappe`, `erpnext` and `hrms`.

- [Architecture](./architecture.md) - module layout, data model, data flow.
- [Hooks and configuration](./hooks-and-configuration.md) - `hooks.py`, document events, constants, fixtures, patches.
- [API reference](./api-reference.md) - every whitelisted method with its signature.
- [Frontend](./frontend.md) - the Vue 3 single-page app served at `/k9sms`.
- [Extending](./extending.md) - the deployment readiness guard, handler capacity, court pack, stock integration, adding fields and reports.

Source root: `apps/k9sms/k9sms/`. Documentation of each DocType is in [Reference](../reference/README.md).
