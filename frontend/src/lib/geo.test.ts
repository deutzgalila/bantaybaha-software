import { describe, expect, it } from "vitest";
import { parseGeometry, sectionsBounds } from "../lib/geo";
import type { RoadSection } from "../lib/types";

const section = (code: string, geometry: object): RoadSection => ({
  road_section_id: 1,
  code,
  name: `Section ${code}`,
  barangay: "Barangay Marulas",
  runoff_coeff: 2.8,
  drainage_rate: 0.013,
  geometry_json: JSON.stringify(geometry),
  current_depth_cm: null,
  passability: { color: "gray", status: "unavailable", label: "Unavailable" },
  active_run_id: null,
});

describe("parseGeometry", () => {
  it("converts GeoJSON [lon, lat] into Leaflet [lat, lon]", () => {
    const points = parseGeometry(
      JSON.stringify({
        type: "LineString",
        coordinates: [
          [120.98, 14.68],
          [120.99, 14.69],
        ],
      }),
    );
    expect(points).toEqual([
      [14.68, 120.98],
      [14.69, 120.99],
    ]);
  });

  it("returns an empty list for malformed geometry rather than throwing", () => {
    expect(parseGeometry("not json")).toEqual([]);
    expect(parseGeometry(JSON.stringify({ type: "Point" }))).toEqual([]);
  });
});

describe("sectionsBounds", () => {
  it("flattens both corridors into one bounds collection", () => {
    const sections = [
      section("A", { type: "LineString", coordinates: [[120.98, 14.68]] }),
      section("B", { type: "LineString", coordinates: [[120.97, 14.67]] }),
    ];
    expect(sectionsBounds(sections)).toHaveLength(2);
  });
});
