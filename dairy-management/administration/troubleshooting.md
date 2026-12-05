---
title: Troubleshooting
order: 40
---

Symptoms seen in day-to-day use, the cause in the code, and the fix. Exact validation texts are in [Error messages](error-messages.md).

| Symptom | Cause | Fix |
|---|---|---|
| A collection saves but a line shows rate 0 and grade Rejected | A rejection rule matched, or **Is Rejected** is ticked | Read **Rejection Reason** on the line; correct the reading or the rule on the [pricing plan](../workflows/pricing-and-bonus-tiers.md) |
| A line's rate is only the base price | No tier range contains the reading, or the reading is 0/empty | Check the tier ranges for gaps and that the readings were entered (see [pricing](../workflows/pricing-and-bonus-tiers.md)) |
| Cannot save: "A pricing plan is required for supplier profile {0}." | No plan on the line or the header | Fill **Default Pricing Plan** |
| Cannot save: "Milk Pricing Plan {0} is not yet effective on {1}." / "expired before {1}." | Collection date outside the plan's period | Use a plan valid on that date, or correct the date |
| Submit fails with "Please set the Default Raw Milk Item in Dairy Settings..." | Stock posting is on and the item is empty | Set the item in [Dairy Settings](../getting-started/system-settings.md), or turn off **Auto Create Stock Entry on Collection Submit** |
| Submit fails with "Collection Center {0} does not have a Default Raw Milk Warehouse configured." | The center has no warehouse | Set it on the [center](../reference/collection-center.md) |
| Collection status is Submitted, not Stock Posted | All lines are rejected, so there are no litres to post, or stock posting is off | Expected for fully rejected collections; check the setting otherwise |
| Stock Entry creation fails with an account or stock message | ERPNext stock set-up (warehouse inventory account, item valuation) | Fix the warehouse or item set-up and submit again |
| Settlement save fails: "No submitted Milk Collections were found..." | No submitted, accepted lines in range with your filters | Submit the collections, widen dates, or clear center/route/plan filters |
| Settlement save fails: "An overlapping Milk Settlement already exists for the same filters." | Another non-cancelled settlement for the same company, center, route and plan overlaps the dates | Cancel it, change the dates, or add a route filter |
| A supplier is missing from a settlement | Its collections in range are all rejected, or fall outside the center/route/plan filters | Preview Collections to see what is included |
| Settlement figures changed after saving again | Every save rebuilds the lines, deductions from advances and tax from current data | Expected; submit when the numbers are final |
| No withholding tax on a supplier | The profile is **Withholding Tax Exempt**, or the rate in Dairy Settings is 0 | Check both |
| Advance recovery row is missing | The advance is not Active or has no balance, the supplier has no accepted milk in range, or the supplier's gross is already covered by other deductions | Check the advance and the lines |
| Buyer-initiated Purchase Invoice not created | The profile does not have **Buyer Initiated Invoice Required**, or **Default Raw Milk Item** is empty | Set both and resubmit (cancel and amend the settlement) |
| Purchase Invoice total differs from the settlement gross | The invoice uses litres x the rounded average rate | Expected for small rounding differences |
| "Linked Payment Entry must be submitted." | The Payment Entry is a draft or cancelled | Submit the Payment Entry first |
| Payment Batch has no lines | **Populate from Settlement** was not pressed | Save the batch, choose a Posted settlement, press the button |
| Settlement not offered in the batch's Settlement link | Only submitted settlements with status Posted are offered | Submit it; a Paid settlement is no longer offered |
| Permit status flips back to Expiring Soon | Statuses are recalculated on every save and by the daily job | Renew the permit by updating the expiry date |
| No reminders or alerts | The scheduler is disabled, or no user holds the Dairy Compliance Officer / Dairy Operations Manager role | Enable the scheduler and assign the roles |
| User cannot submit a collection or settlement | Missing **Submit** right on the DocType | See [Roles and permissions](../getting-started/roles-and-permissions.md) |
