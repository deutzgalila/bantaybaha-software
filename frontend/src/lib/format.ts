/** Display formatting. All scenario times render in Asia/Manila. */

const CLOCK = new Intl.DateTimeFormat("en-PH", {
  timeZone: "Asia/Manila",
  hour: "2-digit",
  minute: "2-digit",
  hour12: false,
});

const DATE = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Asia/Manila",
  day: "2-digit",
  month: "short",
  year: "numeric",
});

const VEHICLE_LABELS: Record<string, string> = {
  motorcycle: "Motorcycle",
  sedan: "Sedan / car",
  suv_van: "SUV / van",
  truck: "Truck",
  other: "Other vehicle",
};

export function formatDepth(value: number | null | undefined): string {
  if (value === null || value === undefined || Number.isNaN(value)) return "—";
  return value.toFixed(1);
}

export function formatClock(iso: string | null | undefined): string {
  if (!iso) return "—";
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return "—";
  return CLOCK.format(date);
}

export function formatDate(iso: string | null | undefined): string {
  if (!iso) return "—";
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return "—";
  return DATE.format(date);
}

export function formatAge(
  iso: string | null | undefined,
  now: Date = new Date(),
): string {
  if (!iso) return "—";
  const then = new Date(iso);
  if (Number.isNaN(then.getTime())) return "—";
  const seconds = Math.max(0, Math.round((now.getTime() - then.getTime()) / 1000));
  if (seconds < 45) return "just now";
  const minutes = Math.round(seconds / 60);
  if (minutes < 60) return `${minutes} min ago`;
  const hours = Math.round(minutes / 60);
  if (hours < 24) return `${hours} h ago`;
  return `${Math.round(hours / 24)} d ago`;
}

export function formatSigned(value: number | null | undefined): string {
  if (value === null || value === undefined || Number.isNaN(value)) return "—";
  const rounded = value.toFixed(1);
  if (Math.abs(value) < 0.05) return "0.0";
  return (value > 0 ? "+" : "") + rounded.replace("-", "−");
}

export function vehicleLabel(value: string): string {
  return VEHICLE_LABELS[value] ?? value;
}

export function passabilityLabel(value: string): string {
  return value.charAt(0).toUpperCase() + value.slice(1);
}
