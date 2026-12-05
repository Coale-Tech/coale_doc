---
title: Installation
order: 20
---

This page lists what Mkaguzi needs, the commands that install it on an existing bench, the reference data the install creates, and what happens on every later `bench migrate`.

## Requirements

| Requirement | Value |
|-------------|-------|
| Frappe Framework | Version 16 (`>=16.0.0,<17.0.0` in `pyproject.toml`) |
| ERPNext | Required. `required_apps` in `hooks.py` is `["erpnext"]`, so `bench install-app mkaguzi` fails on a site without ERPNext |
| Python | 3.14 or later (`requires-python` in `pyproject.toml`) |
| Scheduler | Must be enabled on the site, otherwise the [scheduled jobs](../administration/scheduled-jobs.md) (hourly monitoring, weekly digest, quarterly agents) never run |
| Outgoing email | Needed for the notifications and the weekly digest |
| Ollama account or server | Optional. Needed only for the AI features; see [Mkaguzi Settings](mkaguzi-settings.md) |

HRMS is not listed in `required_apps`, so it is not needed to install Mkaguzi.

## Install the app

Run these commands from the bench directory, replacing `your-site` with the site name.

```bash
bench get-app mkaguzi https://github.com/CoaleTech/mkaguzi.git
bench --site your-site install-app mkaguzi
bench --site your-site migrate
bench build --app mkaguzi
bench --site your-site enable-scheduler
bench restart
```

Notes:

- `bench get-app` fetches the code and installs its Python package. Pass `--branch <name>` to choose a branch.
- `install-app` runs the `before_install` and `after_install` hooks described below and imports the fixtures and workflows.
- `bench build --app mkaguzi` builds the app's assets, including `finding_assistant_dialog.js` (the AI Draft dialog), which `hooks.py` loads on every Desk page.
- After `bench restart`, log in as a System Manager and open `/desk/internal-audit` to confirm that the workspace exists.

## What the install does

### Before install

`before_install` restores Frappe's own `Dashboard Chart` DocType if an older Mkaguzi version had overwritten it. On a clean site this does nothing.

### Reference data created by `after_install`

Every record is created only if it does not already exist, so the step can run again without duplicates. A failure to create one record is written to the Error Log and does not stop the install.

| Data | What is created |
|------|-----------------|
| Workflow States | 28: Open, In Progress, Pending Review, Pending Verification, Verified, Closed, Accepted, Reopened, Escalated, On Hold, Cancelled, Planning, Fieldwork, Reporting, Management Review, Quality Review, Finalized, Issued, Under Review, Action in Progress, Accepted as Risk, Management Override, Review, Continuous Monitoring, Not Reviewed, Review Complete, Revision Required, Completed |
| Roles | 9, with desk access: Audit Manager, Auditor, Audit Reviewer, Quality Reviewer, Audit Committee Member, Compliance Officer, Risk Manager, Chief Audit Executive, Management. See [Roles and permissions](roles-and-permissions.md) |
| Finding Templates | 25 templates for control environment, risk, access, change management, reconciliation, IT and other areas, plus 15 further common templates (for example Segregation of Duties, User Access Provisioning, Disaster Recovery Plan Untested) |
| Audit Test Templates | 12: Vouching, Tracing, Inspection of Records and Documents, Observation, Inquiry, External Confirmation, Recalculation, Re-performance, Analytical Procedures, Random Sampling, Stratified Sampling, Walkthrough Testing |
| Report Templates | 6: RPT-EXEC-001 Executive Summary (1-Page Board), RPT-DETAIL-001 Detailed Audit Report (IIA 2400 Standard), RPT-MGMT-001 Management Letter, RPT-FOLLOWUP-001 Follow-up Report, RPT-QAR-001 Quality Assurance Review Report, RPT-ANNUAL-001 Annual Audit Activity Report |
| Compliance Requirements | 10: ISO 19011, ISO 27001, ISO 31000, SOX, GDPR, COSO ERM, COSO Internal Control, PCI-DSS, NIST Cybersecurity Framework, IIA International Professional Practices Framework |
| Ollama Models | 10 records, all marked cloud: `kimi-k2`, `minimax-m3`, `glm-5.1`, `gpt-oss:120b`, `gpt-oss:20b`, `deepseek-v3.1`, `qwen3-coder:480b`, `qwen3:235b`, `llama3.1:70b`, `mistral`. If Ollama Model in Mkaguzi Settings is empty it is set to `kimi-k2` |
| Agent Configurations | 3, named Default Financial, Default Risk and Default Compliance: active, priority Medium, logging on at INFO, notify on failure on |
| Continuous Monitoring Rules | 3, all running daily with Auto Create Anomaly Alert on: `PI-DUP-BILL` Duplicate supplier bill (High), `PE-DUP-REF` Duplicate payment reference (High), and `JE-NO-REMARK` Journal entry without remark (Medium, created disabled) |
| Assignment Rules | `Audit Finding to Responsible Person` and `Corrective Action Plan to Responsible Person` (assign to the user in the Responsible Person field, close when the item is closed or cancelled). `Anomaly Alert to Audit Managers` (load balancing across enabled Audit Managers) is created only when at least one enabled user already holds the Audit Manager role at install time |

