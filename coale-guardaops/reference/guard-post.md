---
title: Guard Post
order: 20
---

**Guard Post** is a child table on [Client Site](client-site.md) (field `posts`). Each row defines one post a guard can be rostered to at the site: its name, the shift it belongs to, how many guards it needs and what the client is billed for it.

![Posts grid on a Client Site](../images/guard-post-01-posts-grid.png)

## Fields

| Label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| **Post Name** | `post_name` | Data | Yes | Name of the post, for example `Main Gate - Day`. [Roster Line](roster-line.md) and [Guard Deployment](guard-deployment.md) store the post as plain text in `guard_post`, so this name must be typed the same way everywhere. Billing looks the rate up by comparing this value with the deployment's `guard_post`. |
| **Shift Type** | `shift_type` | Link |  | HRMS **Shift Type** the post belongs to. Shown in the mobile post list; not used to generate deployments (rosters carry their own shift). |
| **Required Headcount** | `required_headcount` | Int |  | Guards needed on this post. `compute_daily_coverage` raises a `coverage_gap` event when fewer deployments than this (or 1, if 0) are `Scheduled` or `Checked-In` today. Default `1`. |
| **Billing Type** | `billing_type` | Select |  | `Hourly`, `Monthly` or `Per-Shift`. `generate_invoices` bills quantity = delivered hours for `Hourly` and quantity 1 for every other value. Options: `Hourly`, `Monthly`, `Per-Shift`. |
| **Standard Rate** | `standard_rate` | Currency |  | Standard billing rate. Used when **Negotiated Rate** is 0 or empty. |
| **Negotiated Rate** | `negotiated_rate` | Currency |  | Contract-specific rate. Takes precedence over **Standard Rate** (`get_billing_rate` uses `negotiated_rate or standard_rate`). |
| **Overtime Rate** | `overtime_rate` | Currency |  | Overtime billing rate. No code in the app reads it. |
| **Required Skills** | `required_skills` | Small Text |  | Free-text skills the post requires. No code in the app reads it. |
| **Armed Post** | `is_armed` | Check |  | Marks an armed post. Shown in the Android app; not enforced anywhere. Default: unchecked. |

## Naming, type and linked DocTypes

Child table (`istable`). Rows have no name of their own that users see; they are edited inside the parent form. Submittable: no.

Child table (`istable = 1`) of [Client Site](client-site.md); its rows live inside the parent form and have no list view of their own.

## Permissions

The DocType JSON defines no permission rows. A row of this child table is read and written through its parent document, so access follows the parent's permissions.

## Behaviour

The DocType has no controller logic (`class GuardPost(Document): pass`) and no validation: nothing checks that post names are unique within a site or that a rostered post exists.

`get_billing_rate(client_site, guard_post)` returns the first row whose `post_name` equals `guard_post`; when none matches it returns rate 0 and billing type `Per-Shift`. `api.mobile.get_site_posts` returns `post_name` and `shift_type` for each row.

## Related pages

- [Client Site](client-site.md)
- [Roster Line](roster-line.md)
- [Client sites and guard posts](../workflows/client-sites-and-guard-posts.md)
- [Site Profitability report](../reports/site-profitability.md)
- [Roster-to-invoice billing](../workflows/roster-to-invoice-billing.md)
