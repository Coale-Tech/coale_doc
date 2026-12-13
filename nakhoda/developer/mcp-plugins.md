---
title: MCP plugin interface
order: 70
---

Nakhoda lets an administrator attach external tools to a **space** by registering an MCP (Model Context Protocol) server. The server runs outside Nakhoda's process; Nakhoda talks to it over MCP and passes it the identity of the user who asked. There is no in-process plugin hook: the repository's contributing rules say that adding one needs the rule reopened. This page describes the interface and the three gates that keep an external server from widening anyone's access.

The code is `nakhoda/agent/plugins.py`, and the DocType is **Nakhoda MCP Server** (`nakhoda_mcp_server`). It uses the `agents` (OpenAI Agents) and `mcp` Python SDK packages.

> **Current status.** In this version, `plugins.run()` and `plugins.resume_elicitation()` are not called from any production module. The only production use of the plugin code is the **Test connection** button on **Nakhoda MCP Server**, which lists the server's tools (`plugins._list_tools_live`). The plugin path is defined and tested but not yet wired into Ask or the thread loop.

## The registration record

| Field | Meaning |
|---|---|
| `title` | Name. |
| `space` | The **Nakhoda Space** the server serves. A space with no enabled servers returns `no_tools` without calling a model. |
| `enabled` | Default 1. |
| `description` | Free text. |
| `transport` | `Stdio` or `Streamable HTTP`. |
| `command`, `args` | Stdio: the executable and its arguments, one per line. Required for Stdio: `Command is required for a Stdio server.` |
| `url` | Streamable HTTP: the endpoint. Required: `URL is required for a Streamable HTTP server.` |
| `timeout_seconds` | Default 10. |
| `status` | `Untested`, `Reachable` or `Unreachable`; set by the connection test. |
| `last_checked`, `last_error` | Result of the last test. |

Permissions: `System Manager` and `Nakhoda Admin` have full rights; nobody else has any. The whitelisted document method `test_connection` additionally calls `frappe.only_for(["System Manager", "Nakhoda Admin"])` and requires write permission, probes the **saved** record (not unsaved edits), and returns `{status, message}`; success is `Connected. {0} tool(s) found.`

## The three gates

### Gate A: the asker's identity reaches the server

A plugin must be able to apply its own authorisation per user. Nakhoda passes the asking user's name as the environment variable `NAKHODA_ASKER` for Stdio servers, and as the HTTP header `X-Nakhoda-Asker` for Streamable HTTP servers.

### Gate B: the tool list is cached per user

The SDK's `cache_tools_list` is always off. Nakhoda keeps its own cache, `nakhoda:mcp:tools:{server}:{user}`, with a 300 second lifetime. Because the key includes the user, a server that exposes different tools to different people never leaks one user's tool list to another.

### Gate C: elicitation (MRTR)

A server may stop and ask the user for input (an "elicitation") before it can continue.

| Behaviour | Value |
|---|---|
| Handled mode | Form-mode elicitation only. |
| Sampling and roots requests | Declined with MCP error code `-32000`, message `plugin requested a capability Nakhoda does not offer`. |
| Result | `PluginResult.status = "needs_elicitation"`, with `origin = "PLUGIN"` so the UI can show where the question came from. |
| Pending lifetime | `_ELICIT_TTL = 600` seconds. |
| Round limit | `_MAX_INPUT_ROUNDS = 10`; beyond that: `exceeded 10 MRTR rounds`. |
| Resume | `resume_elicitation`. Only the user who was asked can resolve it. A missing or expired pending item: `elicitation expired or not found`. |
| Turn limit | `DEFAULT_MAX_TURNS = 4`. |

`PluginResult.status` is one of `ok`, `needs_elicitation`, `no_tools`, `error`. Other errors: `PluginError("{name} not connected")` and `{doc.name}: unknown transport ...`.

## Writing a plugin server

1. Build a standard MCP server, over stdio or Streamable HTTP, in any language.
2. Read the asking user from `NAKHODA_ASKER` or `X-Nakhoda-Asker`, and authorise every call against your own system for that user. Nakhoda does not vouch for the value beyond passing it.
3. Return tools that need no sampling or roots; those are declined.
4. If you need input from the user, use form-mode elicitation and expect a resume within 10 minutes.
5. In Nakhoda, create a **Nakhoda MCP Server** attached to a space, save it, and press **Test connection**.

An external server is code the administrator chose to run, as the web worker's operating-system user for Stdio. Treat registration like installing software.
