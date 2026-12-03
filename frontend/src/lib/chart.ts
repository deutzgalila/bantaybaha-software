/** Minimal SVG path geometry for the fan and trend charts. */

export interface Point {
  x: number;
  y: number;
}

export function scale(
  value: number,
  domainMin: number,
  domainMax: number,
  rangeMin: number,
  rangeMax: number,
): number {
  if (domainMax === domainMin) return rangeMin;
  const ratio = (value - domainMin) / (domainMax - domainMin);
  return rangeMin + ratio * (rangeMax - rangeMin);
}

export function linePath(points: Point[]): string {
  if (points.length === 0) return "";
  return points
    .map((point, index) => `${index === 0 ? "M" : "L"} ${round(point.x)} ${round(point.y)}`)
    .join(" ");
}

/** Closed band between an upper and lower edge (same x order). */
export function areaPath(upper: Point[], lower: Point[]): string {
  if (upper.length === 0 || lower.length === 0) return "";
  const top = upper.map((point, index) => `${index === 0 ? "M" : "L"} ${round(point.x)} ${round(point.y)}`).join(" ");
  const bottom = [...lower].reverse().map((point) => `L ${round(point.x)} ${round(point.y)}`).join(" ");
  return `${top} ${bottom} Z`;
}

function round(value: number): number {
  return Math.round(value * 100) / 100;
}
