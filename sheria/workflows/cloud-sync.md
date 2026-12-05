---
title: Cloud sync
order: 110
---

Cloud sync copies a matter's documents from Sheria to an external cloud storage account that the firm or its client already uses: SharePoint, OneDrive, Dropbox or Google Drive. It is a one-way copy of files (Sheria to the cloud), organised in one remote folder per case. A [Cloud Storage Connection](../reference/cloud-storage-connection.md) holds the connection; you connect it once through the provider's OAuth consent screen and then trigger a sync per case.

**Goal:** have a current copy of one case's documents in the firm's cloud storage.

**Who does it:** a System Manager or Legal Admin creates the connection. A Lawyer can edit a connection and trigger a sync for cases they can read.

> Sync uploads real client documents to a third-party service. Only connect storage that the firm is entitled to use for client material, and only enable **Sync Enabled** on connections you intend to use.

## What it does and does not do

- It uploads each file in the case's Drive folder, plus files attached to the Legal Case, into `<Root Folder Path>/<case ID>/` on the provider.
- It does not download, delete or two-way sync. Changes made in the cloud are not brought back. Google Drive has read-only helper methods to list remote files and changes (`list_remote_files`, `list_remote_changes`); no other provider has them.
- There is no Desk button for connecting or syncing and no scheduled run (details under "Scheduling"). It is started through whitelisted API methods, so it is an administrator or integration task.

## Before you start

- A user with access to the provider's developer console to register an OAuth application. Copy the **Client ID** and **Client Secret**. For Microsoft (SharePoint, OneDrive) also note the **Tenant ID** (a GUID, or `common`).
- Register this redirect (callback) URL in the provider's app, with your real site address:

  ```
  https://yoursite.example.com/api/method/sheria.cloud_sync.oauth.oauth_callback
  ```

- Permissions requested from the user at consent time: Microsoft `offline_access Files.ReadWrite.All`; Google Drive `drive.file` (only files the app creates); Dropbox offline access (a refresh token).
- Case files that are not in Drive or attached to the case are not synced. See [Document intelligence and Drive](document-intelligence-and-drive.md).

## Steps

### 1. Create the connection

Call `sheria.cloud_sync.api.connect_provider` as a logged-in user with write permission on Cloud Storage Connection (for example with an API key and secret):

```
POST https://yoursite.example.com/api/method/sheria.cloud_sync.api.connect_provider
Authorization: token <api_key>:<api_secret>
Content-Type: application/json

{
  "provider": "SharePoint",
  "client_id": "<application id>",
  "client_secret": "<application secret>",
  "tenant_id": "<tenant guid or common>",
  "root_folder_path": "/Sheria Case Files",
  "connection_name": "Firm SharePoint"
}
```

`tenant_id` is required for SharePoint and OneDrive and ignored for Dropbox and Google Drive. `root_folder_path` defaults to `/Sheria Case Files`. If `connection_name` is omitted a name such as `SharePoint a1b2c3` is generated. Calling the method again with the same `connection_name` updates the connection and resets it to `Not Connected`.

The response contains the connection name and an `authorization_url`. You can also create or edit the record in Desk (Cloud Storage Connection list) and then request a new URL with `sheria.cloud_sync.oauth.get_authorization_url` (parameter `connection_name`); Client ID must be filled first or it fails with `Client ID is required before requesting authorization`.

![A new connection that has not been authorised](../images/cloud-storage-connection-03-form-not-connected.png)

### 2. Authorise

1. Open `authorization_url` in a browser where the person who owns the cloud account is signed in, and approve the access.
2. The provider redirects to the callback URL with a code. Sheria checks the single-use `state` value (valid for 10 minutes), exchanges the code for tokens and stores them encrypted. The status becomes `Connected`.

On a failure the callback page says why, and the connection moves to `Error` where applicable. See "Common errors".

### 3. Enable sync

