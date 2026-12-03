import { describe, expect, it } from "vitest";
import { BANDS, bandForDepth, bandPosition } from "../lib/flood";

describe("bandForDepth", () => {
  it.each([
    [0, "green"],
    [14.99, "green"],
    [15, "amber"],
    [40, "amber"],
    [40.01, "red"],
    [120, "red"],
  ])("maps %s cm to %s", (depth, colour) => {
    expect(bandForDepth(depth).color).toBe(colour);
  });

  it("returns gray Unavailable for missing telemetry, never a dry zero", () => {
    expect(bandForDepth(null).color).toBe("gray");
    expect(bandForDepth(undefined).status).toBe("unavailable");
    expect(bandForDepth(Number.NaN).color).toBe("gray");
  });

  it("exposes the three MMDA bands plus the unavailable state in order", () => {
    expect(BANDS.map((band) => band.color)).toEqual([
      "green",
      "amber",
      "red",
      "gray",
    ]);
    expect(BANDS[0].range).toBe("< 15 cm");
    expect(BANDS[1].range).toBe("15–40 cm");
    expect(BANDS[2].range).toBe("> 40 cm");
  });
});

describe("bandPosition", () => {
  it("places a depth proportionally on a 0-60 cm scale and clamps", () => {
    expect(bandPosition(0)).toBe(0);
    expect(bandPosition(30)).toBe(50);
    expect(bandPosition(90)).toBe(100);
    expect(bandPosition(null)).toBeNull();
  });
});
