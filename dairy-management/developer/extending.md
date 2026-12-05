---
title: Extending
order: 40
---

Ways to adapt the app without changing its source. Use your own custom app for hooks and scripts so that upgrades stay simple.

## Add fields

Use **Customize Form** or Custom Fields in your own app on [Milk Supplier Profile](../reference/milk-supplier-profile.md), [Milk Collection Line](../reference/milk-collection.md) (readings you need beyond the built-in ones) or any other DocType. Custom fields are not read by the pricing, grading or settlement logic; they are stored and available in reports and print formats.

## Change prices and rejection rules

Pricing is data, not code: edit the tiers and rejection rules on the [Milk Pricing Plan](../reference/milk-pricing-plan.md). The parameters available to tiers are Butterfat, SNF and Temperature; rejection rules also use Acidity, Lactometer, Alcohol Test and Clot on Boiling. Adding a new parameter needs a change to `utils/milk.py` (`calculate_pricing_rate` and `check_rejection_rules`) and to the Select options.

## Add deductions to settlements

Add rows to **Deduction Details** by hand, or from your own app by appending rows to `deduction_details` (supplier profile, deduction type, amount) in a `before_validate` hook on Milk Settlement. Rows need an amount above 0 and a supplier profile with collections in the range. Automatic recovery from advances applies only to rows with reference doctype Supplier Advance.

## React to documents

Use `doc_events` in your own app's `hooks.py`:

```python
doc_events = {
    "Milk Collection": {"on_submit": "my_app.dairy.notify_farmers"},
    "Milk Settlement": {"on_submit": "my_app.dairy.queue_payments"},
}
```

The Collection SMS and other SMS template fields in [Dairy Settings](../getting-started/system-settings.md) are stored values; your handler decides whether and how to send a message.

## Reports

Create a Script Report in your app with `ref_doctype` Milk Collection or Milk Settlement. The [Settlement Register](../reports/settlement-register.md) is a compact example: one SQL query, a column list and an optional chart.

## Use the helpers

`dairy_management.utils.milk` functions can be imported directly, for example `calculate_pricing_rate(plan, butterfat_percent, snf_percent, temperature_c)` to price a reading from a custom screen, and `build_settlement_source_rows(...)` to list what a settlement would include.

## Test after changes

Run the checks you changed against the sample flow: collect, submit, settle, submit, build a payment batch. Verify that litres, rates, totals and net payable match your expectation (see the worked figures in [Settlement engine](../workflows/settlement-engine.md)).
