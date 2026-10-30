# Authoring standard

Applies to every page in this repo. Folders and files starting with `.` are never imported into the wiki.

## Principle

Document what the application actually does, verified against its source and a running site. More detailed than a user guide: a reader should be able to configure, operate, troubleshoot and extend the application from these pages alone. Never describe behaviour you have not read in the code or seen on screen. If you are unsure, read the controller or run it. Do not invent field names, defaults, role names or error messages.

## Layout per application

```
<app-slug>/
  README.md                 overview (landing page of the app group)
  getting-started/          install, first-run wizard, settings (every field), roles
  workflows/                   one page per business process, step by step
  reference/                   one page per DocType (or small family), then custom fields added to stock DocTypes
  reports/                       one page per report
  administration/         scheduled jobs, queues, APIs, logs, error codes, troubleshooting
  developer/                  architecture, hooks, data flow, API, extending
  images/                   all screenshots for the app, flat
```

Each folder has a `README.md` (with `title:` and `order:` front matter) that introduces the section and links its pages. Section `order` values: getting-started 20, workflows 30, reference 40, reports 50, administration 60, developer 70; the app `README.md` is 10. Page `order` inside a section increments by 10. No numeric prefixes in file or folder names: they leak into URLs.

Do not start a page body with a `# H1`: Wiki renders `title:` as the page heading, so an H1 duplicates it. Start with a lead paragraph, then `##` sections.

## Page front matter

```
---
title: Short page title
order: 10
---
```

First heading after front matter is `#` with the same title. One `#` per page. Do not skip heading levels.

## DocType reference page contents

1. One-paragraph purpose and where it sits in a process.
2. Screenshot of the form (see screenshot rules).
3. Field table: Field label, Fieldname, Type, Required, Description (what it controls, default, options, who sets it, read-only/hidden rules, depends_on).
4. Naming, submittable/child-table status, and linked DocTypes.
5. Permissions table: role vs read/write/create/submit/delete.
6. Controller behaviour: validations, events, what is created or changed automatically, error messages the user can see.
7. Related pages (relative links).

## Workflow page contents

Goal, prerequisites, numbered steps (each with the exact menu path or URL, what to click and what happens), screenshot per major step, what the system does in the background, how to verify it worked, common errors and fixes.

## Report page contents

Purpose, who uses it, filters (each one explained), columns (each one explained), how numbers are calculated, screenshot with sample data, export and scheduling notes.

## Screenshots

- Tool: the `browser` object in `eval`. Local site: `http://127.0.0.1:8054`. Login: `POST /api/method/login` with user `docs-bot@coale.tech`; password is in `/tmp/docsbot.pw`. Never write the password into any file in this repo.
- Viewport 1440x900. Light theme. English.
- Prefer element screenshots (`selector`) of the form/report body over the full browser window. Wait for the content (`waitForSelector` / `waitForText`) before capturing. No spinners, no toasts, no half-loaded states.
- File name: `images/<page-slug>-<nn>-<what-it-shows>.png`, lowercase, hyphens. Reference with a relative path: `![Etims Settings form](images/etims-settings-01-form.png)`. Always write meaningful alt text.
- Show realistic sandbox data. If the site has none, create it (see Test data). Never show real customer names, KRA PINs, tokens, API keys, passwords, phone numbers or email addresses; mask them or use sandbox values.
- Capture each screenshot yourself and look at it before referencing it. A page that references a screenshot that does not exist, or that shows an error page, is a defect.
- Working recipe (verified): open one persistent tab, log in once with `fetch("/api/method/login", ...)` inside `tab.run`, then `tab.goto("http://127.0.0.1:8054/desk/<doctype-slug>")`, wait for `.layout-main-section` (forms) or the report table, and save with raw Puppeteer inside `tab.run`: `const el = await page.$(".layout-main-section"); await el.screenshot({ path: "/Users/mac/ERPNext/coale_docs/<app>/images/<name>.png", type: "png" })`. `tab.screenshot({ path })` does NOT write the file; only `page`/element `.screenshot({ path })` does. Use a unique tab name per agent (for example `docs-<area>`) with `app: { tern: false, relay: false }` and `persist: true`. For a tall form, screenshot the whole element and, when it is taller than about 1600px, split it into one screenshot per section (clip to the section element) so each image stays readable.

## Test data

The site is a local development copy and may be changed for documentation purposes: create sandbox records (a sandbox eTIMS Settings, sample invoices) where needed. Do not delete existing records and do not run destructive commands. Do not call real KRA production endpoints; use the sandbox environment or documented mock behaviour, and say in the page when a screenshot shows a sandbox result.

## Style

Plain and exact. Second person for procedures. Present tense. Tables for fields and options. Code and field names in backticks, UI labels in **bold**. No marketing language. No emoji. Explain why a setting exists, not only what it is. Mark anything you could not verify with `> **Unverified:** ...` rather than guessing.

## Links

Relative links between pages with the `.md` extension, for example `[Etims Settings](../reference/etims-settings.md)`. Link every DocType, report and role mention the first time it appears on a page.

## Re-sync the local Wiki

Local only (production uses the Wiki Space's GitHub App connection, which sync/webhooks drive). From the bench root, pass a GitHub token so the sync bypasses the app connection:

```
cd /Users/mac/ERPNext/coaletecherp && echo 'import frappe,subprocess
from wiki.wiki.git_sync import sync_space
n=frappe.db.get_value("Wiki Space",{"route":"docs"})
sync_space(n,token=subprocess.check_output(["gh","auth","token"]).decode().strip())
frappe.db.commit()
print(frappe.db.get_value("Wiki Space",n,["last_sync_status","last_sync_error"]))' | bench --site coaletech console
```
