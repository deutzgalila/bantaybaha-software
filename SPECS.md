# BantayBaha — System Specification (`SPECS.md`)

**Project Title:** *BantayBaha: Road-Level Flood Nowcasting and Risk Mapping System for Barangay Marulas, Valenzuela City Using Historical Storm Replay*  
**Source Alignment:** Derived directly from [Chapter 1.md](docs/chapters/Chapter_1.md), [Chapter 2.md](docs/chapters/Chapter_2.md), and [Chapter 3.md](docs/chapters/Chapter_3.md)  
**Target Beneficiary:** **Barangay Marulas, Valenzuela City only** (Barangay Marulas Officials / BDRRMC Personnel, Residents, Local Commuters, and Motorists)  
**Current Development Stage:** Iterative Development (Partial Prototype — ~50%; no final benchmark or survey results claimed yet)

---

## 1. Scope & Non-Goals

### 1.1 In Scope
- **Study Area:** Two representative low-lying, flood-prone road corridors in **Barangay Marulas, Valenzuela City** near the Tullahan River (**Road Section A** and **Road Section B**, e.g., MacArthur Highway–Tullahan corridor).
- **Historical Storm Replay Engine:** Software-only simulation converting archived ECMWF ERA5 hourly rainfall (via Open-Meteo Historical Weather API) into minute-by-minute estimated road water depths using a conceptual drainage model + causal two-stage filter.
- **Short-Term Probabilistic Nowcasting:** PyTorch **Quantile-GRU** forecasting road water depth at **15, 30, 45, and 60 minutes** ahead (10th, 50th, and 90th percentiles), updated every **5 scenario minutes**, benchmarked against **Persistence** and **Linear Trend** baselines.
- **Interactive Web GIS Portal:** Responsive desktop/mobile browser SPA (React, TypeScript, Tailwind CSS, Leaflet) displaying color-coded MMDA passability indicators, historical depth trends, uncertainty fan charts, and approved community reports.
- **Moderated Community Reporting:** Role-based passability observation submission (`Pending` → `Approved` / `Rejected` / `Withdrawn`), strictly separated from numerical forecast data.
- **Reproducible Packaging:** Containerized local stack via **Docker Compose** runnable on standard student laptops (8–16 GB RAM), with optional lightweight hosted web build for Beta Testing.

### 1.2 Explicit Non-Goals (Do Not Build)
- **No physical hardware:** No ultrasonic sensors, ESP32/Arduino microcontrollers, LoRa gateways, or solar panels.
- **No citywide / external LGU scope:** No Valenzuela City LGU / CDRRMO enterprise integration and no neighboring barangays.
- **No native mobile app:** Web browser only (responsive for mobile & desktop viewports).
- **No operational safety/dispatch features:** No turn-by-turn vehicle routing, SMS/push emergency alerts, emergency dispatch, or real-time vehicle safety certification.
- **No unverified public posting:** Unmoderated community reports must never appear on the public map.

### 1.3 Mandatory Safety & Simulation Banner
- Every view in the web application **must** render a persistent, high-visibility top banner:
  > **HISTORICAL STORM REPLAY SIMULATION MODE** — Displayed depths, forecasts, and passability indicators are simulated research outputs and must not be used as official emergency advisories.

---

## 2. Technology Stack & Architecture

| Layer | Technologies | Responsibilities |
| :--- | :--- | :--- |
| **Client Layer** | React, TypeScript, Tailwind CSS, Leaflet | Responsive SPA, Barangay Marulas map & corridor overlays, MMDA passability badges, 15–60 min quantile fan charts, role-based dashboards |
| **Backend & ML Service** | Python, FastAPI, PyTorch | REST API, JWT authentication & RBAC, storm replay & causal filter engine, Quantile-GRU + baseline inference, community report moderation |
| **Persistence Layer** | PostgreSQL | 7 normalized relational tables isolating runs, readings, forecasts, accounts, and moderated reports |
| **External Data** | Open-Meteo Historical Weather API (ERA5) | Offline/archived hourly precipitation fetch for Barangay Marulas coordinates |
| **Packaging & VCS** | Docker Compose, Git | Reproducible multi-container local stack (`frontend`, `backend`, `postgres`) |

