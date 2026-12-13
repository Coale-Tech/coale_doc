---
title: Nakhoda MCP Server
order: 25
---

A **Nakhoda MCP Server** registers a third-party Model Context Protocol server against a [Nakhoda Space](nakhoda-space.md), so that its tools can be offered to the agent for questions asked in that space. The record stores how to reach the server (a local command, or a URL) and the result of the last connection test.

Because a `Stdio` server is a command that runs on the bench host, the DocType is restricted to administrators.

> **Unverified:** In the code at this revision, the only caller of `agent/plugins.py` outside the module itself is **Test Connection** on this DocType. I found no call that offers a registered server's tools during a live question (`agent/manager.py` and `agent/thread.py` do not import it). Registering a server therefore lets you test it, and the plugin runtime is in place, but I could not confirm that an enabled server is used when a question is answered. Check on a running site before describing it as live.

## Fields

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| Title | `title` | Data | Yes | Display name; the title field. |
| Space | `space` | Link (Nakhoda Space) | Yes | The space this server belongs to. A server is only considered for questions asked in its own space; with no space, none apply. |
| Enabled | `enabled` | Check | No | Default `1`. A disabled server is skipped. The field description says a newly registered server is off by default; the stored default is on. |
| Description | `description` | Small Text | No | What the server provides. |
| Transport | `transport` | Select | Yes | Options: `Stdio`, `Streamable HTTP`. Default `Stdio`. |
| Command | `command` | Data | Conditional | The executable to launch. Shown and required when `transport` is `Stdio`. |
| Arguments | `args` | Small Text | No | One argument per line; blank lines are dropped. Shown when `transport` is `Stdio`. |
| URL | `url` | Data | Conditional | The MCP endpoint. Shown and required when `transport` is `Streamable HTTP`. |
| Timeout (Seconds) | `timeout_seconds` | Int | No | Default `10`. Client session timeout; `0` or blank falls back to 10. |
| Status | `status` | Select | No | Read-only. Options: `Untested`, `Reachable`, `Unreachable`. Default `Untested`. Set by Test Connection. |
| Last Checked | `last_checked` | Datetime | No | Read-only. |
| Last Error | `last_error` | Small Text | No | Read-only. The failure from the last test. |

Layout: a **Transport** section (command, arguments, URL, timeout) and a **Status** section.

## Naming and type

- DocType: `Nakhoda MCP Server` (module Nakhoda), standard, not submittable.
- Naming: the DocType has no `autoname`, so Frappe's default (a hash) applies. Rename is allowed; title field is `title`.
- Linked DocTypes: `Nakhoda Space`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |

Both roles also have email, export, print, report and share. `Nakhoda User` has no access. This is deliberate: `command` and `url` are trusted as written, and a `Stdio` command runs as the bench user without a sandbox. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

### Validation

| Message | When |
|---|---|
| `Command is required for a Stdio server.` | `transport` is `Stdio` and `command` is blank. |
| `URL is required for a Streamable HTTP server.` | `transport` is `Streamable HTTP` and `url` is blank. |

### Test Connection

`test_connection` is a whitelisted method on the document. It requires the System Manager or Nakhoda Admin role and write permission on the record. It reloads the **saved** record, so unsaved edits are not tested: save first. It then connects as the logged-in user and lists the server's tools.

| Outcome | Result |
|---|---|
| Success | `status` becomes `Reachable`; the message is `Connected. {0} tool(s) found.` with the tool count. |
| Failure | `status` becomes `Unreachable` and `last_error` holds the message. The method does not raise, so the form shows the stored error instead of a pop-up. |

`last_checked` is updated either way, without changing the record's modified time.

### Identity passed to the server

The plugin runtime passes the asking user to the server so that the server can apply that user's permissions: as the environment variable `NAKHODA_ASKER` for `Stdio`, and as the HTTP header `X-Nakhoda-Asker` for `Streamable HTTP`. Whether a server honours that value is the server author's responsibility.

## Related pages

[Nakhoda Space](nakhoda-space.md), [Roles and permissions](../getting-started/roles-and-permissions.md), [Reference](README.md).