Open the connection in Desk (`/desk/cloud-storage-connection/<name>`), tick **Sync Enabled** and save. `connect_provider` does not tick it, and a sync refuses to run while it is off.

![A connected connection with sync enabled](../images/cloud-storage-connection-02-form-connected.png)

### 4. Sync a case

Queue a sync for one case with `sheria.cloud_sync.api.trigger_sync`:

```
POST https://yoursite.example.com/api/method/sheria.cloud_sync.api.trigger_sync
Authorization: token <api_key>:<api_secret>
Content-Type: application/json

{ "legal_case_name": "CASE-2026-00345", "connection_name": "Firm SharePoint" }
```

You need read permission on the case and write permission on Cloud Storage Connection. The method returns at once with a job id; the copy runs in the default queue with a 15 minute limit.

For each file the job creates the remote folders if missing and uploads the file, one at a time. A failed file is logged and the others continue.

### 5. Check the result

`sheria.cloud_sync.api.sync_status` (parameter `connection_name`) returns the status, status message and last sync time. In Desk the same appear on the connection form: **Status Message** reads `Synced N files; M failed` and **Last Synced** shows the time.

![Connection list](../images/cloud-storage-connection-01-list.png)

## Provider behaviour

| Provider | Upload method | Limit | Re-running a sync |
|---|---|---|---|
| SharePoint and OneDrive | Microsoft Graph simple upload | 4 MiB per file | Replaces the file with the same name. |
| Google Drive | Multipart upload to Drive API v3 | 5 MiB per file | Uploads the files again. |
| Dropbox | Dropbox upload with `mode: overwrite` | None enforced by Sheria | Overwrites the file at the same path. |

Files over the limit fail with a message naming the limit and are counted in `M failed`. Folder names are the case ID, so the case's party names do not appear in the remote path. Path segments `.` and `..` are removed from the configured root path.

Access tokens are refreshed automatically before they expire (with a 120 second margin). If a refresh fails the connection goes to `Error` with the reason in **Status Message**; run the authorisation again (step 2).

## Scheduling

To sync on a schedule, add a Scheduled Job Type pointing at `sheria.cloud_sync.sync_engine.sync_all_enabled_connections`, or call `trigger_sync` from your own integration. See [Scheduled jobs](../administration/scheduled-jobs.md).

## Verify

1. After step 2 the connection shows `Connected`.
2. After step 4, **Status Message** shows `Synced N files; 0 failed` and a folder named after the case ID exists under the root folder in the provider's web interface, containing the files.

## Common errors

| Message | Cause | Fix |
|---|---|---|
| `Tenant ID is required for SharePoint` (or OneDrive) | Missing `tenant_id`. | Supply the tenant GUID or `common`. |
| `Client ID is required before requesting authorization` | Client ID empty. | Fill it in. |
| `Missing OAuth code or state` | The callback was opened without parameters. | Start again from step 1. |
| `Invalid OAuth state: no matching Cloud Storage Connection` | The state expired (10 minutes) or was already used. | Request a fresh authorisation URL. |
| `Token endpoint rejected the code (HTTP <code>)` | Wrong secret, redirect URL not registered, or an expired code. | Check the app registration; the redirect URL must match exactly. |
| `<connection> is not sync-enabled` | **Sync Enabled** is off. | Tick it. |
| `<connection> is not Connected (status: <status>)` | Never authorised, or an `Error` state. | Run step 2 again. |
| `No refresh token stored for <connection>; reconnect via OAuth` | The provider did not issue a refresh token. | Reconnect; for Google and Dropbox the code requests offline access. |
| `Synced N files; M failed` with M > 0 | Files over the size limit or a provider error. | See the Error Log for the file names. |

> **Requires external service configuration:** an app registration with the provider, with its client ID and secret.

## Related pages

- [Cloud Storage Connection](../reference/cloud-storage-connection.md)
- [Document intelligence and Drive](document-intelligence-and-drive.md)
- [API reference](../administration/api-reference.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [Troubleshooting](../administration/troubleshooting.md)
