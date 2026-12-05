---
title: Testing
order: 40
---

The app ships 20 test modules with 155 test cases. Some need no database and run anywhere; others create records on a site and roll them back. Run the database tests only on a test site, never on a live school site.

## What you need

| Item | Detail |
|---|---|
| Bench | A bench with `frappe`, `erpnext`, `education` and `frappe_education_kenya` installed. |
| Site | A throwaway site with the app installed and the Education Settings Finance defaults filled in where a test needs them. Tests run as Administrator. |

## Run one module

```bash
bench --site <test-site> run-tests --module frappe_education_kenya.frappe_education_kenya.tests.test_learner_ids
```

A successful run prints each test with a tick and ends with `OK`.

## Run the app's standard set

The app has its own runner, which loads only this app's test classes. Bench's `run-tests --app` imports the tests of every installed app, so on a site with ERPNext data it can stop on unrelated Fiscal Year set-up. The runner avoids that.

```bash
bench --site <test-site> execute frappe_education_kenya.run_own_tests.run
```

The runner covers 13 modules and prints `Ran`, `Failures`, `Errors` and `Skipped` counts. It exits with status 1 if any test does not pass.

## Test modules

| Module | Cases | Needs a site | Covers |
|---|---|---|---|
| `tests/test_assessment.py` | 7 | No | Score to PL1–PL4 mapping. |
| `tests/test_billing.py` | 11 | Yes | Student Category guards, Fee Structure and Fee Schedule rules. |
| `tests/test_collections.py` | 15 | No | Paybill ingest, token check, time window, replay handling. |
| `tests/test_curriculum.py` | 7 | Yes | Topic strand and sub-strand checks. |
| `tests/test_exam_paper.py` | 5 | Yes | Exam Paper workflow and release. |
| `tests/test_guardian_ops.py` | 12 | No | Guardian contracts, consent, portal rules. |
| `tests/test_kenya_settings.py` | 8 | Yes | Settings, Student validation, NEMIS sync. |
| `tests/test_learner_ids.py` | 3 | No | Identifier ranges and normalising. |
| `tests/test_library.py` | 9 | Partly | Circulation, fines, loan limits. |
| `tests/test_navigation.py` | 4 | Yes | The Kenya sidebar layer. |
| `tests/test_pathways.py` | 17 | No | Pathway choice, placement and override rules. |
| `tests/test_school_finance.py` | 11 | No | Bursary, pledge and collection rules. |
| `tests/test_teaching_rules.py` | 7 | No | Scheme, lesson and exam-paper rules. |
| `tests/test_timetable_generator.py` | 4 | No | The timetable solver. |
| `tests/test_timetable_publish.py` | 4 | Yes | Generation and publication against Education records. |
| `tests/test_transport_fares.py` | 14 | No | Fare selection, discounts, net fare. |
| `doctype/student_transition/test_student_transition.py` | 10 | Yes | Transitions created by Program Enrollment, submit and cancel. |
| `doctype/moe_return_submission/test_moe_return_submission.py` | 4 | Yes | MoE scheduled jobs. |
| `doctype/transport_vehicle/test_transport_vehicle.py` | 2 | Yes | Vehicle compliance reminders. |
| `tests/test_link_permissions.py` (top-level `tests`) | 1 | Yes | Every role that can edit a Kenya DocType can search the Links on it. |

The runner includes: assessment, billing, learner IDs, transport fares, timetable generator, school finance, collections, navigation, curriculum, student transition, MoE return submission, transport vehicle and Kenya settings. Run the others with `run-tests --module`.

## Writing a test

- Put no-database logic in a plain `unittest.TestCase` so it runs without a site.
- Use `FrappeTestCase` for tests that need records; they roll back at the end of the test.
- Name the file `test_<topic>.py` in `frappe_education_kenya/tests/`, and add the module to `TEST_MODULES` in `run_own_tests.py` if it should be in the standard set.
- Keep fixtures fictional: use `docs@coale.tech` or `user@example.com`, and invented names and numbers.

## Continuous integration

The repository has two GitHub Actions workflows. `ci.yml` runs `bench --site test_site execute frappe_education_kenya.run_own_tests.run`. `linters.yml` runs pre-commit (ruff, eslint and prettier).

## Related

- [Architecture](architecture.md)
- [Hooks and events](hooks-and-events.md)
- [API reference](api-reference.md)
