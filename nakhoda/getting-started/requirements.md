---
title: Requirements
order: 10
---

Nakhoda declares two hard version limits, one on Frappe and one on stock Frappe Insights, and checks both when you install it. This page lists them with the Python packages and build tools the app needs, so you can check a bench before you run `bench install-app`.

## Platform

| Requirement | Version | Why |
|---|---|---|
| Frappe | 16.60.0 or newer | Ask runs on Frappe Flow (agents, models, runs), which first shipped in Frappe 16.60. The check is in `nakhoda/install.py` (`FRAPPE_MIN`). |
| Frappe Insights | 3.50 or newer, below 4.0 | Nakhoda runs your questions through stock Insights' query engine and does not import Insights code anywhere except one bridge module. The range is `>=3.50,<4`. |
| Python | 3.10 or newer | The package's `requires-python`. Your Frappe version may require a newer Python than this. |
| Node.js | 20.19.0 or newer | Only to build the web app. |
| yarn | Any version that reads the lockfile in `frontend/` | Only to build the web app. |

Nakhoda lists `frappe` and `insights` as required apps in `hooks.py`. When you install Nakhoda on a site, Frappe installs Insights first if it is on the bench and not yet on the site.

> **Note:** Some project notes in the repository still say Nakhoda supports Frappe 15, or declares `frappe >=15`. The code at HEAD does not: `pyproject.toml` declares `frappe >=16.60.0`, and the install check refuses anything older.

## What the install check enforces

Both checks run in the `before_install` hook and stop the install with a message. See [Installation](installation.md#install-errors) for the exact text.

| Check | Rule |
|---|---|
| Frappe | The installed major and minor version must be at least 16.60. |
| Insights | Insights must be importable, and its major and minor version must be at least 3.50 and below 4.0. The version is read from `insights.__version__`, not from pip metadata, so a bench that patched the version string without reinstalling is judged by the string. |

Only the major and minor numbers are compared. A suffix such as `-dev` is ignored.

## Python packages

`pip` installs these with the app. They are declared in `pyproject.toml`.

| Package | Version | Used for |
|---|---|---|
| `ibis-framework[duckdb,mysql,postgres]` | `~=11.0.0` | The engine that compiles pipelines. |
| `duckdb` | `~=1.4.3` | The optional DuckDB query engine (see [Nakhoda Intelligence Settings](intelligence-settings.md)). |
| `sqlglot` | `~=30.22.0` | Parsing and rewriting SQL, including permission queries. |
| `pandas` | `~=2.3.3` | Result frames. |
| `scikit-learn` | `~=1.7` | Segmentation, anomaly detection and scoring. |
| `statsmodels` | `~=0.14` | Forecasting. |
| `scipy` | `~=1.16` | Numerical support for the machine-learning operations. |
| `openai` | `>=1.3.0` | The client for OpenAI-compatible providers. |

If you install the app with `pip install --no-deps` or `bench get-app --no-deps`, none of these arrive. Install them by hand. The install check does not look at them, and without `openai` the AI features are unavailable.

## Optional

| Item | Needed for |
|---|---|
| A Flow Model on the site | Ask. Without one, the `Nakhoda Analyst` agent is not created. See [First run](first-run.md). |
| An AI provider key | The intelligence dashboards' AI features and the legacy provider fields. See [Nakhoda Intelligence Settings](intelligence-settings.md). |
| Docker | Running notebook cells. Nakhoda runs cells in a container and records a run as `unavailable` when Docker is not reachable. It does not fall back to running code in the web process. |
| A background worker and the scheduler | The nightly semantic profile, the dashboard cache warm-up, quota resets, the DuckDB rebuild and the scheduled executive reports. See [Administration](../administration/README.md). |

## Related pages

- [Installation](installation.md)
- [First run](first-run.md)
