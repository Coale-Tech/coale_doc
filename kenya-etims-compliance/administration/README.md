---
title: Administration
order: 60
---

# Administration

This section covers day-to-day operation and monitoring of the eTIMS compliance system for system administrators and eTIMS Administrators.

![eTIMS Compliance workspace showing dashboard charts and quick actions](../images/administration-readme-01-workspace.png)

## Pages in this section

| Page | Description |
|---|---|
| [Scheduled Jobs](scheduled-jobs.md) | Every cron, daily, weekly, and monthly task with its schedule, function, and what it does |
| [Error Logging](error-logging.md) | The `Error Logging` DocType and how the app records errors |
| [Error Codes](error-codes.md) | Full table of KRA API result codes and their recommended actions |
| [Device Status](device-status.md) | How to check OSCU/VSCU connectivity and the `check_connection` API |
| [Notifications](notifications.md) | Email alerts for queue failures, KRA notices, and VAT filing deadlines |
| [Compliance Score](compliance-score.md) | The monthly eTIMS Compliance Score: how it is calculated and how to read it |
| [Reconciliation](reconciliation.md) | The purchase reconciliation engine, its log, and how to run it manually |
| [Troubleshooting](troubleshooting.md) | Symptom → cause → fix table for common failures |

## Quick reference

To manually trigger any scheduled task from the bench:

```bash
bench --site <site> execute kenya_etims_compliance.tasks.<function_name>
```

For example, to run the reconciliation immediately:

```bash
bench --site coaletech execute kenya_etims_compliance.tasks.run_reconciliation_task
```

To check the circuit breaker state:

```bash
bench --site <site> execute frappe.cache.get_value --args '["etims_circuit_breaker"]'
```
