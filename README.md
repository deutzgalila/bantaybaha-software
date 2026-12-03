# BantayBaha — Software Track

**Road-Level Flood Nowcasting and Risk Mapping System for Barangay Marulas, Valenzuela City Using Historical Storm Replay**

A software-only, containerized web platform that replays archived ECMWF ERA5 storm rainfall for Barangay Marulas, simulates minute-by-minute road water depth along two flood-prone corridors near the Tullahan River, forecasts 15–60 minute depths with uncertainty bands using a compact PyTorch Quantile-GRU, and pairs MMDA-aligned passability mapping with administrator-moderated community reporting.

> **Simulation notice:** BantayBaha is an academic research prototype running in Historical Storm Replay Simulation Mode. Displayed depths, forecasts, and passability indicators are simulated research outputs and must not be used as official emergency advisories.

## Repository layout

```
backend/            FastAPI service, SQLAlchemy models, replay engine, tests
  app/api/          auth, public map, replay control, reports, admin, benchmarks
  app/services/     hydrology, causal filter, baselines, replay, forecasting
  app/ml/           Quantile-GRU architecture + dataset/window construction
  migrations/       001_init.sql (explicit 7-table PostgreSQL migration)
  tests/            78 pytest tests
ml/scripts/         ERA5 storm fetcher, Quantile-GRU training + held-out evaluation
ml/artifacts/       trained model checkpoint, benchmarks.json (measured, not typed)
data/storms/        cached ERA5 hourly rainfall + manifest (Open-Meteo)
frontend/           React 19 + TypeScript + Tailwind CSS 4 + Leaflet SPA
docker-compose.yml  postgres + backend + frontend (same-origin via nginx)
```

## Roles

| Role | Capability |
| --- | --- |
| Guest | Public map, road depths, forecasts, approved community feed |
| Reporter | Submit observations (`pending`), withdraw own reports, view own statuses |
| Researcher | Select storm scenarios, play/pause/step/reset replay, view benchmarks |
| Administrator | Approve/reject reports, manage account roles |

Administrator does **not** implicitly receive Researcher controls; the API enforces every role check server-side.

## Quick start — Docker Compose

Requires Docker with Compose. No credentials are committed; generate a private `.env`:

```bash
./scripts/setup_env.sh          # writes .env with random DB password + JWT secret
docker compose up --build -d
```

Then open **http://localhost:5173**. The frontend nginx container proxies `/api` to FastAPI, so browser and API share one origin. `GET http://localhost:8000/api/health` should return `{"status":"ok", ...}`.

Create local staff accounts (passwords are prompted, never stored in the repo):

```bash
docker compose exec backend python scripts/create_staff.py --username rex --role researcher
docker compose exec backend python scripts/create_staff.py --username ada --role admin
```

Public registration creates Reporter accounts from the web UI.

## Quick start — native development

Requires Python 3.11+ (3.12 recommended), Node 20+, and PostgreSQL or SQLite.

```bash
# Backend
uv venv --python 3.12 backend/.venv
uv pip install -r backend/requirements-dev.txt --python backend/.venv

# SQLite keeps native development simple; the replay, auth and report flows are identical.
cd backend
DATABASE_URL=sqlite:///./bantaybaha.db \
JWT_SECRET_KEY=local-development-secret-change-me \
.venv/bin/uvicorn app.main:create_app --factory --host 127.0.0.1 --port 8000
```

```bash
# In a second terminal, from the repository root:
backend/.venv/bin/python backend/scripts/create_staff.py \
  --username rex --password 'local-only-password' --role researcher
```

```bash
# Frontend (Vite proxies /api to 127.0.0.1:8000)
cd frontend
npm ci
npm run dev
```

Open http://localhost:5173.

## First demo flow

1. Sign in as the researcher account → **Research**.
2. Pick an archived storm (e.g. *Typhoon Ulysses, Nov 2020*) → **Start new replay run**.
3. Use **Step 10 min** or **Play**. Forecasts stay explicitly `Unavailable` until 120 one-minute steps exist; then persistence, linear trend and (if the artifact is present) Quantile-GRU forecasts are issued every 5 scenario minutes.
4. Sign in as a reporter → submit a test observation. It starts `Pending`.
5. Sign in as an administrator → **Moderation** → approve it. It appears in the public community feed, separate from the numerical forecast panel.

## Storm data and model

The six cached events are whole-storm ERA5 archives fetched from the Open-Meteo Historical Weather API for 14.6796° N, 120.9830° E (Barangay Marulas):

| Event | Archive window | Total rainfall |
| --- | --- | --- |
| Typhoon Pedring (Sep 2011) | 2011-09-25 → 2011-09-30 | 167.3 mm |
| Enhanced Habagat (Aug 2012) | 2012-08-05 → 2012-08-10 | 166.9 mm |
| Enhanced Habagat (Aug 2013) | 2013-08-16 → 2013-08-22 | 132.8 mm |
| Typhoon Ulysses (Nov 2020) | 2020-11-08 → 2020-11-14 | 289.9 mm |
| Typhoon Carina & Habagat (Jul 2024) | 2024-07-19 → 2024-07-27 | 198.9 mm |
| Typhoon Kristine (Oct 2024) | 2024-10-20 → 2024-10-27 | 202.1 mm |

