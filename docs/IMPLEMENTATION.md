# BantayBaha — Implementation Record

This file records what was built against `AGENT.md` / `SPECS.md`, the verification that was actually run, and the limits of that verification. It is intentionally factual; no completion percentage or survey result is claimed.

## Phase status

| Phase | Scope | Evidence |
| --- | --- | --- |
| 1 — Infrastructure & schema | `docker-compose.yml` (postgres/backend/frontend), `.dockerignore`s, exact 7 PostgreSQL tables, seeded Road Sections A & B, `GET /api/health` | `backend/tests/test_health_and_schema.py`; SQLAlchemy `create_all` + `backend/migrations/001_init.sql` |
| 2 — Auth, RBAC & reports | JWT register/login/me, bcrypt hashing, four-role matrix, moderated report lifecycle, role management | `backend/tests/test_auth_reports.py` (every RBAC cell, visibility, ownership, last-admin guard) |
| 3 — Replay, filter & baselines | Six cached ERA5 storms, uniform minute allocation, conceptual drainage, causal median+SES filter, 120-minute warm-up, Persistence & Linear Trend, play/pause/step/reset | `backend/tests/test_hydrology_filter.py`, `test_baselines.py`, `test_replay_api.py` |
| 4 — Quantile-GRU & benchmarks | Whole-storm split, train-only scaling, compact GRU with nonnegative ordered quantiles, pinball loss, held-out evaluation artifact, `/api/benchmarks` | `backend/tests/test_quantile_model.py`, `test_benchmarks_api.py`; `ml/artifacts/*` |
| 5 — Five-view portal | Map/list, detail forecast fan, reporter submission, researcher console, admin moderation, persistent simulation banner, MMDA semantics, responsive layout | `frontend/src/**`, `npm run build`, 25 Vitest tests |

## Verification actually performed

```text
backend:  .venv/bin/python -m pytest            → 78 passed (SQLite per-test databases)
frontend: npm test                               → 26 passed
frontend: npm run build                          → tsc clean + Vite production build
live API: uvicorn app.main:create_app --factory on 127.0.0.1:8010
          health 200 · 6 scenarios seeded · run created/stepped to minute 6120
          A = 98.1 cm red, B = 129.3 cm red (Ulysses minute 6120)
          reporter submit → pending → admin approve → public feed, username omitted
          /api/benchmarks returned available=true from measured artifact
```

### What was not verified in this environment

- **Docker Compose was not executed**: the build environment has no Docker daemon. The compose file, Dockerfiles, nginx proxy and migration were reviewed statically only. Phase 1's "`docker compose up -d`" criterion remains unconfirmed here and must be run on a machine with Docker.
- **Browser screenshots were not captured**: the available Chromium cannot open any HTTP URL in this sandbox (including `http://127.0.0.1`); only `data:` URLs render. UI behaviour is therefore verified by component tests and a clean production build, not by visual inspection. The first reviewer should open `http://localhost:5173` and check 1440 / 768 / 390 viewports.
- **Alpha/Beta ISO 25010 evaluations** were not performed; they are outside code execution.

## Key implementation decisions

1. **Source of truth resolution.** `SPECS.md` is primary. It specifies four role values including guest for the matrix, JWT bearer tokens and a single `role` column. The earlier ACCESS_CONTROL planning notes propose three stored roles plus anonymous guest and server-side cookie sessions; where they conflict, `SPECS.md` §3/§6 was implemented. `guest` is never stored on a user; it means an unauthenticated request.
2. **Rainfall release rule.** The generator allocates each hour's total across its own 60 minute steps. Predictor features only ever see *completed* hours: at a minute inside hour `h`, the rainfall feature is `R(h−1)/60`. Window tests assert that current-hour and future values cannot change a feature vector.
3. **Determinism.** Sensor noise is seeded from `scenario_id + section_code + minute_index`, not `run_id`, so restarting the same storm reproduces the same observations and forecasts. `reset` marks the prior run completed and creates a new `run_id`; readings are never overwritten.
4. **Public visibility after completion.** Public endpoints show the active run, falling back to the most recent completed run so the map does not go blank at the end of a replay. Report submission still requires a genuinely active run (`idle/running/paused`), so completed runs accept no new observations.
5. **No fabricated metrics.** `quantile_gru` forecast rows are written only when a verified checkpoint loads. `GET /api/benchmarks` returns an explicit `available:false` state without a numbers table when `benchmarks.json` is missing. The UI mirrors both states.
6. **Model result is negative and reported as such.** Trained artifact: seed 42, 48 hidden units, one GRU layer, 60 epochs, 5,367 training windows, 2,557 validation windows. Held-out test storms are Kristine 2024 and Ulysses 2020. The GRU loses to Persistence and Linear Trend, and its 80% coverage is far below target; Ulysses peaks at 129 cm, far outside the training rainfall range. This is retained as measured rather than tuned against the test set. See `ml/artifacts/benchmarks.json` and `training_manifest.json`.
7. **Database portability.** PostgreSQL 16 is the target (`psycopg` + explicit SQL migration). SQLite is supported for tests and native development via `BigInteger().with_variant(Integer, "sqlite")`. Timestamps are stored as UTC; all JSON timestamps are normalized to aware UTC and rendered in Asia/Manila by the client.
8. **Auth hardening present.** bcrypt hashing, 72-byte password limit (including multibyte input), usernames hidden from public report payloads, server-side role checks on every protected route, last-active-administrator protection.

## Known gaps / follow-ups

- Retention, report ageing, session idle expiry, account recovery codes, audit views and research exports described in the planning notes are not implemented; they are not required by `SPECS.md` §6 and remain future work.
- One replay controller is enforced per run (a second `POST /api/runs` while a run is playing returns 409); there is no lease/heartbeat record in the database.
- `GET /api/admin/users` was added beyond the listed contract to support the role-management table; it is Administrator-only.
- The frontend bundle is ~488 kB before gzip; acceptable for this prototype but a candidate for route-level code splitting.
- The map uses standard OpenStreetMap tiles with attribution; no offline tile bundle is shipped.
