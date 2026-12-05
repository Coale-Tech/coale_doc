---
title: Extending Sheria
order: 30
---

Most changes need no code. Use the lightest option that works, and keep your changes in your own app or in site configuration rather than editing the `sheria` app, so updates stay clean.

## Without code

| Goal | How |
|---|---|
| New court, case type, practice area, specialization | Add a record; see the reference pages for [Court](../reference/court.md), [Case Type](../reference/case-type.md) and [Practice Area](../reference/practice-area.md). |
| New field on a case, hearing or client | **Customize Form** on the DocType. Prefer this to editing the DocType JSON. |
| New letter or agreement | Create a [Legal Document Template](../reference/legal-document-template.md). |
| New notification | Create a **Notification** on the DocType and event you need (copy one of the eight standard ones as a starting point). Name it differently from the standard ones so fixtures do not overwrite it. |
| New hearing fee | Add an [Attendance Fee Rate](../reference/attendance-fee-rate.md). |
| New role or permission | **Role Permission Manager** on the DocType, or a Custom DocPerm. |
| New report or chart | Build it with Report Builder or the Desk's chart and number-card tools and add it to the Sheria workspace. |

## With a custom app

Create a Frappe app that depends on `sheria` and declare your behaviour in its `hooks.py`.

- **React to a case event.** Register a handler under `doc_events` for `Legal Case` (for example `on_update`). Frappe merges handler lists from all apps, so yours runs alongside Sheria's.
- **Add to the scheduler.** Declare your function under `scheduler_events`.
- **Add client-side behaviour.** Use `doctype_js` for your app's script. Sheria's own entries are separate and are not replaced.
- **Call the API.** Use the methods in the [API reference](../administration/api-reference.md). For billing always use the `billing` helpers (`sheria.billing`) rather than creating Sales Orders yourself, so the rules for one fee-agreement order per case and double-billing protection still apply.

```python
# your_app/hooks.py
doc_events = {
    "Legal Case": {"on_update": "your_app.cases.on_case_update"},
}
```

```python
# your_app/cases.py
import frappe

def on_case_update(doc, method=None):
    if doc.has_value_changed("status") and doc.status == "Closed":
        frappe.logger().info(f"Case {doc.name} closed")
```

## Things to keep in mind

- **Do not register Trust Account Transaction under `doc_events` for validation or posting.** Its controller already runs those steps and a second handler would run them twice. Reading the document is fine.
- **Permissions apply.** Use `frappe.get_list` rather than `frappe.get_all` when a result is shown to a user, so lawyers and clients keep seeing only their own records.
- **Fixtures.** `bench export-fixtures` overwrites `sheria/fixtures/`. In your own app, export only your own Notifications and Custom Fields (filter by module).
- **Test on a copy.** Many handlers send email, WhatsApp or call AI providers when those features are switched on. Use a site with them off.

## Running the tests

On a development site:

```bash
bench --site yoursite.example.com run-tests --app sheria
```

The web app has its own tests: `yarn test` inside the app's `frontend` folder. See [Frontend](frontend.md).
