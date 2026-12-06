---
title: Mobile Sync Queue
order: 440
---

A Mobile Sync Queue entry is one change made on a mobile device while offline (create, update, delete or sync) that is waiting to be applied on the server, with its payload, priority, status and retry count.

![Mobile Sync Queue form showing an entry with a retry count of one and an error message](../images/mobile-sync-queue-01-form.png)

- DocType: `Mobile Sync Queue` (module Fleet Management), standard.
- Naming: `field:queue_id`.
- Title field: `queue_id`.
- Track changes: yes.
- Linked DocTypes: User.

The document name is the **Queue ID**. All roles with access have read-only permission, so entries are written by the API or a client, not typed in the Desk.

## Controller behaviour

| Event | What happens |
|---|---|
| Validate | If **Queue ID** is empty a 16-character id is generated (the name is taken from the field before validation, so insert new entries with the id filled). **Created At** defaults to the current time |
| On update, status `completed` | **Processed At** is set to the current time when it is empty |
| On update, status `failed` and **Retry Count** below 3 | The in-memory document is changed back to `pending` and **Retry Count** is raised by one. The change is not saved again, so the stored entry stays `failed` with its old retry count until another save happens |

## The daily queue job

`process_mobile_sync_queue` runs once a day. It takes up to 100 entries with the status `pending`, oldest first, and for each entry:

1. The job only has handlers for the operation names `trip_create` and `trip_status_update`. The **Operation Type** options of this DocType are `create`, `update`, `delete` and `sync`, so no entry matches a handler.
2. It then sets the status to `completed` for every entry it read, without setting **Processed At**.
3. If handling an entry raises an error (possible only for the two handled operation names), the entry is set to `failed` and the text goes to **Error Message**.

The practical effect is that pending entries are marked `completed` by the next daily run without the change being applied. [Scheduled jobs](../administration/scheduled-jobs.md) lists the run times and how to start the job by hand.

The same schedule includes `cleanup_mobile_sessions`, which deletes entries in status `completed` or `failed` that were created more than 14 days ago. Entries still `pending` are never deleted.

## Creating entries

The bundled mobile API has no endpoint that inserts queue entries, and the web SPA contains no offline queue. The entries on the documentation site were inserted directly. See [Mobile app and offline sync](../workflows/mobile-offline-sync.md).

> **Unverified:** how a mobile client fills the queue and the payload layout it uses were not observed; only the DocType and the server jobs exist in this application.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Queue ID | `queue_id` | Data | Yes | Unique queue entry id and the document name. Unique. |
| User | `user` | Link | Yes | User who produced the change. Links to User. |
| Operation Type | `operation_type` | Select | Yes | Kind of change waiting to be applied. Options: `create`, `update`, `delete`, `sync`. |
| DocType | `reference_doctype` | Data | Yes | DocType the change applies to. |
| DocName | `docname` | Data |  | Name of the document the change applies to. |
| Data | `data` | Text |  | The payload of the change, as text (normally JSON). |
| Status | `status` | Select |  | Processing state of the entry. Options: `pending`, `processing`, `completed`, `failed`. Default `pending`. |
| Priority | `priority` | Select |  | Relative priority of the entry. Options: `low`, `normal`, `high`, `critical`. Default `normal`. |
| Created At | `created_at` | Datetime | Yes | When the change was queued on the device. Default `Now`. |
| Processed At | `processed_at` | Datetime |  | Time the entry was completed. Set on save when the status is `completed`. |
| Retry Count | `retry_count` | Int |  | Number of automatic retries already used. Default `0`. |
| Error Message | `error_message` | Text |  | Reason the last attempt did not succeed. |
| Device ID | `device_id` | Data |  | Identifier of the device that queued the change. |
| Sync Version | `sync_version` | Data |  | Version of the sync protocol or client data the change was made against. |

## Permissions

| Role | Read | Write | Create | Submit | Cancel | Delete | Export | Report |
|---|---|---|---|---|---|---|---|---|
| Fleet Manager | Yes |  |  |  |  |  | Yes | Yes |
| System Manager | Yes |  |  |  |  |  | Yes | Yes |

## See also

- [Mobile Session](mobile-session.md) and [Mobile Sync Log](mobile-sync-log.md)
- [Mobile app and offline sync](../workflows/mobile-offline-sync.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
