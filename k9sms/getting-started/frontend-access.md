---
title: Frontend access
order: 50
---

Besides the Desk, K9 Management System ships a Vue single-page application built with frappe-ui and Tailwind. It is served from the site at `/k9sms` and is installable as a progressive web app (the Vite PWA plugin registers a service worker and a manifest named **K9 SMS**, display mode standalone).

## Signing in

1. Open `https://<site>/k9sms`.
2. If you are not signed in, the app redirects to `/login?redirect-to=/k9sms`. Sign in with a normal Frappe user; there is no separate account system.
3. After login the browser returns to `/k9sms` and the sidebar shows your user name under **K9 SMS**.
4. **Logout** in the sidebar menu calls `logout` and returns to `/login?redirect-to=/k9sms`.

The app routes under `/k9sms/*`: a website route rule rewrites `/k9sms/<path>` to the `k9sms` page, and the router uses HTML5 history with base `/k9sms`.

![Frontend home with module cards](../images/frontend-access-01-home.png)

## Navigation

| Sidebar entry | Route | Content |
|---------------|-------|---------|
| Home | `/` | Module cards with counts from `k9sms.api.home.get_dashboard_stats` |
| Dashboard | `/dashboard` | Summary cards and recent activity |
| Health | `/health` | Medical records, medical leave, weight logs, vaccinations, vaccine types, veterinary providers |
| Logistics | `/logistics` | Diet plans, feeding logs, vehicles |
| Management | `/management` | K9 profiles, handler assignments, kennel facilities, breeds, scent types |
| Operations | `/operations` | Deployments, incident reports |
| Training | `/training` | Training programs, training logs, certifications, specializations, program templates, monthly records |

Each module page is a hub with tabs. Every list item opens a detail page at `/<module>/<list>/:id`, and each list has a form route at `/<module>/<list>/new` (for example `/management/k9-profiles/new`, `/health/medical-leave/new`, `/operations/incident-reports/new`). Unknown routes show an invalid-page screen and `/not-permitted` shows the access-denied screen. Several creation forms are step-by-step wizards (K9 profile, handler assignment, kennel facility, breed, scent type, weight log, medical leave, diet plan, feeding log, vet provider, vaccine type).

![Management hub, K9 Profiles tab](../images/frontend-access-02-management-profiles.png)

![Dashboard](../images/frontend-access-03-dashboard.png)

![Health hub](../images/frontend-access-04-health-hub.png)

![Training hub](../images/frontend-access-05-training-hub.png)

![K9 profile detail page](../images/frontend-access-06-profile-detail.png)

![New profile wizard](../images/frontend-access-07-new-profile-wizard.png)

## What the screens call

| Screen | API calls |
|--------|-----------|
| Home | `k9sms.api.home.get_dashboard_stats` |
| Management hub | `k9sms.api.management.get_management_stats` and `frappe.client.get_list` on K9 Profile and K9 Handler Assignment |
| Health hub | `k9sms.api.health.get_health_stats` and `frappe.client.get_list` |
| Detail pages and lists | `frappe.client.get_list`, `frappe.client.get`, saves through the standard Frappe client API so Desk permissions apply |

The API modules `k9sms/api/` also hold `get_dashboard_stats`, status and breed distribution, health weight trends, training stats and workflow helpers (`k9sms.api.workflow.get_workflow_actions`, `apply_workflow_action`).

## Observed on the sandbox build

The following was seen while capturing the screens above and is recorded so that an administrator is not surprised:

- The Dashboard page (`/dashboard`) contains fixed sample numbers and activity lines in its template (for example the cards showing 48 and 156 and the lines "Health check completed for K9 Unit Max" and "Mission #1234 assigned to Team Alpha"). They are not read from the site.
- On the Management hub the K9 Profiles and Handler Assignments lists request the field `handler_name`, which does not exist on those DocTypes; Frappe answers `Field not permitted in query: handler_name` (HTTP 417), so the list tables stay empty. `get_management_stats` itself succeeds.
- On the Health hub `get_health_stats` returned `{"success": false, "error": "(1054, \"Unknown column 'status' in 'WHERE'\")"}`.
- The Home page counts (total, active, handlers, feedings today, vehicles, deployments this month) do load.

For full data access use the Desk workspaces until these lists are corrected.

## Related

- Roles: [Roles and permissions](roles-and-permissions.md)
- Emergency card from the API: [Security audit and emergency card](../workflows/security-audit-and-emergency-card.md)
