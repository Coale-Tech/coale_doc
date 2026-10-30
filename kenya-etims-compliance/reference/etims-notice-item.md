---
title: eTIMS Notice Item
order: 210
---

# eTIMS Notice Item

eTIMS Notice Item is a child table (`istable: 1`). It is the **Notices** table (`notices`) on **eTIMS Code Information**, in section **3. Notice Search**. It has no permissions of its own and no list view.

## Fields

It has the same six fields as [eTIMS Notice](etims-notice.md):

| Label | Fieldname | Type |
|---|---|---|
| Notice Number | `notice_number` | Data |
| Title | `title` | Small Text |
| Contents | `contents` | Long Text |
| Detail URL | `detail_url` | Data |
| Registration Name | `registration_name` | Data |
| Registration Date and Time | `registration_date_and_time` | Datetime |

## Behaviour

- **Search Notice** (`noticeSearchReq`) first empties the table and saves. It then appends one row for each returned notice whose number is not already in any eTIMS Notice Item row (`check_if_notice_exists`), saving after each append.
- The standalone [eTIMS Notice](etims-notice.md) records are the lasting copy. The table holds only the result of the last search.

> **Unverified:** not exercised (production device, no KRA calls made).

## Related pages

- [eTIMS Notice](etims-notice.md)
