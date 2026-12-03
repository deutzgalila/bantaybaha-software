import type { Severity } from "../lib/types";

interface Props {
  color: Severity;
  label: string;
  size?: "sm" | "md";
  solid?: boolean;
}

const VAR: Record<Severity, string> = {
  green: "var(--color-signal-green)",
  amber: "var(--color-signal-amber)",
  red: "var(--color-signal-red)",
  gray: "var(--color-signal-gray)",
};

const SOFT: Record<Severity, string> = {
  green: "color-mix(in srgb, var(--color-signal-green) 11%, var(--color-surface))",
  amber: "color-mix(in srgb, var(--color-signal-amber) 12%, var(--color-surface))",
  red: "color-mix(in srgb, var(--color-signal-red) 10%, var(--color-surface))",
  gray: "color-mix(in srgb, var(--color-signal-gray) 10%, var(--color-surface))",
};

export function PassabilityBadge({ color, label, size = "md", solid = false }: Props) {
  return (
    <span
      className={`inline-flex items-center gap-2 rounded-[3px] border font-medium ${
        size === "sm" ? "px-2 py-[3px] text-[11px]" : "px-2.5 py-1 text-[12.5px]"
      }`}
      style={{
        borderColor: `color-mix(in srgb, ${VAR[color]} 42%, transparent)`,
        background: solid ? VAR[color] : SOFT[color],
        color: solid ? "#fbfaf6" : VAR[color],
      }}
      data-severity={color}
    >
      <span
        aria-hidden="true"
        className={`rounded-full ${size === "sm" ? "h-1.5 w-1.5" : "h-2 w-2"}`}
        style={{ background: solid ? "#fbfaf6" : VAR[color] }}
      />
      {label}
    </span>
  );
}
