---
title: Search Favorite
order: 240
---

A **Search Favorite** is a search a user saved in the cross-dashboard search so they can run it again. It stores the user, the query text and an optional title. The DocType came from the earlier Coale Insights fork; its name and fields are kept so existing favourites survive the move, and only its module changed to Nakhoda.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Naming Series | `naming_series` | Select | | Hidden. Options and default `SEARCHFAV-.YYYY.-.#####`. |
| User | `user` | Link (User) | | The owner. Defaults to the session user on insert. Indexed, shown in the list and a standard filter. |
| Query | `query` | Data | Yes | The saved search text. Shown in the list. |
| Title | `title` | Data | | A label for the favourite. The endpoint fills it with the query when no title is given; the SPA sends the clicked result's title. Shown in the list. |
| Created At | `created_at` | Datetime | | When it was saved. Defaults to the insert time. Shown in the list. |

## Naming and type

- DocType: `Search Favorite`, module Nakhoda, standard.
- Naming: by naming series, `SEARCHFAV-.YYYY.-.#####`.
- Track changes: no.
- Linked DocTypes: `User`.

## Permissions

| Role | Read | Write | Create | Delete | Other |
|---|---|---|---|---|---|
| Nakhoda Intelligence | Yes (own records only) | | Yes | Yes | |
| Insights User | Yes (own records only) | | Yes | Yes | |
| System Manager | Yes | Yes | Yes | Yes | Export, Report |

"Own records only" is Frappe's owner rule: the user sees and can delete only favourites they created. Nobody except a System Manager can edit a favourite. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

`before_insert` sets `user` to the session user and `created_at` to now when they are empty. There is no validation.

## Who creates the records

`save_search_favorite` (endpoint `nakhoda.api.intelligence.search.save_search_favorite`, POST, arguments `query` and optional `title`), called from the **Search dashboards** page in the SPA (the **Save to favorites** button on a result). The page sends the last search text as `query` and the title of the result you clicked as `title`. The endpoint refuses a caller who may read none of the searchable dashboard domains, then inserts a row for the session user (the user cannot be passed in), with `title` defaulting to the query and `created_at` set to now, ignoring DocType permissions. The response contains `status` `success` and the new `favorite_id`. If the table does not exist the endpoint answers `status` `not_available` with "Search favourites are not enabled on this site".

The app has no function that lists or deletes saved favourites, and the page only saves them. Review and remove favourites in the Desk list (**Search Favorite**).

> **Unverified:** whether anything outside the app reads these records back to the user.

## Related pages

- [Search Activity Log](search-activity-log.md)
- [Reference overview](README.md)
