---
title: Cloud Storage Connection
order: 320
---

A **Cloud Storage Connection** holds the credentials and state for one external storage account (SharePoint, OneDrive, Dropbox or Google Drive) that case files can be copied to. It stores the OAuth application details, the encrypted tokens obtained after the firm authorises access, whether syncing is switched on and the result of the last sync. The sync procedure is in [Cloud sync](../workflows/cloud-sync.md).

**Module:** Cloud Sync. **Kind:** standard DocType, no workflow, no child tables.

![Cloud Storage Connection list view](../images/cloud-storage-connection-01-list.png)

![Cloud Storage Connection form, connected](../images/cloud-storage-connection-02-form-connected.png)

![Cloud Storage Connection form, not yet connected](../images/cloud-storage-connection-03-form-not-connected.png)

The records shown are sandbox data with placeholder identifiers and a placeholder secret. No provider was contacted.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Provider | `provider` | Select | Yes | `SharePoint`, `OneDrive`, `Dropbox` or `Google Drive`. SharePoint and OneDrive both use Microsoft Graph. |
| Connection Name | `connection_name` | Data | Yes | Unique; it becomes the record name. |
| Client ID | `client_id` | Data | Yes | Application (client) ID of the OAuth app you registered with the provider. |
| Tenant ID (Microsoft Graph) | `tenant_id` | Data | No | Azure AD tenant GUID or `common`. Shown only for SharePoint and OneDrive, where it is required to start authorisation. |
| Root Folder Path | `root_folder_path` | Data | No | Folder in the remote storage under which case folders are created. Default `/Sheria Case Files`. |
| Sync Enabled | `sync_enabled` | Check | No | Default off. A sync refuses to run unless this is ticked. |
| Client Secret | `client_secret` | Password | Yes | The OAuth app's secret, stored encrypted. |
| Refresh Token | `refresh_token` | Password | No | Read-only. Filled automatically after a successful OAuth callback. |
| Access Token (short-lived) | `access_token` | Password | No | Read-only. Cached access token, renewed automatically. |
| Access Token Expires On | `access_token_expires_on` | Datetime | No | Read-only. A token is refreshed when fewer than 120 seconds remain. |
| Status | `status` | Select | No | Read-only. `Not Connected`, `Connected` or `Error`. Default `Not Connected`. |
| Status Message | `status_message` | Small Text | No | Read-only. The last outcome, for example `Synced 4 files; 0 failed`, or the reason for an error. |
| Last Synced | `last_synced` | Datetime | No | Read-only. Set at the end of each sync run. |

## Status

| Status | Set when |
|---|---|
| `Not Connected` | The record is new, or `connect_provider` has just created or refreshed it. **Status Message** then reads `Awaiting OAuth callback` until the user authorises. |
| `Connected` | The OAuth callback received a valid authorisation code and stored tokens. |
| `Error` | A token refresh failed (for example the provider revoked access, or no refresh token is stored). **Status Message** says `Refresh failed ...` or `No refresh token stored for <connection>; reconnect via OAuth`. Run the authorisation again. |

## Naming and type

- Naming: by field, `connection_name`.
- Not submittable. Track changes on. Cannot be created through Data Import.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Legal Admin | Yes | Yes | Yes |  | Yes |
| Lawyer | Yes | Yes |  |  |  |

A Lawyer can edit existing connections, including the secret fields' values, so give the role only where that is acceptable. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The DocType class has no code. All behaviour sits in the `sheria.cloud_sync` package:

- **There is no Connect or Sync button on this form.** The form text refers to a Connect action, but authorisation and sync are started through the whitelisted API methods `sheria.cloud_sync.api.connect_provider` and `sheria.cloud_sync.api.trigger_sync` (see [Cloud sync](../workflows/cloud-sync.md) and the [API reference](../administration/api-reference.md)).
- `connect_provider` creates or refreshes a connection and returns the provider's authorisation URL. It requires write permission on this DocType and, for SharePoint and OneDrive, a Tenant ID (`Tenant ID is required for {0}`).
- Requesting an authorisation URL without a Client ID fails with `Client ID is required before requesting authorization`.
- The callback (`sheria.cloud_sync.oauth.oauth_callback`, open to guests because the provider redirects the browser to it) validates a single-use `state` value that expires after 10 minutes. It can fail with `Missing OAuth code or state`, `Invalid OAuth state: no matching Cloud Storage Connection` or `Token endpoint rejected the code (HTTP <code>)`.
- A sync fails fast with `... is not sync-enabled` or `... is not Connected (status: <status>)`.

## Related pages

- [Cloud sync](../workflows/cloud-sync.md)
- [Document intelligence and Drive](../workflows/document-intelligence-and-drive.md)
- [Scheduled jobs](../administration/scheduled-jobs.md)
- [Legal Case](legal-case.md)
