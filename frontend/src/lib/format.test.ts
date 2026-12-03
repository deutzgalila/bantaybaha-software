import { describe, expect, it } from "vitest";
import {
  formatAge,
  formatClock,
  formatDate,
  formatDepth,
  formatSigned,
  vehicleLabel,
} from "../lib/format";

describe("formatDepth", () => {
  it("renders one decimal place and an em dash for missing values", () => {
    expect(formatDepth(23.456)).toBe("23.5");
    expect(formatDepth(0)).toBe("0.0");
    expect(formatDepth(null)).toBe("—");
  });
});

describe("Manila scenario time", () => {
  it("formats UTC scenario instants in Asia/Manila", () => {
    expect(formatClock("2024-07-24T02:05:00+00:00")).toBe("10:05");
    expect(formatClock(null)).toBe("—");
  });

  it("formats storm dates without a year-less ambiguity", () => {
    expect(formatDate("2020-11-11T00:00:00+00:00")).toBe("11 Nov 2020");
    expect(formatDate(null)).toBe("—");
  });
});

describe("formatAge", () => {
  const now = new Date("2026-12-04T10:00:00Z");
  it("describes freshness at human scale", () => {
    expect(formatAge("2026-12-04T09:59:40Z", now)).toBe("just now");
    expect(formatAge("2026-12-04T09:57:00Z", now)).toBe("3 min ago");
    expect(formatAge("2026-12-04T08:00:00Z", now)).toBe("2 h ago");
    expect(formatAge("2026-12-01T10:00:00Z", now)).toBe("3 d ago");
  });
});

describe("formatSigned", () => {
  it("uses explicit signs and a true minus glyph", () => {
    expect(formatSigned(1.24)).toBe("+1.2");
    expect(formatSigned(-1.25)).toBe("−1.3");
    expect(formatSigned(0)).toBe("0.0");
  });
});

describe("vehicleLabel", () => {
  it("turns stored classes into plain language", () => {
    expect(vehicleLabel("suv_van")).toBe("SUV / van");
    expect(vehicleLabel("motorcycle")).toBe("Motorcycle");
  });
});
