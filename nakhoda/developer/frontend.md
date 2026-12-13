---
title: Frontend
order: 100
---

The user interface is a Vue 3 single-page app in `frontend/`, built with Vite and served by Frappe at `/nakhoda`. This page covers the layout, how to run and build it, and the tests. The design rationale is in `docs/design/14-frontend-design.md` in the repository.

## Stack

| Piece | Version or choice |
|---|---|
| Vue | 3 |
| UI library | `frappe-ui` 1.2.0 |
| State and routing | `pinia`, `vue-router` |
| Charts | `echarts`, `flint-chart` |
| Rendering | `marked` with `dompurify` for sanitised Markdown; `lucide-vue-next` icons |
| Build and test | Vite 5, Vitest 3, `@playwright/test`, Tailwind 3, jsdom |
| Node | 20.19.0 or newer |

## Layout of `frontend/src/`

| Path | Contents |
|---|---|
| `main.js`, `App.vue`, `router.js`, `style.css`, `agent.js` | Entry, root component, routes, and the Ask client (`agent.js` calls `nakhoda.api.agent.ask`, then polls `get_answer` until the run settles; it uses frappe-ui's `useCall`, which speaks the `/api/v2/method/...` API and sends the CSRF token from `window.csrf_token`). |
| `pages/AskPage.vue` | The Ask screen at `/`. |
| `components/` | Shared components: `AnswerCard`, `AskComposer`, `Chart`, `DataTable`, `Inspector`, `OriginBadge`, `PermissionNotice`, `Receipt`, `SqlBlock`, `Trace`, `Turn` and others. |
| `composables/` | `useAgents`, `useBusinessSettings`, `useChat`, `useSemantic`, `useSettings`, `useTimestamp`. |
| `stores/ask.js` | The pinia store for the Ask conversation. |
| `settings/` | The settings screens: `Settings`, `AISettings`, `AgentsSettings`, `BusinessSettings`, `GeneralSettings`, `PermissionsSettings`, `QueryEngineSettings`, `SemanticSettings`, `SettingItem`. |
| `intelligence/` | The ported dashboards: `assets`, `components`, `composables`, `helpers`, `pages`, `utils`, `routes.js`, `styles.css`, and spec files for design and convention checks. |

### Routing

The router's history base is `/nakhoda` (the asset base when running `vite preview`). Routes are `/` (Ask), the dashboard routes from `src/intelligence/routes.js`, and a catch-all that redirects to `/`. The `website_route_rules` hook sends every `/nakhoda/...` URL to the same shell page, so deep links work on refresh.

### Boot

The shell is `nakhoda/www/_nakhoda.py` and its template `_nakhoda.html`. The server passes `window.csrf_token` through `context.boot`. The Vite config enables `frappeui({frappeProxy: true, jinjaBootData: true, buildConfig: false})`.

## Commands

Run from the repository root or from `frontend/`; the root `package.json` delegates `dev`, `build` and `test`, and its postinstall runs `yarn install --check-files --frozen-lockfile` in `frontend/`.

| Command (in `frontend/`) | What it does |
|---|---|
| `yarn dev` | `vite`: dev server with hot reload; `frappeProxy` forwards API calls to the bench. |
| `yarn build` | `vite build -l warn --base=/assets/nakhoda/frontend/` then copies `nakhoda/public/frontend/index.html` to `nakhoda/www/_nakhoda.html`. |
| `yarn serve` | `vite preview` on `127.0.0.1:5178`, base `/assets/nakhoda/frontend/`; proxies `^/api` to `http://127.0.0.1:8000`. |
| `yarn test` | `vitest run`. |

Build output goes to `nakhoda/public/frontend` (`outDir: "../nakhoda/public/frontend"`), which Frappe serves as `/assets/nakhoda/frontend/`. After a build, the copied `_nakhoda.html` is what the www route renders, so **commit or deploy both**. The alias `@` points to `src`, and `frappe-ui` is excluded from dependency pre-bundling.

## Tests

| Location | Runner | What |
|---|---|---|
| `frontend/src/**/*.spec.{ts,js}` | `yarn test` (Vitest, jsdom). `vitest.config.js` collects only this pattern. | Unit specs beside the code, including the convention specs `currencyLiterals`, `dashboardStructure`, `designConformance` and `panelConvention` under `src/intelligence/`. |
| `frontend/tests/*.spec.js` | Playwright (`playwright.config.js`) | End-to-end specs: `business-settings`, `chart-geometry`, `chat-button`, `contrast`, `correction`, `ml-pipeline`, `origin-badges`, `provenance`, `query-engine`, `semantic`, `settings`, `table-geometry`. They import `@playwright/test` and **need a live server**, so Vitest does not run them. Fixtures are in `tests/fixtures/`. |

The Vitest setup file `vitest.setup.ts` supplies a Web Storage shim, because jsdom under this Node version has none.

The design rule is that no dedicated ML route, nav entry, chart or origin badge exists: ML operations appear as ordinary answers, not as a separate area. `frontend/tests/ml-pipeline.spec.js` checks it in the browser. The Python source-tree gate the build plan names for it, `test_no_ml_surface`, is not in the repository at this commit (see [Testing](testing.md)).

Frontend builds and tests are not among the CI jobs in `.github/workflows/ci.yml`; run `yarn build` and `yarn test` locally before a change.
