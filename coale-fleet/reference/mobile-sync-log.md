---
title: Mobile Sync Log
order: 450
---

A Mobile Sync Log entry is one line in the audit trail of mobile activity: which user did what (login, master data sync, trip sync, telematics sync, dashboard load, and so on), from which device and address, whether it worked and how long it took.

![Mobile Sync Log form showing a sync_telematics entry with status error and its message](../images/mobile-sync-log-01-form.png)

- DocType: `Mobile Sync Log` (module Fleet Management), standard.
- Naming: `field:sync_id`.
- Title field: `sync_id`.
- Track changes: yes.
- Linked DocTypes: User.

The document name is the **Sync ID**. The DocType is read-only for every role.

## Controller behaviour

| Event | What happens |
|---|---|
| Validate | If **Sync ID** is empty a 16-character id is generated (the name is taken from the field first, so insert entries with the id filled). If **Processing Time** is empty and a **Timestamp** exists, it is set to `0.0` |
| Before save | **Timestamp** defaults to the current time |
| On update | When **Status** is `error` and **Error Message** is filled, the text `Mobile sync error: <message>` is written to the Error Log under the title `Mobile Sync Error` |

Open the [Error Log](../administration/logs.md) and filter on the title `Mobile Sync Error` to see the entries a log record raised.

## How entries are written

The whitelisted method `log_mobile_sync_event(event_type, event_data, device_info)` creates an entry for the signed-in user, with the time and request IP. On the documentation site the call returned `{"success": false, "error": "Sync ID is required"}` and stored nothing, because the method does not supply a **Sync ID** and the name comes from that field. The entries on the site were therefore inserted directly.

The other mobile endpoints (login, master data, trips, telematics, dashboard) do not write sync log entries themselves.

## Retention

The daily job `cleanup_mobile_sessions` deletes entries whose creation date is older than 30 days. See [Scheduled jobs](../administration/scheduled-jobs.md).

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Sync ID | `sync_id` | Data | Yes | Unique log entry id and the document name. Unique. |
| Event Type | `event_type` | Select | Yes | Kind of mobile event that was logged. Options: `login`, `logout`, `sync_master`, `sync_trips`, `sync_telematics`, `create_trip`, `update_trip`, `upload_attachment`, `dashboard`. |
| User | `user` | Link |  | User who triggered the event. Links to User. |
| Device Info | `device_info` | Text |  | Description of the device. |
| Event Data | `event_data` | Text |  | Details of the event, as text (normally JSON). |
| Timestamp | `timestamp` | Datetime | Yes | When the event happened. Default `Now`. |
| IP Address | `ip_address` | Data |  | IP address of the request. |
| Status | `status` | Select |  | Outcome of the event. Options: `success`, `error`. Default `success`. |
| Error Message | `error_message` | Text |  | Error text when the status is `error`. |
| Processing Time (ms) | `processing_time` | Float |  | Time taken to process the event, in milliseconds. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| Fleet Manager | Yes |  |  |  |  |  | Yes | Yes |
| System Manager | Yes |  |  |  |  |  | Yes | Yes |

## See also

- [Mobile Session](mobile-session.md) and [Mobile Sync Queue](mobile-sync-queue.md)
- [Mobile app and offline sync](../workflows/mobile-offline-sync.md)
- [API reference](../administration/api-reference.md)
