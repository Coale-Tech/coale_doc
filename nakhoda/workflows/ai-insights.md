---
title: AI Insights
order: 100
---

AI Insights is a free-text chat page that sends your question to the AI provider configured in `Nakhoda Intelligence Settings` and shows the reply. It is separate from **Ask**: Ask queries your data through Flow and returns a table; AI Insights returns prose from a model and does not link its figures to records. The page says so itself: "model answer to your question, figures are not linked to records".

The page has the route `/ai-insights`. It is not in the sidebar, so you open it by typing the address (`/nakhoda/ai-insights`).

## Before you start

| Need | Detail |
|---|---|
| Permission | `create` on `Insights AI Query`. Without it the call raises a permission error instead of returning an answer |
| A configured provider | Set in `Nakhoda Intelligence Settings` (see [Nakhoda Intelligence Settings](../getting-started/intelligence-settings.md)). Without one: "AI provider ... is not enabled or out of quota. Configure it in Nakhoda Intelligence Settings." |

The status dot on the page comes from `nakhoda.api.ai_settings.get_ai_status`, which is restricted to `System Manager`. For other users no badge is shown rather than "not configured".

## Ask the page a question

1. Open `/nakhoda/ai-insights`.
2. Pick a module shortcut (Finance, Procurement, Inventory, Manufacturing, Customers) or type your own question. The empty state reads "Ask about your business data".
3. Choose a complexity: **Simple**, **Medium** or **Complex**. It selects the model route; it does not change the data.
4. Send. The reply shows the model used, the processing time and whether it came from cache.

A module shortcut does not call the model with your text. It reads `nakhoda.api.intelligence.analytics.get_dashboard` for that module and shows the insight text stored there, labelled with the dashboard it came from.

The **Recent** list keeps the shortcuts you used in this page session.

## Errors

If the provider fails, the page shows the server's error text, or "Sorry, I'm having trouble connecting to the AI service. Please try again." when the call itself fails. Failures are written to the Error Log under the title "AI Insights".

## Alerts and share links

Two DocTypes are present for this feature:

| DocType | Fields | Permissions |
|---|---|---|
| `AI Insight Alert` (`AIAL-.YYYY.-.#####`) | `alert_name`, `module` (accounts, selling, buying, stock, manufacturing, crm, hr), `metric`, `condition` (greater_than, less_than, equals, greater_than_or_equal, less_than_or_equal), `threshold_value`, `is_enabled`, `notify_via_email`, `notify_users`; read-only `last_triggered`, `trigger_count`, `last_value` | `System Manager` read, write, create and delete; `Nakhoda Intelligence` and `Insights User` read |
| `AI Insight Share` (`AISH-.YYYY.-.#####`) | `session_id`, `share_token`, `user`, `expires_at`, `is_active`, `view_count` | `System Manager` read, write, create and delete; `Nakhoda Intelligence` and `Insights User` read and create |

> **Unverified:** No Python code outside the DocType folders reads or writes `AI Insight Alert` or `AI Insight Share`, and the AI Insights page has no alert or share control. Nothing was found that evaluates an alert's `condition` against its `threshold_value`, sends the notification, or serves a `share_token`. The records can be created in Desk, but this review found no code that acts on them. See the reference pages for the field-level detail: [AI Insight Alert](../reference/ai-insight-alert.md) and [AI Insight Share](../reference/ai-insight-share.md).
