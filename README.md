# BantayBaha — Software Track

**Road-Level Flood Nowcasting and Risk Mapping System for Barangay Marulas, Valenzuela City Using Historical Storm Replay**

A software-only, containerized web platform that replays archived ECMWF ERA5 storm rainfall for Barangay Marulas, simulates road-level water depth along two flood-prone corridors near the Tullahan River, forecasts 15–60 minute depths with uncertainty bounds via a lightweight PyTorch Quantile-GRU, and pairs MMDA-aligned passability mapping with administrator-moderated community reporting.

> **Simulation Notice:** BantayBaha is an academic research prototype running in Historical Storm Replay Simulation Mode. Displayed depths, forecasts, and passability indicators are simulated research outputs and must not be relied upon as official emergency advisories.

## Start Here
- **Implementer Agent Runbook:** [`AGENT.md`](AGENT.md)
- **System Specification:** [`SPECS.md`](SPECS.md)
- **Manuscript Chapters (1–3):** [`docs/chapters/`](docs/chapters/)
- **Detailed Planning & Research Context:** [`docs/planning/`](docs/planning/) and [`docs/research/`](docs/research/)

## Tech Stack
- **Frontend:** React, TypeScript, Tailwind CSS, Leaflet
- **Backend & ML:** Python, FastAPI, PyTorch (Quantile-GRU + Persistence & Linear Trend baselines)
- **Database:** PostgreSQL (7 normalized tables)
- **Data Source:** Open-Meteo Historical Weather API (ERA5 hourly precipitation)
- **Packaging:** Docker Compose
