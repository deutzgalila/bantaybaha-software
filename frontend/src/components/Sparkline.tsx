import { linePath, scale, type Point } from "../lib/chart";
import type { Reading } from "../lib/types";

export function Sparkline({
  readings,
  width = 120,
  height = 34,
  color = "var(--color-brand)",
}: {
  readings: Reading[];
  width?: number;
  height?: number;
  color?: string;
}) {
  const values = readings
    .map((reading) => reading.filtered_depth_cm)
    .filter((value): value is number => value !== null);
  if (values.length < 2) {
    return (
      <svg width={width} height={height} aria-hidden="true">
        <line
          x1="0"
          y1={height - 1}
          x2={width}
          y2={height - 1}
          stroke="var(--color-line)"
          strokeDasharray="2 3"
        />
      </svg>
    );
  }
  const maxValue = Math.max(60, ...values);
  const points: Point[] = values.map((value, index) => ({
    x: scale(index, 0, values.length - 1, 0, width),
    y: scale(value, 0, maxValue, height - 2, 2),
  }));
  return (
    <svg width={width} height={height} aria-hidden="true" className="overflow-visible">
      <path
        d={linePath(points)}
        fill="none"
        stroke={color}
        strokeWidth="1.6"
        strokeLinejoin="round"
      />
    </svg>
  );
}
