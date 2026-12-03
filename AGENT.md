# Implementer Agent Guide — BantayBaha Software

You are implementing **BantayBaha (Software Track)**: a containerized, software-only road-level flood nowcasting and risk mapping platform for **Barangay Marulas, Valenzuela City** using **Historical Storm Replay**.

## Authoritative Context Pointers

Read these before designing or editing the corresponding subsystem:
- [`SPECS.md`](SPECS.md) — **Primary source of truth.** Read first for scope, 4-role RBAC matrix, algorithms, 7-table PostgreSQL schema, FastAPI REST contract, 5 frontend views, and 50% vs. 100% milestones.
- [`docs/chapters/Chapter_3.md`](docs/chapters/Chapter_3.md) — Mathematical equations, DFD/ERD/Use Case/Flowchart logic, and ISO/IEC 25010:2023 evaluation protocol.
- [`docs/chapters/Chapter_1.md`](docs/chapters/Chapter_1.md) — Beneficiary boundary (**Barangay Marulas only**) and explicit exclusions.
- [`docs/planning/specifications/ACCESS_CONTROL.md`](docs/planning/specifications/ACCESS_CONTROL.md) — Read when implementing JWT auth, password hashing, RBAC guards, or moderation endpoints.
- [`docs/planning/specifications/RESEARCH_PROTOCOL.md`](docs/planning/specifications/RESEARCH_PROTOCOL.md) — Read when implementing Open-Meteo ERA5 ingestion, whole-storm splits, Quantile-GRU training, or offline benchmarking.
- [`docs/planning/specifications/GITHUB_SAFETY.md`](docs/planning/specifications/GITHUB_SAFETY.md) — Read before adding env vars, fixtures, Dockerfiles, or opening a PR.

## Target Repository Layout

Build into this clean monorepo structure:
- `backend/` — Python 3.11+ FastAPI service (`app/api/`, `app/core/`, `app/models/`, `app/services/`, `alembic/` or SQL migrations, `tests/`)
- `ml/` — Offline ERA5 storm fetcher, conceptual drainage generator, causal filter, PyTorch Quantile-GRU + Persistence & Linear Trend training and held-out storm evaluation scripts
- `frontend/` — React + TypeScript + Tailwind CSS + Leaflet SPA (`src/components/`, `src/pages/`, `src/lib/`, `tests/`)
- `docker-compose.yml` — Reproducible local stack (`postgres`, `backend`, `frontend`) runnable on an 8–16 GB RAM laptop

## Ordered Implementation Sequence

Execute in order. Do not start the next phase until the current phase's completion criterion is green.

### Phase 1 — Infrastructure & 7-Table Schema
1. Create `docker-compose.yml` (`postgres:16`, `backend`, `frontend`) with `.dockerignore` files so `.env` and local state never enter images.
2. Implement the exact 7 normalized PostgreSQL tables defined in `SPECS.md` §5 (`users`, `road_sections`, `scenarios`, `replay_runs`, `water_level_readings`, `forecasts`, `community_reports`) with `run_id` and `road_section_id` foreign-key isolation.
3. Seed Road Section A and Road Section B metadata (Barangay Marulas near the Tullahan River) with realistic GeoJSON polylines and documented conceptual drainage parameters (`c_k`, `lambda_k`, `delta_k`).
- **Done when:** `docker compose up -d` starts cleanly, migrations apply from a fresh database, and `GET /api/health` returns `200 OK`.

### Phase 2 — Auth, RBAC & Moderated Community Reporting
1. Implement JWT auth (`POST /api/auth/register`, `POST /api/auth/login`, `GET /api/auth/me`) with salted password hashing (bcrypt/Argon2) and 4 roles (`guest`, `reporter`, `researcher`, `admin`).
2. Implement `POST /api/reports` (`Pending` by default), `PATCH /api/reports/{id}/withdraw`, `GET /api/reports?status=approved` (omitting author usernames), `GET /api/admin/reports/pending`, `PATCH /api/admin/reports/{id}/review`, and `PATCH /api/admin/users/{id}/role`.
- **Done when:** Automated backend tests verify every RBAC cell in `SPECS.md` §3 and confirm unapproved reports never appear in public endpoints.

