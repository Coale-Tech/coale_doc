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

## Coale POS (and any app documented from the vigilant bench)

- Bench: `/Users/mac/ERPNext/vigilant`, site `vigilante` (a sandbox: company "Upande Limited", abbreviation `VEL`, TIS device mode **Sandbox**), web `http://127.0.0.1:8069` (default site; already running). It is NOT `prod`. Never use or open site `prod`, which holds real customer data and a Production TIS device.
- Users: `docs-bot1@coale.tech` ... `docs-bot6@coale.tech`, all System Manager + POS roles, all listed on the POS Profile "Smoketest POS Profile". Use the one number you were assigned (one browser tab and one POS session per user, so agents do not collide). Password in `/tmp/docsbot.pw`; read it inside `tab.run` with `Bun.file("/tmp/docsbot.pw").text()`.
- Cashier UI routes: `/coale-pos/pos`, `/coale-pos/pos/select-profile`, `/coale-pos/pos/sync`, `/coale-pos/pos/approvals`, `/coale-pos/pos/stock`, `/coale-pos/pos/settings`, `/coale-pos/kiosk`, `/coale-pos/customer-display`. Desk records: `/desk/<doctype-slug>`.
- Sample data (already created): items `DOCS-*` (12 grocery/beverage/household items, KES prices, 120 units each in `Stores - VEL`, barcodes `6001000000011`...), customers Wanjiku General Store, Otieno Hardware, Njeri Kamau, Hassan Abdi, Chebet Kiplagat, Kilimani Cafe, territories Kenya/Nairobi/Mombasa/Eldoret, item groups Groceries/Beverages/Household. Create more sandbox records if your page needs them; prefix them `DOCS-` or use fictional Kenyan business names. Do not delete existing records.
- **Company name must read "CoaleTech" in every image.** Run `.authoring/mask.js` in the page (see the header of that file) after every navigation and call `window.__mask()` immediately before each capture. This covers text, inputs, attributes and print-preview iframes. The abbreviation ` - VEL` is rewritten to ` - CT`. Raw `Upande`, `VEL` or `Vigilant` must not appear in any screenshot, page text or alt text; the real names stay out of this repo.
- Never show real people's names, phones or emails: the sample customers above are fictional; the only real-looking account is `sajmustafa@hotmail.com` (mask it or avoid the Users list).
- Never trigger a KRA call you were not told to. The device is Sandbox, but still: do not press Search/Request/Sync buttons on eTIMS screens, and only the eTIMS owner submits eTIMS-signed documents.
- Screenshots: viewport 1440x900 for the cashier UI too (also capture the narrow tablet width 1024x768 once where layout differs). For the POS UI there is no `.layout-main-section`: screenshot the page or a specific component selector. Wait for the item list to render before capturing. Close toasts first.

## Payroll Africa (documented from the gardaworld bench)

