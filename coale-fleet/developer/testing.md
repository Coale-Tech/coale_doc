---
title: Testing
order: 76
---

## Backend

Tests live in `coale_fleet/tests/` and use Frappe's test case class.

| File | Covers |
|---|---|
| `test_permission.py` | `guard_api`: which roles may call which API paths |
| `test_lookups.py` | Lookup endpoints |
| `test_v16_queries.py` | Query builder usage compatible with Frappe 16 |

Run them on a development site, never on a site holding live data, because test cases create and remove records:

```bash
bench --site dev.example.com run-tests --app coale_fleet
bench --site dev.example.com run-tests --app coale_fleet --module coale_fleet.tests.test_permission
```

> **Unverified:** The backend suite was not run while preparing this documentation, because the available site holds production-like data. The command above is the standard Frappe test runner.

## Frontend

```bash
cd apps/coale_fleet/frontend
npm run test:run
```

The suite has three files and 27 tests (auth store 11, drivers store 9, vehicles store 7). `tests/setup.ts` replaces frappe-ui components with light stubs so stores and logic run without a browser. All 27 tests pass in the documented release.

## Manual verification checklist

| Area | Check |
|---|---|
| Setup | Save Fleet Settings once; the **Test Connection** button answers with a message (use a test key) |
| Vehicles | Creating a non-trailer vehicle creates a `<plate> Fuel Tank - <abbr>` warehouse |
| Fuel | A Tank Refill increases the tank warehouse stock; an Issue to Vehicle decreases it and appears on the linked trip |
| Trips | Submit, start and complete a trip with one expense; a Journal Entry is created and linked |
| Reports | Open each report with its default filters and confirm it loads |
| Mobile | Log in through `mobile_login`, push a sync batch and read the result in Mobile Sync Log |
| Permissions | A user with only Fleet User cannot open Fleet Settings; a user without any fleet role is refused by the API |
