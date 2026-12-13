---
title: Repository rules
order: 120
---

Nakhoda has rules a contributor must follow before a change merges: a licence, a contributor agreement, a clean-room discipline about stock Insights, and a short list of lint and safety floors. This page states them and the reason for each. The source documents are `CONTRIBUTING.md`, `CLA.md`, `CONSTRAINTS.md` and `docs/adr/` in `https://github.com/Coale-Tech/nakhoda`.

## Licence

Nakhoda is released under **AGPL-3.0** (`license.txt`; `pyproject.toml` declares `AGPL-3.0-or-later`; `hooks.py` carries `agpl-3.0`). The choice is deliberate, for fit with the ecosystem it builds on and to keep options open. It is not inherited from Frappe, which is MIT.

## Contributor licence agreement

A signed CLA is required before your first pull request merges. A bot asks you to sign on the first PR.

| Term | Effect |
|---|---|
| Ownership | You keep your copyright. You grant a licence; nothing is assigned. |
| Relicensing | The licence includes the right to distribute your contribution under terms other than AGPL-3.0. The canonical distribution stays AGPL-3.0. |
| Patents | A patent licence, with termination if you start litigation over the project. |
| Representations | The work is original; you have your employer's waiver or permission; **no code was copied from AGPL, GPL or other copyleft codebases, including Frappe Insights.** |

It is derived from the Apache Individual CLA, version 2.0.

## Clean room

Nakhoda runs on stock Insights but must not contain its source. The rule:

- You may **study** Insights' architecture freely.
- You must **never** paste or adapt its code, and never keep an Insights file open in a second window while you type.
- `nakhoda/tests/test_clean_room.py` shingles every source file against the AGPL trees and fails the build on a match. It runs on every commit and in CI (`clean-room` job).

The only module that imports `insights.*` is `insights_bridge.py`. Some connector modules were ported "from Insights" with documented fixes; that history is why the check exists. If it flags your file, rewrite it from the behaviour, not from the source.

## Lint and safety floors (`CONSTRAINTS.md`)

The constraints file is marked "Last reviewed: 2026-12-02 (agent draft, pending owner approval)", so treat it as the current working rule, not a ratified policy.

| Floor | Detail |
|---|---|
| No new `# noqa` or `# type: ignore` in `nakhoda/` | Unless it has a row in the exception table. |
| No `frappe.db.sql` in `nakhoda/` | Use the ORM, `frappe.qb` or the grammar. Enforced by `test_no_raw_sql`. |
| No skipped or deleted tests | Without a stated reason. |
| No secrets in source | |
| Patches use the ORM or `frappe.qb` | |
| `nakhoda/` code outside `insights_bridge.py` never imports `insights.*` | |
| Exceptions | The exception table is empty. An exception lasts at most 90 days and needs an owner and an expiry date. |

## Working rules

- Run bench commands from the bench root.
- Run the bench's pre-commit hooks before committing.
- Gates in `docs/plan/` are pass/fail commands; a phase is done when its gate passes.
- **No in-process plugin hook.** Extensions run out of process over MCP (see [MCP plugin interface](mcp-plugins.md)). Reopen the contributing rule before proposing one.
- Decisions that are expensive to reverse go in an ADR under `docs/adr/`.

## Decisions on record

| ADR | Decision |
|---|---|
| 0001 D1 | Depend on stock Insights at runtime; copy none of its source. |
| 0001 D3 | `before_install` raises outside Insights `>=3.50,<4`. |
| 0001 D4 | Nakhoda's closed-grammar agent wins; the previous fork's agents become skills. |
| 0001 D5 | The bridge passes `NotPermitted` up and never returns an empty frame. |
| 0001 D6-B | No removed-row count; a "narrowed" flag only. |
| 0001 D7 | Full port of the previous fork's intelligence backend and frontend. |
| 0001 D8 | Duplicates removed later (phase P5b), behind the `bench_baseline` gate. |
| 0002 | AI runs on Frappe Flow. |

## Documents that disagree with the code

| Document says | Code says |
|---|---|
| `CONSTRAINTS.md` and ADR 0001 D3 give `frappe >=15` or `>=15,<18` | `pyproject.toml` pins `frappe >= 16.60.0`; `install.check_frappe_version` enforces 16.60. |
| `CONSTRAINTS.md`: `test_endpoint_guard` is "to be written" | The file exists and runs. |
| `README.md`: "Early. Phase 0", "seven operations" | Eleven operations (`operations.py`: "Eleven operations ... Fourteen is the ceiling"). |
| `CONTRIBUTING.md` refers to `CONTEXT.md` | There is no such file in the repository. |
| ADR 0001 and the SPEC: four paths use `permissions.policy_for` | No production module does. See [Architecture](architecture.md). |
| ADR 0002: Flow replaced the chat stack | The older stack and its endpoints remain. |
| `docs/oncall.md`: warm pass queues on `default`, 40 per user | The computes go to `long`, and 40 is the total. |
| `intelligence/utils.py` docstrings: warm pass is "hourly" | `hooks.py` runs it at 06:00 and 13:00. |
| `ci.yml` lint: `ruff check .` | The guide says `ruff check nakhoda/`. |

When you find another mismatch, fix the document in the same change.
