---
title: Troubleshooting
order: 60
---

| Symptom | Cause | Fix |
|---|---|---|
| K9 stays on Medical Leave after the leave ends | `update_medical_leave_status` fails with unknown column `status`/`end_date` | Change the K9 Profile status by hand with a reason; see [Scheduled jobs](./scheduled-jobs.md). |
| No weekly weight alert | `analyze_weight_trends` queries `date`, not `log_date` | Rely on the `K9 Weight Alert` notification and the weight status field; see [Scheduled jobs](./scheduled-jobs.md). |
| K9 Certification Status report shows "Unknown column 'cert.certified_by'" | Report selects a field that does not exist | Use the Certification list or the [Training Compliance report](../reports/k9-training-compliance-report.md). |
| K9 Health Summary report shows "Unknown column 'return_date'" | Report uses wrong medical leave columns | Use the Health tab of the profile. |
| Hub tiles show 0 while lists have records | Hub statistics method returns `success: false` | See the endpoint table in [Frontend APIs](./frontend-apis.md); the error is visible in the browser Network tab. |
| K9 Service Statistics shows 0 for Narcotics/Explosives/SAR | Query matches different deployment type names | Only Patrol can match; see the [report page](../reports/k9-service-statistics.md). |
| Cannot deploy a K9 | K9 Profile status is Medical Leave, Retired or Deceased | Change status (with reason) or choose another K9. |
| Cannot assign handler | Overlap, capacity or K9 status error | Read the heading in [Error messages](./error-messages.md). |
| Feeding Log submits but no Stock Entry | `auto_create_item` / `stock_entry_mandatory` flags, missing warehouse or valuation | Read `stock_entry_error_message` on the log and retry with `retry_stock_entry_creation`; see [K9 Feeding Log](../reference/k9-feeding-log.md). |
| `Rate limit exceeded` for a mobile client | 200 requests/hour per user and IP (10 for the emergency card) | Reduce polling; counters are per worker and reset on restart. |
| No emails for notifications | Rules are disabled on the sandbox and an Email Account is needed | Enable the rules; configure outgoing email; check the **Email Queue**. |
| Scheduled jobs do not run | Scheduler disabled or no worker | `bench --site <site> scheduler enable`; check `logs/scheduler.log`. |
| App tile missing from the apps screen | User lacks a K9 role (`check_app_permission`) | Assign a K9 role. |
| Frontend page blank / 404 under `/k9sms` | Frontend not built or assets not published | See [Frontend](../developer/frontend.md) and run the frontend build. |

## Related pages

- [Logs](./logs.md)
- [Error messages](./error-messages.md)
- [Administration index](./README.md)