Retrieved 2026-12-03 (UTC); see `data/storms/manifest.json` for retrieval metadata.

### Whole-storm split

| Split | Events |
| --- | --- |
| Train | Pedring 2011, Habagat 2012, Habagat 2013 |
| Validation | Carina 2024 |
| Held-out test | Kristine 2024, Ulysses 2020 |

Preprocessing is fitted only on training storms. No window crosses an event boundary.

### Reproduce

```bash
# Refresh the ERA5 archive (optional; cached CSVs are committed)
backend/.venv/bin/python ml/scripts/fetch_storms.py --data-dir data/storms

# Train + evaluate (CPU, ~3 minutes single-threaded)
backend/.venv/bin/python ml/scripts/train_quantile_gru.py
```

The training command writes `ml/artifacts/quantile_gru.pt`, `benchmarks.json` and `training_manifest.json`. The API serves only values read from that artifact; if it is absent, the UI and `/api/benchmarks` show an explicit unavailable state rather than invented numbers.

**Honest result:** on the protected test storms the Quantile-GRU does not beat the baselines. Ulysses 2020 peaks near 129 cm, far outside the range of the three training storms, and the model degrades under that domain shift. The measured table is reported as-is in the researcher console; negative results are valid findings under the recorded protocol. See `ml/artifacts/benchmarks.json` for every horizon, section and metric.

## Algorithms

- **Rainfall allocation:** each archived hourly total is uniformly allocated across 60 synthetic generator minutes (`r_t = R_h / 60`).
- **Drainage:** `d_t = max(0, d_{t-1} + c_k·r_t − λ_k·d_{t-1} − δ_k)` per corridor.
- **Filter:** trailing median (window 5) then single exponential smoothing (α = 0.30), causal only.
- **Warm-up:** forecasts are unavailable until 120 one-minute steps exist; no zero padding.
- **Forecasts:** Persistence `d_t`, Linear Trend `max(0, d_t + m_t·h)` over a 15-minute trailing slope, and a joint Quantile-GRU producing `0 ≤ q10 ≤ q50 ≤ q90` for horizons 15/30/45/60.
- **Passability:** `< 15 cm` green, `15–40 cm` amber, `> 40 cm` red, missing/warm-up gray.

Conceptual parameters (`c_k`, `λ_k`, `δ_k`) are documented planning assumptions, not calibrated hydraulic measurements. Public users never see the simulated reference depth; it is retained as a research/evaluation target.

## API

Full interactive docs at `http://localhost:8000/docs`. Key routes:

| Domain | Route | Access |
| --- | --- | --- |
| Health | `GET /api/health` | Public |
| Auth | `POST /api/auth/register`, `POST /api/auth/login`, `GET /api/auth/me` | Public / token |
| Map | `GET /api/road-sections`, `GET /api/runs/active` | Public |
| History | `GET /api/road-sections/{id}/readings` | Public |
| Forecast | `GET /api/road-sections/{id}/forecasts` | Public |
| Replay | `GET /api/scenarios`, `POST /api/runs`, `POST /api/runs/{id}/control` | Researcher |
| Benchmarks | `GET /api/benchmarks` | Researcher |
| Reports | `GET /api/reports?status=approved`, `POST /api/reports`, `PATCH /api/reports/{id}/withdraw` | Public / Reporter |
| Admin | `GET /api/admin/reports/pending`, `PATCH /api/admin/reports/{id}/review`, `PATCH /api/admin/users/{id}/role` | Administrator |

## Tests

```bash
cd backend && .venv/bin/python -m pytest          # 78 passed
cd frontend && npm test                            # 26 passed
cd frontend && npm run build                       # typecheck + production build
```

Backend tests cover the 7-table schema, every RBAC cell, moderation visibility, causal filtering, warm-up boundaries, deterministic replay, new-run isolation, model monotonicity, zero window leakage and benchmark artifact handling. Frontend tests cover MMDA boundaries, Manila-time formatting, SVG chart geometry, GeoJSON conversion and explicit unavailable states.

## Design notes

- **Palette:** warm paper (`#f2f0e9`), ink (`#12181a`), deep Tullahan teal (`#0f4d4f`) for brand/UI, with MMDA semantics reserved exclusively for flood state: green, amber, red, gray.
- **Type:** Bricolage Grotesque (display), Instrument Sans (body), IBM Plex Mono (measurements and scenario clocks).
- **Structure:** the simulation banner is persistent on every route; numerical forecasts and moderated community reports occupy visually distinct panels and never share a chart.
- **Motion:** one load entrance, hover lift on linked cards, drawn chart lines; everything rests under `prefers-reduced-motion`.

## Safety, privacy and scope

- No physical IoT, LoRa, sensors, citywide LGU integration, routing, SMS alerts, native mobile app or emergency dispatch.
- No `.env`, credentials, password hashes or database dumps are committed. `.env.example` contains placeholders only.
- Public report views omit login usernames; display names or generated aliases are shown. Approved reports have no influence on numerical forecasts.
- Account data is limited to username, salted password hash, optional display name and test observations.

## Attribution

Rainfall: ECMWF ERA5 reanalysis retrieved through the [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api). Basemap: © OpenStreetMap contributors. The Quantile-GRU is implemented with PyTorch.
