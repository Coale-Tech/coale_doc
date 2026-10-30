---
title: What's New Dialog
order: 30
---

After each upgrade, Payroll Africa shows a styled "What's New" dialog the first time any user loads the Frappe Desk. The dialog displays the release headline, version badge, and categorised change items from the Markdown files in the `change_log/v0/` folder.

## How it works

Frappe's standard change-log mechanism reads all apps' `change_log/` folders on boot and populates `frappe.boot.change_log`. Payroll Africa intercepts this flow:

1. `payroll_africa_change_log.js` listens for the `app_ready` event on `$(document)`.
2. It separates Payroll Africa entries from other apps' entries by checking `entry.app === "payroll_africa"`.
3. The Payroll Africa entries are removed from `frappe.boot.change_log` so Frappe's default renderer does not also show them.
4. `build_payroll_africa_changelog()` parses each entry's `change_log` Markdown and produces styled HTML using the Frappe Espresso design token classes.
5. The HTML is shown in a `frappe.msgprint()` dialog with `keep_open = true`.
6. On hide, `frappe.ui.notifications.mark_all_read()` (if available) is called to mark the notifications read.

## CSS classes

All styling uses Espresso design-system variables (no hardcoded colours), defined in `payroll_africa_change_log.css`:

| Class | Purpose |
|---|---|
| `.pa-changelog-banner` | Hero banner — uses `--surface-gray-9` (near-black in light, near-white in dark) |
| `.pa-changelog-icon` | App icon, 36×36 px, inverted white in light theme; black in dark theme via `[data-theme="dark"]` |
| `.pa-changelog-headline` | Release title (`--text-xl`, semibold, `--ink-base`) |
| `.pa-changelog-version` | Version badge (`--surface-gray-8`, `--text-tiny`, `--radius-sm`) |
| `.pa-changelog-description` | Lead paragraph (`--text-muted`) |
| `.pa-changelog-badge` | Category badge (reuses native `.es-badge`) |

## Markdown convention

Each release file in `change_log/v0/` must follow this structure for the renderer to parse it correctly:

```markdown
# Release headline

One-line description paragraph.

## New
- Item 1
- Item 2

## Improved
- Item 1

## Fixed
- Item 1

## Technical
- Item 1
```

The renderer recognises the headings `New`, `Improved`, `Fixed`, and `Technical` and assigns a badge colour to each. Lines starting with `- ` under a heading become list items. The `#` headline becomes the banner text; the first paragraph (between the H1 and the first H2) becomes the description.

## Release files

| File | Version | Summary |
|---|---|---|
| `change_log/v0/v0_0_1.md` | Launch | Initial 11-country release |
| `change_log/v0/v0_0_2.md` | 0.0.2 | HRMS regional override architecture, employer contributions table, date-effective country resolution |
| `change_log/v0/v0_0_3.md` | 0.0.3 | Full 54-country coverage, rate corrections, Espresso-aligned dialog |
| `change_log/v0/v0_0_4.md` | 0.0.4 | Automatic country detection, CI/CD, 347 unit tests |

## Viewing change logs on demand

The dialog only appears automatically when `frappe.boot.change_log` contains a Payroll Africa entry (which Frappe sets when the app version has changed since the user last saw it). To view the change log at any time, call the renderer manually from the browser console:

```javascript
// Browser console on the Desk page
frappe.call("frappe.utils.change_log.get_change_log").then(r => {
  frappe.boot.change_log = r.message;
  $(document).trigger("app_ready");
});
```

> **Unverified:** The exact `frappe.utils.change_log.get_change_log` path may differ between Frappe versions. The approach above is illustrative; check the Frappe version's changelog API if it fails.
