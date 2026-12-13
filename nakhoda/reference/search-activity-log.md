---
title: Search Activity Log
order: 230
---

A **Search Activity Log** row records one search made in the cross-dashboard search: who searched, what they typed, how many results came back and which dashboard domains were searched. The search page reads the same rows back as the user's search history. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing history survives the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `SEARCHLOG-.YYYY.-.#####`. |
| User | `user` | Link (User) | | Who searched. Defaults to the session user on insert. Indexed, shown in the list and a standard filter. |
| Query | `query` | Data | Yes | The text that was searched. Shown in the list. |
| Results Count | `results_count` | Int | | Number of results returned. |
| Domains Searched | `domains_searched` | Data | | Comma-separated dashboard domain ids the search matched against. |
| Timestamp | `timestamp` | Datetime | | When the search ran. Defaults to the insert time. Indexed, shown in the list and a standard filter. |

## Naming and type

- DocType: `Search Activity Log`, module Nakhoda, standard.
- Naming: by naming series, `SEARCHLOG-.YYYY.-.#####`.
- Track changes: no.
- Linked DocTypes: `User`.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes | | | | |
| Insights User | Yes | | | | |
| System Manager | Yes | Yes | Yes | Yes | Export, Report |

No row has an owner restriction, so a holder of a read role sees everyone's searches in the Desk list. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

`before_insert` sets `user` to the session user and `timestamp` to now when they are empty. There is no validation and no user-visible error message.

## Who creates and reads the records

- **Write.** `CrossDashboardSearchService._record_search_activity` (`nakhoda/intelligence/cross_dashboard_search.py`) inserts a row after each search, with permissions ignored. It does nothing if the table does not exist, and any error is logged rather than raised, so a logging failure never breaks the search.
- **Read.** `get_search_history` (endpoint `nakhoda.api.intelligence.search.get_search_history`, `limit` default 20) returns the current user's rows (`query`, `results_count`, `timestamp`, `domains_searched`), newest first. The user is always taken from the session; the endpoint takes no user argument, so one user cannot request another's history. If the table does not exist it returns an empty list.

## Related pages

- [Search Favorite](search-favorite.md)
- [Reference overview](README.md)