---

## 3. User Roles & Access Control (RBAC)

Authentication uses signed **JSON Web Tokens (JWT)** and salted password hashing (bcrypt/Argon2). Usernames remain hidden from public map views.

| Capability | Guest (Public) | Reporter | Researcher | Administrator |
| :--- | :---: | :---: | :---: | :---: |
| View public risk map, current depths & MMDA badges | Yes | Yes | Yes | Yes |
| Inspect historical trends & 15–60 min quantile forecasts | Yes | Yes | Yes | Yes |
| View `Approved` community reports feed | Yes | Yes | Yes | Yes |
| Register / Sign In / Sign Out | Yes | Yes | Yes | Yes |
| Submit passability report (saved as `Pending`) | No | Yes | No | No |
| Withdraw own passability report (`Withdrawn`) | No | Yes | No | No |
| Select storm scenario & control replay (`Play`/`Pause`/`Reset`) | No | No | Yes | No |
| Inspect Quantile-GRU vs. Baseline benchmark metrics | No | No | Yes | No |
| View `Pending` reports queue & `Approve` / `Reject` | No | No | No | Yes |
| Manage user role assignments | No | No | No | Yes |

---

## 4. Core Algorithms & Domain Rules

### 4.1 Historical Storm Replay & Conceptual Drainage
1. Retrieve archived ERA5 hourly precipitation totals $R_h$ (mm) for Barangay Marulas via Open-Meteo Historical API.
2. Uniformly distribute each completed hourly total across its 60 scenario minutes:
   $$r_t = \frac{R_h}{60}$$
   - **Strict Causality Rule:** Future hourly totals must never leak into current features or replay steps.
3. For each road section $k \in \{A, B\}$, update simulated reference depth $d_t^{\text{ref}}$ (cm) at every scenario minute $t$:
   $$d_t^{\text{ref}} = \max\!\left(0,\; d_{t-1}^{\text{ref}} + c_k \cdot r_t - \lambda_k \cdot d_{t-1}^{\text{ref}} - \delta_k\right)$$
   - $c_k$: runoff-to-depth conversion factor
   - $\lambda_k$: proportional drainage recession coefficient
   - $\delta_k$: constant infiltration and drainage loss
4. Retain $d_t^{\text{ref}}$ as the ground-truth evaluation target and generate noisy observed reading $y_t$ by adding light simulated sensor noise.

### 4.2 Causal Two-Stage Signal Filter & Warm-Up Policy
1. **Trailing Median Filter** (sliding window $W$):
   $$\tilde{y}_t = \operatorname{median}(y_{t-W+1}, \dots, y_t)$$
2. **Single Exponential Smoothing** ($0 < \alpha \le 1$):
   $$\hat{d}_t = \alpha \tilde{y}_t + (1 - \alpha)\hat{d}_{t-1}$$
3. **Warm-Up Rule:** Before a full **2-hour lookback window (120 one-minute steps)** is accumulated in a replay run, forecasts **must** be returned and displayed as `Unavailable` (Gray)—never zero-padded.

### 4.3 Quantile-GRU Nowcasting & Baseline Models
- **Trigger Cadence:** Issued every **5 scenario minutes** once $\ge 120$ minutes of filtered history exist.
- **Inputs:** 2-hour lookback window (120 one-minute steps) of filtered depth history $\hat{d}$ and completed-hour rainfall features for both road sections.
- **Outputs:** Predicted water depths (cm) at horizons $h \in \{15, 30, 45, 60\}$ minutes across three quantiles $\tau \in \{0.10, 0.50, 0.90\}$.
- **Model Architecture:** Compact PyTorch GRU (**1–2 GRU layers**, **32–64 hidden units**), Adam optimizer, early stopping on validation loss.
- **Structural Guarantees:** Enforce nonnegativity and monotonic quantile ordering ($\hat{q}_{0.10} \le \hat{q}_{0.50} \le \hat{q}_{0.90}$) by predicting a nonnegative lower bound via `softplus`/`ReLU` and adding nonnegative increments for median and upper quantiles.
- **Training Loss (Pinball / Quantile Loss):**
  $$\mathcal{L}_\tau(y, \hat{y}) = \max\!\big(\tau(y - \hat{y}),\; (\tau - 1)(y - \hat{y})\big)$$
  averaged across all horizons $h$ and quantiles $\tau$.
