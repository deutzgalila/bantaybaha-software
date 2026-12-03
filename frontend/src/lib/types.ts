export type Severity = "green" | "amber" | "red" | "gray";

export type Role = "guest" | "reporter" | "researcher" | "admin";

export interface Passability {
  color: Severity;
  status: "passable" | "caution" | "impassable" | "unavailable";
  label: string;
}

export interface RoadSection {
  road_section_id: number;
  code: string;
  name: string;
  barangay: string;
  runoff_coeff: number;
  drainage_rate: number;
  geometry_json: string;
  current_depth_cm: number | null;
  passability: Passability;
  active_run_id: number | null;
}

export interface RunSummary {
  run_id: number;
  scenario_id: number;
  scenario_name: string | null;
  storm_source: string | null;
  status: "idle" | "running" | "paused" | "completed";
  current_scenario_time: string;
  started_at: string;
  scenario_start_time: string | null;
  scenario_end_time: string | null;
  minutes_replayed: number;
  warmup: boolean;
  warmup_remaining_minutes: number;
}

export interface ActiveRunResponse {
  run: RunSummary | null;
}

export interface Reading {
  scenario_time: string;
  rainfall_mm: number;
  reference_depth_cm: number;
  raw_depth_cm: number;
  filtered_depth_cm: number | null;
}

export interface ReadingsResponse {
  run_id: number | null;
  road_section_id: number;
  warmup: boolean;
  minutes_replayed: number;
  readings: Reading[];
  latest: Reading | null;
  latest_passability: Passability;
}

export interface Quantiles {
  q10: number | null;
  q50: number | null;
  q90: number | null;
}

export interface ForecastHorizon {
  horizon_min: number;
  models: {
    quantile_gru: Quantiles | null;
    persistence: Quantiles | null;
    linear_trend: Quantiles | null;
  };
  median_passability: Passability;
}

export interface ForecastsResponse {
  run_id: number | null;
  road_section_id: number;
  available: boolean;
  reason: "warmup" | "no_run" | "not_issued" | "ok";
  warmup?: boolean;
  minutes_replayed?: number;
  warmup_remaining_minutes?: number;
  issue_time: string | null;
  horizons: ForecastHorizon[];
}

export interface CommunityReport {
  report_id: number;
  run_id: number;
  road_section_id: number;
  road_section_code: string | null;
  vehicle_class: string;
  passability_status: "passable" | "caution" | "impassable";
  moderation_status: "pending" | "approved" | "rejected" | "withdrawn";
  moderation_reason: string | null;
  observed_at: string;
  reviewed_at: string | null;
  author_display: string;
}

export interface User {
  user_id: number;
  username: string;
  display_name: string | null;
  role: Role;
  is_active: boolean;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface Scenario {
  scenario_id: number;
  name: string;
  storm_source: string;
  start_time: string;
  end_time: string;
  duration_minutes: number;
  total_mm: number | null;
  peak_hourly_mm: number | null;
  slug: string | null;
  latitude: number | null;
  longitude: number | null;
}

export interface BenchmarkMetric {
  mae_cm: number;
  rmse_cm: number;
  pinball_cm: number;
  coverage_80: number | null;
  n: number;
}

export interface BenchmarksResponse {
  available: boolean;
  reason?: string;
  detail?: string;
  generated_at?: string;
  split?: Record<string, string[]>;
  test_events?: string[];
  training?: Record<string, string | number>;
  horizons: Record<
    string,
    Record<string, Record<string, BenchmarkMetric>>
  >;
}
