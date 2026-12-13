---
title: Caching
order: 30
---

Nakhoda caches in four places. The first, the dashboard payload cache, decides whether users see a number instantly or a "warming" state, and is the one you will meet in practice. All keys include the user and a hash of that user's permissions, so one user's figures are never served to another.

## Dashboard payload cache

Implemented in `nakhoda/intelligence/utils.py` (`cached_run`).

| Property | Value |
|---|---|
| Lifetime | `CACHE_TTL` = 24 hours |
| Key | `{key}::u={user}::p={permission_hash}::e={warehouse.cache_token()}` |
| `permission_hash` | First 12 characters of a SHA-1 over the user's roles and User Permissions. Changing either gives the user a fresh key. |
| `warehouse.cache_token()` | `mysql`, or `duckdb:<synced_at>`. A new DuckDB copy invalidates every cached payload; switching engine does too. |

### Web requests only read

A web request never computes a dashboard. On a hit it returns the payload. On a miss it enqueues `compute_dashboard` on `long` (see [Queues and workers](queues-and-workers.md)) and returns `{"status": "warming"}`; the browser polls. While a cached payload is being recomputed, the old payload is served with `"refreshing": true`. Errors are never cached.

Code that is not a web request (a background job, the scheduler, `bench execute`) computes inline.

### Demand registry

Every request records that a dashboard was wanted: Redis hash `nakhoda_ml_demand`, entries expire after 3 days. `refresh_dashboard_caches` (06:00 and 13:00) re-warms from this registry, newest demand first, at most 40 per pass. A dashboard nobody has opened in 3 days stops being refreshed.

### Attempt registry

Redis hash `nakhoda_ml_attempt` holds the last compute attempt per payload (`ts`, `job_id`, `fails`, `error`). It is kept in Redis rather than read back from RQ because the failures that matter, a worker killed for memory for example, leave nothing in RQ.

| Setting | Value |
|---|---|
| `_MAX_ATTEMPTS` | 3 |
| `_ATTEMPT_MAX_AGE` | 30 minutes |

An attempt older than 30 minutes is treated as dead: its job is dropped and the compute is retried, so a job left in `started` by a dead worker cannot block retries forever. Once a payload has failed three times, requests get the recorded error text instead of a new enqueue. If the long queue has no worker at all, the user gets the "No background worker" message and nothing is enqueued. Both messages are quoted in [Queues and workers](queues-and-workers.md).

### Clearing it

There is no admin button. The keys expire by TTL. To force a recompute, change something that is part of the key (for example rebuild the DuckDB copy), or clear the site cache with `bench --site <site> clear-cache`. After a clear, the next request for each dashboard returns `warming` until a worker computes it. Run `bench --site <site> execute nakhoda.intelligence.utils.warm_all` to pre-warm.

## Semantic profile cache

`nakhoda.semantic.profile` records which columns of the site's tables hold no data, so generated queries avoid them. It is stored twice: under the cache key `nakhoda-empty-columns` and in the file `<site>/private/files/nakhoda-empty-columns.json`. Request-time code only reads it and never scans.

If both are missing, the semantic index still works but answers get worse (the source comments record recall falling from 92.5% to 72.5% on the benchmark). `bench migrate` rebuilds it, and `profile.refresh` rebuilds it daily. The scan logs `Nakhoda: could not profile {name}` for a table it cannot read and continues.

## MCP tool catalogue cache

When a **Nakhoda MCP Server** is queried, its tool list is cached as `nakhoda:mcp:tools:{server}:{user}` for 300 seconds. The key includes the asking user because a server may offer different tools to different people. Nakhoda forces the SDK's own `cache_tools_list` off so that this per-user cache is the only one. See [MCP plugin interface](../developer/mcp-plugins.md).

## Intelligence AI answer cache

`AIModelRouter` (`intelligence/ai_reasoning/model_router.py`) caches a model's answer under `ai_cache:<user>:<md5>`, where the hash covers the user, the query, the complexity and the context. Lifetimes by complexity: simple 24 hours, medium 12 hours, complex 6 hours.

## Engine result cache (retained path)

`engine/cache.py` caches pipeline results under `nakhoda:result:<sha256[:16]>` with `DEFAULT_TTL` 3600 seconds, and swallows Redis errors. It is used only by the retained ibis pipeline (`engine/pipeline.py`), which no production code path calls; the live path executes through stock Insights with `cache=False`. **Nakhoda Settings** still has a `cache_ttl` field (default 3600) and `strict_columns`. Changing `cache_ttl` therefore has no effect on a live question.

> **Unverified:** whether any deployment sets `cache_ttl` expecting an effect. In the source it is read only by the retained engine path.
