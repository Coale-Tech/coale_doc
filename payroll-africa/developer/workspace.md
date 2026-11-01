---
title: Workspace and Desk Icon
order: 80
---

Payroll Africa registers a **Desk Icon** (the app tile on the Frappe home screen) and a **Workspace Sidebar** through two separate mechanisms.

## Desktop Icon

The Desktop Icon is defined in `desktop_icon/payroll_africa.json` and created programmatically by `setup.py:setup_desktop_icon()` on install and migrate:

| Field | Value |
|---|---|
| Label | Payroll Africa |
| App | `payroll_africa` |
| Icon | `globe` (Feather Icons) |
| Icon type | Link |
| Link to | `Payroll Africa` (workspace sidebar name) |
| Link type | Workspace Sidebar |
| Logo URL | `/assets/payroll_africa/icons/desktop_icons/solid/payroll_africa.svg` |
| Parent icon | `Frappe HR` (the icon appears under the Frappe HR app group) |
| Standard | 1 |

`setup_desktop_icon()` is idempotent: if the icon already exists it only updates the `logo_url` if it has changed.

### Removal on uninstall

`before_uninstall` calls `_remove_desktop_icon()`, which deletes the Desktop Icon record. Users who had pinned the icon to their My Space or Home will see it disappear on next login.

## Apps Screen entry

`hooks.py` also registers Payroll Africa in the Frappe **Apps Screen** (the grid of all installed apps):

```python
add_to_apps_screen = [
    {
        "name": "payroll_africa",
        "logo": "/assets/payroll_africa/icons/africa.svg",
        "title": "Payroll Africa",
        "route": "/desk/payroll-africa",
        "sequence_id": 3,
    }
]
```

This creates the tile visible at `/desk#apps`. It uses a different (line-art) icon path from the Desktop Icon.

## Workspace Sidebar

The workspace sidebar JSON is defined in `payroll_africa/workspace_sidebar/payroll_africa.json` (app-level — Frappe imports this on `bench migrate`). This is the full Frappe Workspace Sidebar document.

> **Note:** On some sites the workspace sidebar may be missing if a `bench migrate` removed it as an orphan. Navigate by URL (`/desk/<doctype-slug>`, `/desk/query-report/<Report Name>`) when the sidebar is absent.

### Sidebar structure

The sidebar groups items by country (section headers + links to Settings, Reports, Salary Components for each country). Only enabled countries' sections are visible in the browser, filtered by `payroll_africa_sidebar.js` using `frappe.boot.payroll_africa_enabled_countries` injected by `extend_bootinfo`.

### Sidebar ownership

The sidebar JSON is owned by the `payroll_africa` app. It is not shipped as a fixture — it is loaded during `bench migrate` from the file. Manual edits to sidebar items on the Desk are overwritten the next time migrate runs. To make persistent customisations, edit the JSON file and run `bench migrate`.

## CSS and JS assets included

`hooks.py` declares:

```python
app_include_css = ["/assets/payroll_africa/css/payroll_africa_change_log.css"]
app_include_js = [
    "/assets/payroll_africa/js/payroll_africa_change_log.js",
    "/assets/payroll_africa/js/payroll_africa_salary_structure.js",
    "/assets/payroll_africa/js/payroll_africa_sidebar.js",
]
```
These are loaded globally on every Desk page load. Rebuild after source changes:

```bash
bench build --app payroll_africa
```

`payroll_africa_salary_structure.js` filters the Salary Component link fields in the Salary Structure form. It reads the country-to-suffix mapping from `frappe.boot.payroll_africa_country_suffix_map` (injected by `extend_bootinfo` in `boot.py`), which covers all 54 supported countries. Salary components whose names end with a disabled country's ISO code (e.g. `" UG"` for Uganda) are excluded from the autocomplete dropdown.