- **Mandatory Baselines (compared against Quantile-GRU $\hat{q}_{0.50}$):**
  1. **Persistence Baseline:** $\hat{d}_{t+h}^{\text{pers}} = \hat{d}_t$
  2. **Linear Trend Baseline:** $\hat{d}_{t+h}^{\text{lin}} = \max(0,\; \hat{d}_t + m_t \cdot h)$, where $m_t$ is the recent trailing rate of rise/recession.

### 4.4 MMDA-Aligned Vehicle Passability Classification
Applied to both current filtered depths $\hat{d}_t$ and forecasted median depths $\hat{q}_{0.50}$:

| Depth Band (cm) | Approximate MMDA Gauge | Passability Classification | Map Color |
| :--- | :--- | :--- | :--- |
| $0 \le d < 15$ | Below Gutter-Deep | Passable to All Vehicles | **Green** |
| $15 \le d \le 40$ | Gutter-Deep to Half-Tire | Caution / Not Advisable for Light Vehicles | **Amber** |
| $d > 40$ | Knee-Deep to Tire-Deep+ | Not Passable to Light Vehicles / High Risk | **Red** |
| Warm-up / Missing | Unavailable Telemetry | Unavailable | **Gray** |

### 4.5 Community Reporting Workflow
- Fields: `road_section_id` (Road A or B), `vehicle_class` (e.g., motorcycle, sedan, SUV/van, truck), `passability_status`, `observed_at`, linked to active `run_id`.
- State transitions:
  - `Pending` (default on submit; visible only to author and Administrators)
  - `Pending` → `Approved` (Administrator action; shown on public map in a dedicated community feed separate from numerical forecasts)
  - `Pending` → `Rejected` (Administrator action; hidden from public view, optional `moderation_reason`)
  - `Pending` / `Approved` → `Withdrawn` (Author action; removed from public display)

---

## 5. Database Schema (PostgreSQL — 7 Tables)

All telemetry, forecasts, and community reports are scoped by `run_id` and `road_section_id` so restarting a replay creates a clean run without overwriting prior runs, and numerical forecasts remain strictly independent from user reports.

1. **`users`**: `user_id` (PK, INT), `username` (UK, VARCHAR), `password_hash` (VARCHAR), `display_name` (VARCHAR), `role` (VARCHAR: `guest`|`reporter`|`researcher`|`admin`), `is_active` (BOOLEAN), `created_at` (TIMESTAMP)
2. **`road_sections`**: `road_section_id` (PK, INT), `code` (UK, VARCHAR), `name` (VARCHAR), `barangay` (VARCHAR — `'Barangay Marulas'`), `runoff_coeff` (FLOAT), `drainage_rate` (FLOAT), `geometry_json` (TEXT — GeoJSON polyline)
3. **`scenarios`**: `scenario_id` (PK, INT), `name` (VARCHAR), `storm_source` (VARCHAR), `start_time` (TIMESTAMP), `end_time` (TIMESTAMP), `rainfall_metadata_json` (TEXT)
4. **`replay_runs`**: `run_id` (PK, INT), `scenario_id` (FK → `scenarios`), `status` (VARCHAR: `idle`|`running`|`paused`|`completed`), `current_scenario_time` (TIMESTAMP), `started_at` (TIMESTAMP)
5. **`water_level_readings`**: `reading_id` (PK, BIGINT), `run_id` (FK → `replay_runs`), `road_section_id` (FK → `road_sections`), `scenario_time` (TIMESTAMP), `rainfall_mm` (FLOAT), `reference_depth_cm` (FLOAT), `raw_depth_cm` (FLOAT), `filtered_depth_cm` (FLOAT)
6. **`forecasts`**: `forecast_id` (PK, BIGINT), `run_id` (FK → `replay_runs`), `road_section_id` (FK → `road_sections`), `issue_time` (TIMESTAMP), `horizon_min` (INT: `15`|`30`|`45`|`60`), `model_name` (VARCHAR: `quantile_gru`|`persistence`|`linear_trend`), `q10_cm` (FLOAT, nullable for point baselines), `q50_cm` (FLOAT), `q90_cm` (FLOAT, nullable for point baselines)
7. **`community_reports`**: `report_id` (PK, INT), `run_id` (FK → `replay_runs`), `road_section_id` (FK → `road_sections`), `author_user_id` (FK → `users`), `vehicle_class` (VARCHAR), `passability_status` (VARCHAR), `moderation_status` (VARCHAR: `pending`|`approved`|`rejected`|`withdrawn`), `moderation_reason` (TEXT, nullable), `observed_at` (TIMESTAMP), `reviewed_at` (TIMESTAMP, nullable)