### Phase 3 — Historical Storm Replay, Causal Filter & Baselines
1. Fetch and cache 5–6 documented Metro Manila storm events from Open-Meteo ERA5 (e.g., Enhanced Habagat 2012/2013, Typhoon Ulysses 2020, Typhoon Carina/Habagat 2024, Typhoon Kristine 2024).
2. Implement minute-by-minute conceptual drainage (`r_t = R_h / 60`, strict no-future-leakage), simulated sensor noise, trailing median + single exponential smoothing filter, and 2-hour (120-step) warm-up policy (`Unavailable` until 120 steps accumulate).
3. Implement Persistence and Linear Trend baselines issuing 15/30/45/60-min forecasts every 5 scenario minutes, plus `GET /api/scenarios`, `POST /api/runs`, and `POST /api/runs/{id}/control` (`play`/`pause`/`reset`).
- **Done when:** Replay advances deterministically, restarts create a new `run_id` without overwriting prior runs, and forecasts return `Unavailable` during the first 119 minutes.

### Phase 4 — PyTorch Quantile-GRU & Offline Benchmarking
1. Partition storms strictly by **whole storm event** (3–4 train, 1 validation, 1–2 held-out test) with preprocessing fitted solely on training storms.
2. Train compact PyTorch Quantile-GRU (1–2 GRU layers, 32–64 hidden units, Adam + early stopping, Pinball Loss across horizons `{15, 30, 45, 60}` and quantiles `{0.10, 0.50, 0.90}`). Enforce nonnegativity and monotonic ordering (`q10 <= q50 <= q90`) via `softplus`/`ReLU` lower bound + nonnegative increments.
3. Compute held-out storm **MAE**, **RMSE**, **Pinball Loss**, and **Coverage80%** per horizon for Quantile-GRU vs. Persistence and Linear Trend; expose via `GET /api/benchmarks`.
- **Done when:** Unit tests verify `0 <= q10 <= q50 <= q90` across all outputs, zero window leakage across splits, and real computed metrics load in `GET /api/benchmarks`.

### Phase 5 — Responsive 5-View React + Leaflet Portal
1. Build the 5 views in `SPECS.md` §7 with neutral slate-and-white styling and semantic MMDA colors (`Green <15 cm`, `Amber 15–40 cm`, `Red >40 cm`, `Gray Unavailable`).
2. Render the persistent **HISTORICAL STORM REPLAY SIMULATION MODE** disclaimer banner at the top of every route.
3. Verify desktop and mobile viewports; keep community reports visually separate from numerical forecasts.
- **Done when:** `npm run build` succeeds with zero TypeScript errors, all 5 views work end-to-end against the live FastAPI backend, and no hardcoded fake benchmark numbers remain in UI code.

## Non-Negotiable Guardrails

- **Software-only scope:** Build strictly for browser-based Historical Storm Replay in Barangay Marulas. Exclude physical IoT/LoRa/sensor code, citywide LGU/CDRRMO integrations, native mobile apps, routing, SMS alerts, and emergency dispatch.
- **Zero fabricated metrics:** Never hardcode fake MAE/RMSE/Coverage numbers or fake depth readings in production UI or benchmark endpoints; display explicit empty/`Unavailable` states until real replay/training artifacts exist.
- **Public repo safety:** Never commit `.env`, real credentials, shared admin passwords, database dumps, or personal user records. Update `.env.example` with non-working placeholders only.

## Git & Fork Workflow

- Branch from `main` using descriptive feature branches (`feat/phase-1-schema`, `feat/phase-3-replay`, etc.).
- Run backend tests (`pytest`), frontend typecheck/build (`npm run build`), and `git diff --staged` secret check before every commit.
- Open focused pull requests back to `main` with verification commands and pass/fail output; leave final merge approval to the repository owner.
