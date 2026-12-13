---
title: Notebooks
order: 80
---

The notebook kernel runs Python cells for administrators in a disposable, network-less Docker container. It exists so that an analyst can do work the pipeline grammar cannot (ad hoc pandas, scikit-learn, statsmodels) without giving that code a path to your server's files or network.

> **Unverified:** In the code at HEAD the only entry point is the whitelisted method `nakhoda.api.notebooks.run_cells`. No screen in the `/nakhoda` app was found that calls it. The older Desk DocType `Insights Notebook` (autoname `NB-####`, with a `title` field) is separate: its permissions are `Nakhoda Intelligence`, `System Manager` and `Insights User`, each with read, write, create and delete.

## Before you start

| Need | Detail |
|---|---|
| Role | `Nakhoda Admin` or `System Manager`. Running arbitrary code is administrator-only even though the kernel is sandboxed |
| Docker | The bench host must have a working `docker` command and the notebook kernel image built from `docker/notebook_kernel/Dockerfile` |
| No network | The container has `--network none`; nothing can reach the internet or your database |

## Run cells

Call `nakhoda.api.notebooks.run_cells(cells)` with an ordered list of code strings (a list or its JSON text).

- Cells run in order against one fresh kernel, so variables set in cell 1 are visible in cell 2.
- State does not persist between calls. Re-send every cell you want live each time; Frappe has several workers and no session affinity.
- A cell that raises does not stop later cells.
- A trailing bare expression is returned as `result`, like a REPL: ending a cell with `df.head()` returns its `repr`.

Each cell returns `stdout`, `stderr`, `result` and `error` (the formatted traceback, or `None`).

## What the container allows

| Control | Setting |
|---|---|
| Network | None |
| Root filesystem | Read-only; only a `noexec` tmpfs at `/tmp` is writable |
| Capabilities | All dropped; `no-new-privileges` set |
| Host mounts | None. No `-v` or `--mount` is ever passed |
| Process, memory and CPU limits | Applied at `docker run` time |
| User | Non-root |

Installed libraries: pandas, numpy, scikit-learn, statsmodels, scipy. There is no plotting library.

## The audit record

Every call writes a `Nakhoda Notebook Run` row, even when Docker is missing:

| Field | Content |
|---|---|
| `user`, `session` | Who ran it, and a random 16-character session id |
| `cell_count`, `code`, `results` | What was sent and returned |
| `status` | `ok`, `error` or `unavailable` |
| `error`, `duration` | First cell error, and seconds |

Permissions: `System Manager` and `Nakhoda Admin` can read the log. `unavailable` means Docker is missing or unreachable.

## Errors

| Dialog title | Meaning and fix |
|---|---|
| Notebook kernel unavailable | Docker is not installed, not running, or the image is missing. The kernel is never silently replaced by in-process execution |
| Notebook kernel error | The container started but the kernel protocol failed |
| Not permitted | Your user is not a `Nakhoda Admin` or `System Manager` |
