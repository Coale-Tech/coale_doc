---
title: MCP servers
order: 70
---

A `Nakhoda MCP Server` record registers a Model Context Protocol server, either a local process (Stdio) or a remote endpoint (Streamable HTTP). The intent is to give the analyst agent extra tools. In the code at HEAD you can register a server and test the connection, and nothing more.

## What works and what does not

| Action | Status |
|---|---|
| Register a server (`/app/nakhoda-mcp-server`) | Works |
| `test_connection` document method | Works. Runs the saved record and reports the tools found. There is no button for it |
| Offer the server's tools to **Ask** | **Not wired.** See below |
| Offer them to dashboard chat | **Not wired** |

> **Unverified / code mismatch:** The plugin runner `agent/plugins.py` (`run`, `enabled_servers`, `list_tools`, `resume_elicitation`) is not called by the live Ask path (Flow), by `converse`, by `manager`, or by any API method or SPA code. Only `test_connection` uses it. Frappe's Flow has no MCP DocType, so registered servers are never offered to Ask. The `Settings.vue` source comment says the MCP configuration is not exposed in the SPA. Treat the feature as groundwork.

## Register a server

1. Open `/app/nakhoda-mcp-server/new`. Only `System Manager` and `Nakhoda Admin` have access (read, write, create and delete).
2. Fill in:

   | Field | Notes |
   |---|---|
   | `title` | Name shown in lists |
   | `space` | Required link to a `Nakhoda Space` |
   | `enabled` | Whether the server is considered active |
   | `description` | Free text |
   | `transport` | Required: **Stdio** or **Streamable HTTP** |
   | `command` | Required for Stdio. The program to start |
   | `args` | One argument per line |
   | `url` | Required for Streamable HTTP |
   | `timeout_seconds` | How long to wait for the server |

3. Save. Validation errors: "Command is required for a Stdio server." and "URL is required for a Streamable HTTP server."

The read-only fields `status` (Untested, Reachable or Unreachable), `last_checked` and `last_error` are set by the test.

## Test the connection

1. Call the document method `test_connection` on the saved record (for example `POST /api/method/run_doc_method` with `dt` `Nakhoda MCP Server`, `dn` the record name and `method` `test_connection`). The DocType has no **Test connection** button in Desk. The method is whitelisted and needs write permission on the record plus the `System Manager` or `Nakhoda Admin` role.
2. The server is started (Stdio) or called (HTTP). The asking user id is passed as environment variable `NAKHODA_ASKER` for Stdio, or header `X-Nakhoda-Asker` for HTTP.
3. On success the record shows `Reachable`, and the message reads "Connected. {0} tool(s) found."
4. On failure `status` becomes `Unreachable` and `last_error` holds the reason.

## Security notes

A Stdio server runs a program on the bench host as the Frappe user. That is why only administrators can create these records. Do not point `command` at anything you would not run yourself on the server.
