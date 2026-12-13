---
title: Nakhoda Notebook Run
order: 45
---

A **Nakhoda Notebook Run** is the audit record of one execution of notebook cells in the sandboxed kernel: who ran which code, how many cells, what came back and how long it took. Notebook code is arbitrary code, so every run is logged, including the ones that failed or could not start.

Rows are written by `api/notebooks.py:_record` (permissions bypassed) when the whitelisted endpoint `run_cells(cells)` finishes. You do not create them by hand: the DocType is `in_create`, and every field is read-only.

## Fields

All fields are read-only.

| Field label | Fieldname | Type | Required | Description |
|---|---|---|---|---|
| User | `user` | Link (User) | Yes | Who ran the cells. |
| Session | `session` | Data | Yes | A hex token shared by the cells of one kernel call. |
| Cell Count | `cell_count` | Int | No | Number of cells run. |
| Code | `code` | Code (JSON) | No | The source of each cell, as a JSON array. |
| Results | `results` | Code (JSON) | No | One result per cell. Each carries `stdout`, `stderr`, `result` and `error`. |
| Status | `status` | Select | No | `ok`, `error` or `unavailable`. Default `ok`. |
| Error | `error` | Small Text | No | The first error recorded, when `status` is not `ok`. |
| Duration | `duration` | Float | No | Seconds. Precision 3. |

Layout: the main section, and a **Result** section.

> **Unverified:** The DocType's own description of `results` lists only `stdout`, `result` and `error`; the code also stores `stderr`. The code is documented here. The docstrings call the endpoint `run_cell`; the whitelisted function is `run_cells`.

## Naming and type

- DocType: `Nakhoda Notebook Run` (module Nakhoda), standard, not submittable. No `autoname`, so Frappe's default (a hash) applies.
- Linked DocTypes: `User`.

## Permissions

| Role | Read | Write | Create | Submit | Delete |
|---|---|---|---|---|---|
| System Manager | Yes | Yes | Yes |  | Yes |
| Nakhoda Admin | Yes | Yes | Yes |  | Yes |

Both roles also have email, export, print, report and share. **There is deliberately no `Nakhoda User` row**: the notebook records contain code and its output, and running notebooks is itself an administrator action. See [Roles and permissions](../getting-started/roles-and-permissions.md).

## Controller behaviour

The controller has no validation. The endpoint that writes the record:

- `run_cells(cells)` is restricted to Nakhoda Admin and System Manager (`frappe.only_for`). Each call uses a fresh notebook kernel, so no state carries over between calls.
- If the kernel cannot be started (the field description says Docker is missing or unreachable), the run is stored with status `unavailable` and the user sees an error titled `Notebook kernel unavailable`.
- If the kernel fails mid-run, the run is stored with status `error` and the error is titled `Notebook kernel error`.
- Otherwise the status is `error` when any cell reports an error (the first one is copied to `error`), and `ok` when none does.

## Related pages

[Nakhoda Agent Run](nakhoda-agent-run.md), [Roles and permissions](../getting-started/roles-and-permissions.md), [Reference](README.md).
