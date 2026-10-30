---
title: eTIMS Notice
order: 200
---

# eTIMS Notice

eTIMS Notice stores notices that KRA publishes to taxpayers through the OSCU/VSCU API (`selectNoticeList`). Each notice is one record, named after the KRA notice number.

![eTIMS Notice list with one KRA notice](../images/etims-notice-01-list.png)

## At a glance

| Property | Value |
|---|---|
| Naming | `format:{notice_number}` |
| Allow rename | Yes |
| Default sort | `modified` descending |
| Submittable | No |
| Controller | `eTIMSNotice(Document)`, empty |
| Form script | `etims_notice.js`, entirely commented out |
| Desk URL | `/app/etims-notice` |

## Fields

| Label | Fieldname | Type | In list view | KRA source key |
|---|---|---|---|---|
| Notice Number | `notice_number` | Data | Yes | `noticeNo` (Code Information) / `ntcNo` (scheduler) |
| Title | `title` | Small Text | Yes | `title` |
| Contents | `contents` | Long Text | No | `cont` |
| Detail URL | `detail_url` | Data | No | `dtlUrl` |
| Registration Name | `registration_name` | Data | Yes | `regrNm` |
| Registration Date and Time | `registration_date_and_time` | Datetime | No | `regDt` |

## Permissions

| Role | Create | Read | Write | Delete |
|---|---|---|---|---|
| System Manager | Yes | Yes | Yes | Yes |
| Sales User | Yes | Yes | Yes | Yes |
| eTIMS Administrator | Yes | Yes | Yes | Yes |
| eTIMS Manager | Yes | Yes | Yes | Yes |
| eTIMS Auditor | No | Yes | No | No |

## How notices arrive

1. **Manually, from eTIMS Code Information.** In section **3. Notice Search**, set **Start Search From** (`notice_date_and_time`) and click **Search Notice**. `noticeSearchReq` checks `can_sync_to_etims`, clears the **Notices** table, calls `KRAClient().post("selectNoticeList", {"lastReqDt": ...})`, then creates or updates one eTIMS Notice per notice (`create_notice_record`). It also appends rows to the [eTIMS Notice Item](etims-notice-item.md) table. On failure it logs `eTIMS: Notice Search failed` to the Frappe Error Log and returns `Oops Bad Request!`.
2. **By the scheduler.** The `fetch_kra_notices` task in `tasks.py` calls the same endpoint and fills only notice number, title, contents and detail URL. See [Scheduled jobs](../administration/scheduled-jobs.md).

> **Unverified:** not exercised. The only active device on this site is in Production, so no KRA call was made. The one notice on the site, *eTIMS Enhancements February 2025*, was already there.

## Related pages

- [eTIMS Notice Item](etims-notice-item.md)
- [Notifications](../administration/notifications.md)
- [KRA client](../developer/kra-client.md)
