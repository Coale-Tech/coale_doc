---
title: Search
order: 150
---

Search (sidebar **Explore**, route `/nakhoda/search`, header "Search dashboards") finds metrics, alerts and trends across the dashboards by keyword. Use it when you know the term, such as "overdue" or "stockout", but not which dashboard holds it.

## Controls

The subtitle reads "Find metrics, alerts and trends by keyword". Filters:

| Filter | Options |
|---|---|
| Dashboards | All dashboards, or one of the searchable ones (`SEARCH_DASHBOARD_OPTIONS`) |
| Time | All time, This week, This month, This quarter, This year |
| Categories | Key metrics, Alerts and issues, Recommendations, Trends, Summaries, Departments |
| Priority | All, Medium and others |

The results show the stats "Dashboards searched" and "Categories found". Each card has **Save to favorites** and **Go to result**. A section "Explore related dashboards" suggests navigation. With nothing found: "No results found". Dashboards the backend cannot search are marked `searchable: false` in the sidebar data.

## How it works

`nakhoda.api.intelligence.search.perform_cross_dashboard_search(query, filters, context)` matches keywords with `frappe.get_list`, so the search is permission-aware. There is no machine learning. It returns `search_results` (`results.top_results`, `by_category`, `navigation`), an `agent_response` and `navigation_recommendations`. Related methods: `get_search_suggestions(partial_query, context)`, search history, favourites and `get_cross_dashboard_navigation`.

## Permissions

`check_permission` refuses a caller who can read none of the searchable domains. Each domain is gated separately by `_user_can_see_domain`, so you only get results from domains you may read.

> **Unverified:** the keyword list per category and the priority levels beyond Medium were not read.