- App: `payroll_africa` at `/Users/mac/ERPNext/gardaworld/apps/payroll_africa`, branch `main` at upstream `cfebb07` (the version-16 branch diverges and is not documented). Docs folder: `payroll-africa/`.
- Bench: `/Users/mac/ERPNext/gardaworld`, site `gardaworld`, web `http://127.0.0.1:8044` (already running as a background job; do not restart it, do not run `bench migrate`, `bench build` or any git command, and never open other benches/sites). The site is a local copy of a client site that holds 12 companies (11 countries), 63 employees, salary structures, slips and two Payroll Entries.
- Site-wide state already prepared: `Payroll Africa Settings` has `enabled = 1` and every `enable_<country>` flag set to 1; users `docs-bot1@coale.tech` ... `docs-bot9@coale.tech` exist (System Manager, HR Manager, HR User, Accounts Manager, Accounts User). Use only the number assigned to you; password in `/tmp/docsbot.pw` (read inside `tab.run` with `Bun.file`). One browser tab per agent, named `docs-<yourname>`, opened with `app: { tern: false, relay: false }`.
- **Client names must never appear.** Every company is named `Garda <Country>` (abbreviations GA, GAG, GB, GD, GK, GM, GMZ, GN, GR, GT, GU, GZ). In every screenshot run `/Users/mac/ERPNext/coale_docs/.authoring/mask-payroll.js` (same procedure as `mask.js`: `await page.evaluate(src)` after each navigation and `await page.evaluate(() => window.__mask())` right before every capture); it renders them as `CoaleTech <Country>` and ` - CT`. The words `Garda`, `GARDA`, `Gardaworld`, `gardaworld`, `k9sms`, `guardaops`, `coale_fleet`, `journey_management` and the owner's e-mail must not appear in any page text, alt text, code sample, image, or file name. In prose call the sample companies "the sample company for <Country>" or `CoaleTech <Country>`. Employees on the site are fictional demo people; they may be shown. Check final images with `file` and by viewing them; also run `grep -ri garda <your files>` before finishing.
- Prefer element screenshots (a form `.layout-main-section`, a report body, a salary-slip form). Do not capture the Desk sidebar/home (it lists client-specific apps).
- Calculations: run read-only Python through the bench console, from `/Users/mac/ERPNext/gardaworld`: `printf '%s\n\n' "<code>" | bench --site gardaworld console` (loops need a trailing blank line; write long scripts to a /tmp file and `cat` it plus two empty lines into the console). `payroll_africa.api.calculate_deductions(country, gross_pay, basic_pay)` runs the real calculator without a slip (set `frappe.set_user("Administrator")` first). Quote worked examples only from real output, and state the input values and the settings in force.
- Salary slips: the site has 60 submitted Kenya slips (Feb 2026), 5 draft Malawi slips (Feb 2026) and, for every other country with employees, 5 submitted slips for March 2026 (start 2026-03-01, end 2026-03-31; created for documentation, no GL entries). Reports can therefore be run with data for all 11 live countries (from 2026-03-01 to 2026-03-31; Kenya 2026-02). Countries without employees have no slips. You may create extra **draft** slips for illustration (never submit more, never delete or edit existing slips, never create Payroll Entries). Never run anything that posts to the ledger.
- The Payroll Africa workspace sidebar is missing on this site (the last migrate removed it as an orphan); navigate by URL (`/desk/<doctype-slug>`, `/desk/query-report/<Report Name>`).

## Coale GuardaOps, Journey Management and K9SMS (documented from the gardaworld and karmobs benches)

- Docs folders: `coale-guardaops/` (product "Coale GuardaOps", the GuardForce operations platform), `journey-management/` (product "Journey Management"), `k9sms/` (product "K9 Management System"). Same layout, front matter and page rules as above.
- Sources of truth: read the app code, never the client data. `coale_guardaops` at `/Users/mac/ERPNext/karmobs/apps/coale_guardaops` (branch `main`; the most complete copy, 23 DocTypes plus `mobile/`), `k9sms` at `/Users/mac/ERPNext/karmobs/apps/k9sms` (44 DocTypes), `journey_management` at `/Users/mac/ERPNext/gardaworld/apps/journey_management` (28 DocTypes). Frappe/ERPNext 16 on both benches.
- Sandboxes: bench `/Users/mac/ERPNext/karmobs`, site `karmobs`, web `http://127.0.0.1:8046` (GuardaOps and K9SMS); bench `/Users/mac/ERPNext/gardaworld`, site `gardaworld`, web `http://127.0.0.1:8044` (Journey Management; it also has GuardaOps and K9SMS, older copies: do not document from them). Both are already running (redis and web server); do not restart them, do not run `bench migrate`, `bench build`, `bench update` or any git command inside an app, never open other sites/benches. Users `docs-bot1@coale.tech` ... `docs-bot4@coale.tech` (every non-system role) exist on both; use only the number you are assigned; password in `/tmp/docsbot.pw` (never write it into a file in this repo).
- The sites are local copies of client sites. **Client names must never appear** in any page text, alt text, code sample, file name or image: `Garda`, `GARDA`, `Gardaworld`, `gardaworld`, `Karmobs`, `karmobs` and any real person/phone/email. The app technical names (`coale_guardaops`, `k9sms`, `journey_management`) are the subject of these docs and are allowed. Call the sample companies "the sample company" or `CoaleTech ...`. Capture with `.authoring/capture.mjs` (it runs `.authoring/mask-ops.js`, which renders client names as `CoaleTech` and non-coale.tech emails as `user@example.com`). Screenshots: viewport 1440x900, light theme, one browser per script. Do not capture the Desk home/sidebar if it lists client-specific apps; prefer element screenshots of forms/reports.
- You may create sandbox records (prefix `DOCS-` or fictional Kenyan names, fictional dog names, fictional journeys) so every form and report has data; never delete or edit existing records, never submit/cancel real documents, never send real notifications (mute emails is already on: still avoid SMS/WhatsApp/push actions).
- Read-only calculations: `printf '%s\n\n\n' "<code>" | bench --site <site> console` from the bench root (write long scripts to a /tmp file). Quote worked examples only from real output.
