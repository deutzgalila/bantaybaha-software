-- BantayBaha — initial 7-table schema (PostgreSQL 16)
-- The FastAPI app also runs SQLAlchemy create_all() on startup, so this file is
-- the documented, explicit migration for a fresh database.

CREATE TABLE IF NOT EXISTS users (
    user_id       SERIAL PRIMARY KEY,
    username      VARCHAR(64)  NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    display_name  VARCHAR(120),
    role          VARCHAR(20)  NOT NULL DEFAULT 'reporter',
    is_active     BOOLEAN      NOT NULL DEFAULT TRUE,
    created_at    TIMESTAMPTZ  NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS road_sections (
    road_section_id SERIAL PRIMARY KEY,
    code            VARCHAR(8)   NOT NULL UNIQUE,
    name            VARCHAR(160) NOT NULL,
    barangay        VARCHAR(120) NOT NULL DEFAULT 'Barangay Marulas',
    runoff_coeff    DOUBLE PRECISION NOT NULL,
    drainage_rate   DOUBLE PRECISION NOT NULL,
    geometry_json   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS scenarios (
    scenario_id            SERIAL PRIMARY KEY,
    name                   VARCHAR(160) NOT NULL,
    storm_source           VARCHAR(255) NOT NULL,
    start_time             TIMESTAMPTZ  NOT NULL,
    end_time               TIMESTAMPTZ  NOT NULL,
    rainfall_metadata_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS replay_runs (
    run_id                SERIAL PRIMARY KEY,
    scenario_id           INTEGER NOT NULL REFERENCES scenarios(scenario_id),
    status                VARCHAR(20) NOT NULL DEFAULT 'idle',
    current_scenario_time TIMESTAMPTZ NOT NULL,
    started_at            TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_replay_runs_scenario_id ON replay_runs (scenario_id);

CREATE TABLE IF NOT EXISTS water_level_readings (
    reading_id        BIGSERIAL PRIMARY KEY,
    run_id            INTEGER NOT NULL REFERENCES replay_runs(run_id),
    road_section_id   INTEGER NOT NULL REFERENCES road_sections(road_section_id),
    scenario_time     TIMESTAMPTZ NOT NULL,
    rainfall_mm       DOUBLE PRECISION NOT NULL,
    reference_depth_cm DOUBLE PRECISION NOT NULL,
    raw_depth_cm      DOUBLE PRECISION NOT NULL,
    filtered_depth_cm DOUBLE PRECISION
);
CREATE INDEX IF NOT EXISTS ix_water_level_readings_run_id ON water_level_readings (run_id);
CREATE INDEX IF NOT EXISTS ix_water_level_readings_road_section_id ON water_level_readings (road_section_id);
CREATE INDEX IF NOT EXISTS ix_water_level_readings_scenario_time ON water_level_readings (scenario_time);

CREATE TABLE IF NOT EXISTS forecasts (
    forecast_id    BIGSERIAL PRIMARY KEY,
    run_id         INTEGER NOT NULL REFERENCES replay_runs(run_id),
    road_section_id INTEGER NOT NULL REFERENCES road_sections(road_section_id),
    issue_time     TIMESTAMPTZ NOT NULL,
    horizon_min    INTEGER NOT NULL,
    model_name     VARCHAR(32) NOT NULL,
    q10_cm         DOUBLE PRECISION,
    q50_cm         DOUBLE PRECISION NOT NULL,
    q90_cm         DOUBLE PRECISION
);
CREATE INDEX IF NOT EXISTS ix_forecasts_run_id ON forecasts (run_id);
CREATE INDEX IF NOT EXISTS ix_forecasts_road_section_id ON forecasts (road_section_id);
CREATE INDEX IF NOT EXISTS ix_forecasts_issue_time ON forecasts (issue_time);

CREATE TABLE IF NOT EXISTS community_reports (
    report_id        SERIAL PRIMARY KEY,
    run_id           INTEGER NOT NULL REFERENCES replay_runs(run_id),
    road_section_id  INTEGER NOT NULL REFERENCES road_sections(road_section_id),
    author_user_id   INTEGER NOT NULL REFERENCES users(user_id),
    vehicle_class    VARCHAR(40) NOT NULL,
    passability_status VARCHAR(40) NOT NULL,
    moderation_status VARCHAR(20) NOT NULL DEFAULT 'pending',
    moderation_reason TEXT,
    observed_at      TIMESTAMPTZ NOT NULL,
    reviewed_at      TIMESTAMPTZ
);
CREATE INDEX IF NOT EXISTS ix_community_reports_run_id ON community_reports (run_id);
CREATE INDEX IF NOT EXISTS ix_community_reports_road_section_id ON community_reports (road_section_id);
CREATE INDEX IF NOT EXISTS ix_community_reports_author_user_id ON community_reports (author_user_id);
CREATE INDEX IF NOT EXISTS ix_community_reports_moderation_status ON community_reports (moderation_status);
