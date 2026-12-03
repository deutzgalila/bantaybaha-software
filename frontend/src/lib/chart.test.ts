import { describe, expect, it } from "vitest";
import { areaPath, linePath, scale } from "../lib/chart";

describe("scale", () => {
  it("maps a value domain onto a pixel range, including inversion", () => {
    expect(scale(0, 0, 100, 0, 200)).toBe(0);
    expect(scale(50, 0, 100, 0, 200)).toBe(100);
    expect(scale(50, 0, 100, 200, 0)).toBe(100);
  });
});

describe("linePath", () => {
  it("builds an SVG path from points and handles the empty case", () => {
    expect(linePath([])).toBe("");
    expect(
      linePath([
        { x: 0, y: 10 },
        { x: 5, y: 20 },
      ]),
    ).toBe("M 0 10 L 5 20");
  });
});

describe("areaPath", () => {
  it("closes the uncertainty band between upper and lower edges", () => {
    const path = areaPath(
      [
        { x: 0, y: 5 },
        { x: 10, y: 5 },
      ],
      [
        { x: 0, y: 15 },
        { x: 10, y: 15 },
      ],
    );
    expect(path.startsWith("M 0 5")).toBe(true);
    expect(path).toContain("L 10 5");
    expect(path).toContain("L 10 15");
    expect(path.endsWith("Z")).toBe(true);
  });
});
