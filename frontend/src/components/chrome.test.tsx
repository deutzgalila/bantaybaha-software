import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { PassabilityBadge } from "../components/PassabilityBadge";
import { SimulationBanner } from "../components/SimulationBanner";

describe("SimulationBanner", () => {
  it("renders the mandatory simulation disclaimer on every route shell", () => {
    render(<SimulationBanner />);
    expect(
      screen.getByText(/Historical Storm Replay Simulation Mode/i),
    ).toBeInTheDocument();
    expect(
      screen.getByText(/must not be used as official emergency advisories/i),
    ).toBeInTheDocument();
  });
});

describe("PassabilityBadge", () => {
  it("exposes the semantic severity to assistive tech", () => {
    const { rerender } = render(<PassabilityBadge color="green" label="Passable" />);
    expect(screen.getByText("Passable").closest("[data-severity]")).toHaveAttribute(
      "data-severity",
      "green",
    );
    rerender(<PassabilityBadge color="red" label="Impassable" />);
    expect(screen.getByText("Impassable").closest("[data-severity]")).toHaveAttribute(
      "data-severity",
      "red",
    );
  });
});