> **Unverified:** a fresh install leaves **Ollama Fallback Models** in Mkaguzi Settings empty. A migration step fills it with `minimax-m3` and `glm-5.1` when it finds the list empty on a site upgraded from an older version; it was not run on a fresh install in the sandbox.

### Fixtures imported on install and on migrate

| Fixture | Content |
|---------|---------|
| Custom Fields | The Mkaguzi custom fields: Engagement Reference and Sampling Strategy on Audit GL Entry |
| Number Cards | All Number Cards of module Mkaguzi; see [Number cards and charts](../administration/number-cards-and-charts.md) |
| Workspaces | The six workspaces: Internal Audit, Audit Planning, Audit Execution, Findings and CAP, Risk and Compliance, Reports and Analytics |
| Email Templates and Notifications | Those whose name starts with `Mkaguzi`; see [Notifications and emails](../administration/notifications-and-emails.md) |
| Workflow States and Roles | The states and roles listed above |

### Workflows

`importable_doctypes` is `["Workflow"]`, so on every migrate Frappe imports the six workflow definitions stored under each module's `workflow` folder: Audit Engagement Approval, Audit Report Approval, Working Paper Sign-off, Audit Finding Closure, Corrective Action Workflow and Risk Assessment Approval. They are active as shipped.

## Migration behaviour

- `before_migrate` heals the `Dashboard Chart` DocType in the same way as `before_install`, then creates any Workflow States and Roles that a workflow definition refers to. Both steps are safe to repeat.
- After DocTypes are synced, migrate runs the app's patches (listed in `patches.txt`) that have not run on the site yet. They move settings from older versions into `Mkaguzi Settings`, seed extra working paper templates, set the AI provider to Ollama Cloud when an older provider is stored, seed the default agent configurations, monitoring rules and assignment rules, and remove retired agent configurations.
- Fixtures are re-imported on every migrate. If you edit a workspace or a Mkaguzi-named notification in the Desk, export it back to the app or expect the migrate to overwrite it.

## Verify the install

1. Open `/desk/internal-audit`. The workspace opens with number cards and Quick Access shortcuts (see [Workspaces and navigation](workspaces-and-navigation.md)).
2. Open the Role list and search for `Audit`. The nine roles above exist.
3. Open **Audit Test Template** and **Finding Template**. The seeded templates are listed.
4. Open **Mkaguzi Settings** (workspace Quick Access). **Enable Mkaguzi System** is ticked and the headline reads **Mkaguzi System Active**.
5. Open **Continuous Monitoring Rule**. The three seeded rules are listed.

## Common problems

| Symptom | Cause and fix |
|---------|---------------|
| `install-app` stops because ERPNext is missing | `required_apps` is `erpnext`. Install ERPNext on the site first |
| `Unknown column 'parent'` while importing chart fixtures | Left by an older Mkaguzi version that overwrote `Dashboard Chart`. Run `bench --site your-site migrate` again; `before_migrate` restores the core definition |
| No scheduled digest or monitoring run | Scheduler disabled. Run `bench --site your-site enable-scheduler` and check `bench --site your-site doctor` |

## Related pages

- [First-run setup](first-run-setup.md)
- [Mkaguzi Settings](mkaguzi-settings.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
