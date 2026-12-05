---
title: Extending Hoteli
order: 40
---

This page describes how the Hoteli code base is organised for change: where to add a DocType, a whitelisted function, a report, a role rule, a fixture or a web app page, and which conventions to keep so your addition behaves like the rest of the app. Work in a development bench with developer mode on, and read [Architecture](architecture.md) and [Hooks and configuration](hooks-and-configuration.md) first.

## Set up

1. Install the app into a bench as described in [Installation](../getting-started/installation.md) and enable developer mode (`bench set-config -g developer_mode 1`).
2. For the web app run `yarn install` once in the app root's `Hotel` folder, then `yarn dev` from the app root.
3. Run the tests with `bench --site <site> run-tests --app hoteli`. The cases live in `hoteli/tests` and share helpers in `tests/_helpers.py` (`ensure_role_user`, `ensure_no_role_user`).

## Add a DocType

1. In Desk create the DocType with module **hoteli**. Developer mode writes `doctype/<name>/<name>.json`, `.py` and `.js` under `hoteli/hoteli/doctype/`.
2. Put business rules in the controller (`validate`, `before_submit`, …), not in a client script, so that the web app, Desk and the API all obey them.
3. Set permissions per role. For a record that some roles must see only in part, add `permission_query_conditions` and `has_permission` functions in the controller and register them in `hooks.py` (see Housekeeping Task for an example).
4. Add the DocType to the **Hotel** workspace if users should reach it from Desk.
5. Add a test in `hoteli/tests`.
6. Apply the schema with `bench --site <site> migrate` on every site.

## Add a whitelisted function

Put it in the module of its area under `hoteli/hoteli/api/` and follow the conventions used by the existing functions:

```python
import frappe
from frappe import _

from hoteli.hoteli.utils.permissions import FRONT_DESK, require_roles


@frappe.whitelist(methods=["POST"])
def bulk_example(names, reason=None):
	"""One line that says what it does."""
	require_roles(*FRONT_DESK)
	names = frappe.parse_json(names)
	if not names:
		frappe.throw(_("Nothing selected"))
	...
```

- **Role gate first.** Call `require_roles(...)` with one of the groups in `utils/permissions.py` (`FRONT_DESK`, `MANAGERS`, `FINANCE`, `INVENTORY`, `RESTAURANT`, `HOUSEKEEPING`) before anything else. System Manager and Administrator always pass. A new function without the gate is open to every signed-in user.
- **Document permissions** are separate: use `frappe.has_permission(doctype, ptype, doc, throw=True)` or the document API so DocType permissions and record-level rules still apply.
- **Methods**: restrict the HTTP method for anything that changes data, as in `@frappe.whitelist(methods=["POST"])`.
- **Messages**: wrap user-visible text in `_()` and throw with `frappe.throw`. Log unexpected failures with `frappe.log_error(title=..., message=...)` using a short stable title so it can be searched in the [logs](../administration/logs.md).
- **Never** use `allow_guest=True` for hotel functions; the existing API has none.
- Register the function in the test `GATED` list in `tests/test_endpoint_role_gates.py`, which calls it as a user with no roles and expects it to be refused.

The generated [API reference](api-reference.md) is built from the source, so a new function appears there when the reference is regenerated.

## Add a role or a menu section

1. Create the **Role** (roles that the app needs on every site are created in `setup/install.py` and, for existing sites, a patch).
2. For the web app, the role to section mapping is in `hoteli/api/restaurant_settings.py` (`get_user_accessible_sections`); the role fields are in **Restaurant Settings > User Roles Configuration**. Sidebar entries are declared in `Hotel/src/components/Sidebar.vue` with the section keys that unlock them, and each route in `Hotel/src/router.js` lists the sections that may open it.
3. Keep the server check (`require_roles`) in line with the menu: the menu only hides entries.

## Add a report

Script reports live in `hoteli/hoteli/report/<name>/` (`<name>.json`, `.py`, `.js`). Add the report to the **Hotel** workspace, and write its permission roles in the report JSON. For the web app's report pages use an API function in `api/daily_report.py` or `api/dashboard.py` style and a page in `Hotel/src/pages/reports/`.

## Add a scheduled job

Write the function in `hoteli/hoteli/tasks/`, register it under `scheduler_events` in `hooks.py` and keep it idempotent: the scheduler can run it twice, and the existing jobs guard against repeats with a cache key or an existing-record check. Catch exceptions per record and log them so that one bad record does not stop the rest.

## Change an ERPNext form or behaviour

- **Fields**: add a Custom Field with module `hoteli`; run `bench --site <site> export-fixtures --app hoteli` so it is written to `hoteli/fixtures/custom_field.json` and ships with the app. Customisations that should apply to a DocType as a whole are in `hoteli/hoteli/custom/<doctype>.json`.
- **Behaviour**: prefer a `doc_events` handler for a small rule; use `override_doctype_class` only when you need to change a method of the ERPNext controller, and call `super()` first as the existing overrides do.
- **Client script**: add the file under `hoteli/public/js` and register it with `doctype_js` (form) or `doctype_list_js` (list).

## Add a web app page

1. Create the Vue file in `Hotel/src/pages/<area>/`.
2. Declare the route in `Hotel/src/router.js` with `meta: { title, requiresLogin: true, sections: [...] }`.
3. Add a sidebar entry in `Sidebar.vue` with the same section keys.
4. Load data with `createResource` from `frappe-ui`, calling a whitelisted function by its dotted path, for example `hoteli.hoteli.api.dashboard.get_nav_counts`. Subscribe to real-time updates with `frappe.realtime.on("<event>", handler)`.
5. Build with `yarn build`, which writes `hoteli/public/Hotel` and `hoteli/www/Hotel.html`, then `bench build --app hoteli`.

## Checklist before shipping a change

- The role gate and a test for it exist.
- Messages are translatable and logged failures have a stable title.
- Custom fields are exported; a patch exists for data that must change on existing sites, listed in `patches.txt` and written to be safe to run twice.
- The change works on a site where optional apps (M-Pesa) are not installed.

## Related pages

- [Architecture](architecture.md)
- [Hooks and configuration](hooks-and-configuration.md)
- [API reference](api-reference.md)
- [Roles and permissions](../getting-started/roles-and-permissions.md)
