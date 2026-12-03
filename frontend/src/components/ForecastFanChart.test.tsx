import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { ForecastFanChart } from "../components/ForecastFanChart";
import type { ForecastsResponse } from "../lib/types";

const base: ForecastsResponse = {
  run_id: 1,
  road_section_id: 1,
  available: false,
  reason: "warmup",
  warmup: true,
  minutes_replayed: 40,
  warmup_remaining_minutes: 80,
  issue_time: null,
  horizons: [],
};

describe("ForecastFanChart", () => {
  it("shows an explicit warm-up state instead of zero-filled forecasts", () => {
    render(<ForecastFanChart forecasts={base} />);
    expect(screen.getByText("Unavailable")).toBeInTheDocument();
    expect(screen.getByText(/80 scenario minutes/i)).toBeInTheDocument();
  });

  it("draws horizons and labels baselines without inventing a GRU interval", () => {
    const withBaselines: ForecastsResponse = {
      ...base,
      available: true,
      reason: "ok",
      warmup: false,
      issue_time: "2024-07-24T02:00:00Z",
      horizons: [15, 30, 45, 60].map((horizon) => ({
        horizon_min: horizon,
        models: {
          quantile_gru: null,
          persistence: { q10: null, q50: 12.5, q90: null },
          linear_trend: { q10: null, q50: 13.1, q90: null },
        },
        median_passability: {
          color: "green",
          status: "passable",
          label: "Passable to all vehicles",
        },
      })),
    };
    render(<ForecastFanChart forecasts={withBaselines} />);
    expect(screen.getByText("+15 min")).toBeInTheDocument();
    expect(screen.getByText("+60 min")).toBeInTheDocument();
    expect(screen.getByText(/only the two transparent baselines/i)).toBeInTheDocument();
    expect(screen.queryByText(/10th–90th percentile/i)).not.toBeInTheDocument();
  });
});
