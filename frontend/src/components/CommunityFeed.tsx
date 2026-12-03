import { formatAge, formatClock, vehicleLabel } from "../lib/format";
import type { CommunityReport } from "../lib/types";
import { PassabilityBadge } from "./PassabilityBadge";
import { useNow } from "../hooks/usePoll";

const STATUS_COLOR = {
  passable: "green",
  caution: "amber",
  impassable: "red",
} as const;

export function CommunityFeed({
  reports,
  compact = false,
}: {
  reports: CommunityReport[];
  compact?: boolean;
}) {
  const now = useNow();

  return (
    <div>
      <div className="mb-3 flex items-baseline justify-between gap-2">
        <h3 className="font-display text-[16px] font-semibold">Community observations</h3>
        <span className="chip">Moderated</span>
      </div>
      <p className="mb-3 text-[12px] leading-relaxed text-muted">
        Submitted by signed-in reporters and approved by an administrator. Kept
        visually separate from numerical forecasts; a report does not measure depth.
      </p>

      {reports.length === 0 ? (
        <p className="rounded-[4px] border border-dashed border-line bg-surface-2/30 px-3 py-4 text-[12.5px] text-muted">
          No approved observations for this run yet.
        </p>
      ) : (
        <ul className={`divide-y divide-line ${compact ? "" : "rounded-[4px] border border-line bg-surface"}`}>
          {reports.map((report) => (
            <li key={report.report_id} className={compact ? "py-3" : "px-3 py-3"}>
              <div className="flex flex-wrap items-center gap-2">
                <span className="chip">Road {report.road_section_code ?? "—"}</span>
                <span className="text-[12.5px] font-medium text-ink">
                  {vehicleLabel(report.vehicle_class)}
                </span>
                <PassabilityBadge
                  color={STATUS_COLOR[report.passability_status]}
                  label={
                    report.passability_status === "passable"
                      ? "Passable"
                      : report.passability_status === "caution"
                        ? "Caution"
                        : "Impassable"
                  }
                  size="sm"
                />
                <span className="ml-auto font-mono text-[10.5px] text-muted">
                  {formatAge(report.observed_at, now)}
                </span>
              </div>
              <p className="mt-1 text-[11.5px] text-muted">
                {report.author_display} · observed {formatClock(report.observed_at)} PHT
              </p>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