---

## 6. REST API Contract (FastAPI)

| Domain | Method & Endpoint | Allowed Roles | Purpose |
| :--- | :--- | :--- | :--- |
| **Auth** | `POST /api/auth/register` | Public | Register new `reporter` account (hashed password) |
| **Auth** | `POST /api/auth/login` | Public | Verify credentials and issue signed JWT |
| **Auth** | `GET /api/auth/me` | Authenticated | Return current user profile & role |
| **Public Map** | `GET /api/road-sections` | Public | List Road Section A & B metadata + GeoJSON + latest depth/passability |
| **Public Map** | `GET /api/runs/active` | Public | Get active replay run status, current scenario timestamp, and warm-up flag |
| **Public Map** | `GET /api/road-sections/{id}/readings` | Public | Fetch historical minute-by-minute filtered depth trend for active run |
| **Public Map** | `GET /api/road-sections/{id}/forecasts` | Public | Fetch latest 15/30/45/60-min `q10`/`q50`/`q90` & baseline forecasts (or `Unavailable` during warm-up) |
| **Replay** | `GET /api/scenarios` | Researcher | List curated archived ERA5 storm scenarios |
| **Replay** | `POST /api/runs` | Researcher | Create a new replay run for a selected scenario |
| **Replay** | `POST /api/runs/{id}/control` | Researcher | Control replay state (`play`, `pause`, `reset`, or step) |
| **Benchmarks** | `GET /api/benchmarks` | Researcher | Return offline held-out storm comparison metrics (MAE, RMSE, Pinball Loss, Coverage80%) per horizon |
| **Reports** | `GET /api/reports?status=approved` | Public | List `Approved` community reports for active run (author usernames omitted) |
| **Reports** | `POST /api/reports` | Reporter | Submit new passability observation (created with `moderation_status=pending`) |
| **Reports** | `PATCH /api/reports/{id}/withdraw` | Reporter (Owner) | Set own report to `withdrawn` |
| **Admin** | `GET /api/admin/reports/pending` | Administrator | List `Pending` community reports queue |
| **Admin** | `PATCH /api/admin/reports/{id}/review` | Administrator | Approve or Reject report (with optional `moderation_reason`) |
| **Admin** | `PATCH /api/admin/users/{id}/role` | Administrator | Update user role (`reporter`, `researcher`, `admin`) |

---

## 7. Frontend Views Specification (5 Connected Views)

Neutral slate-and-white civic dashboard built with Tailwind CSS + Leaflet so semantic MMDA colors (`Green`, `Amber`, `Red`, `Gray`) stand out on desktop and mobile browsers:

1. **Public Flood Risk Map & Road-List View:** Interactive Leaflet map centered on Barangay Marulas (Tullahan River + Road Section A & B color-coded polylines) paired with a synchronized sidebar showing current depth (cm), MMDA passability badge, and a separate feed of `Approved` community reports.
2. **Road Section Detail & Forecast Chart View:** Opens on selecting Road Section A or B; shows current depth, MMDA status badge, historical depth trend, and a 15/30/45/60-minute Quantile-GRU chart with shaded 10th–90th percentile uncertainty bands (or explicit `Unavailable — Warm-up Period` state).
3. **Community Report Submission View (Reporter):** Form to pick Road Section A/B, vehicle class, and observed passability status; lists user's own submissions with status badges (`Pending`/`Approved`/`Rejected`/`Withdrawn`) and a `Withdraw` action.
4. **Researcher Storm Replay & Model Comparison Console (Researcher):** Archived storm scenario selector, `Play`/`Pause`/`Reset` controls, current scenario clock, and a comparison table of Quantile-GRU vs. Persistence and Linear Trend metrics (`MAE`, `RMSE`, `Pinball Loss`, `Coverage80%`).
5. **Administrator Moderation Dashboard (Administrator):** Pending community reports queue with `Approve`/`Reject` actions and optional reason note, plus a user role management table.

---

## 8. Offline Model Benchmarking & Evaluation Protocol

### 8.1 Storm Dataset Partitioning (Zero Window Leakage)
- Curate **5 to 6 documented Metro Manila heavy-rainfall / typhoon events** from Open-Meteo ERA5 (e.g., Enhanced Habagat 2012/2013, Typhoon Ulysses 2020, Typhoon Carina/Habagat 2024, Typhoon Kristine 2024).
- Partition strictly by **whole storm event**: **3–4 Training storms**, **1 Validation storm**, **1–2 Held-Out Test storms**.
- Fit all preprocessing/scaling parameters strictly on training storms only.
- Score 15-, 30-, 45-, and 60-minute forecasts (issued every 5 scenario minutes) against simulated ground-truth reference depth $d_t^{\text{ref}}$ using:
  - **MAE** (cm), **RMSE** (cm), **Pinball Loss** (cm), and **$\text{Coverage}_{80\%}$** (target $\approx 80\%$).

### 8.2 Software Quality Evaluation (ISO/IEC 25010:2023)
- **Alpha Testing (5 IT/CCS Experts at OLFU–Valenzuela):** Evaluates **5 characteristics** — *Functional Suitability, Performance Efficiency, Interaction Capability, Reliability,* and *Security*.
- **Beta Testing (30 Barangay Marulas End-Users — residents, local commuters, motorists, incl. OLFU–Valenzuela commuters):** Evaluates **3 characteristics** — *Functional Suitability, Performance Efficiency,* and *Interaction Capability*.
- **Excluded Characteristics:** *Compatibility, Maintainability, Flexibility,* and *Safety*.
- **Scoring:** 5-point Likert scale (`5 = Highly Acceptable` to `1 = Unacceptable`), aggregated via **Weighted Arithmetic Mean** $\frac{\sum (f \cdot w)}{N}$.
- **Ethics & Privacy (RA 10173):** Informed consent notice at the start of the survey, voluntary withdrawal, minimal data collection, hashed passwords, hidden usernames on public views, anonymized survey aggregation.

---

## 9. Delivery Milestones (50% Progress vs. 100% Completion)

| Milestone | Scope / Deliverables |
| :--- | :--- |
| **50% Prototype (Current Phase 3)** | Docker Compose stack (`frontend`, `backend`, `postgres`), 7-table PostgreSQL schema, Open-Meteo ERA5 fetch + conceptual drainage replay + causal filter, Persistence & Linear Trend baselines, initial Leaflet map of Barangay Marulas with Road Section A & B overlays + simulation banner, basic JWT auth & report submission form |
| **100% System (Final Defense)** | Trained PyTorch Quantile-GRU (`q10`/`q50`/`q90` across 15–60 min horizons) with nonnegativity/monotonicity enforced, complete 5-view RBAC frontend (fan charts, Researcher replay & benchmark console, Admin moderation & role panel), offline held-out storm benchmark table, and completed Alpha (5 IT Experts) + Beta (30 Barangay Marulas End-Users) ISO/IEC 25010:2023 evaluations |
