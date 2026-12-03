import type { ReactNode } from "react";

export function Loading({ label = "Loading" }: { label?: string }) {
  return (
    <div className="wrap py-16" role="status" aria-live="polite">
      <p className="eyebrow mb-4">{label}</p>
      <div className="space-y-3">
        <div className="h-8 w-2/3 max-w-md animate-pulse rounded-[3px] bg-surface-2" />
        <div className="h-4 w-1/2 max-w-sm animate-pulse rounded-[3px] bg-surface-2" />
        <div className="h-40 w-full animate-pulse rounded-[6px] bg-surface-2" />
      </div>
    </div>
  );
}

export function ErrorNotice({ message }: { message: string }) {
  return (
    <div
      className="rounded-[4px] border border-signal-red/35 bg-signal-red/5 px-4 py-3 text-[13px] text-signal-red"
      role="alert"
    >
      {message}
    </div>
  );
}

export function EmptyState({
  title,
  children,
  action,
}: {
  title: string;
  children?: ReactNode;
  action?: ReactNode;
}) {
  return (
    <div className="flex flex-col items-start gap-2 rounded-[6px] border border-dashed border-line-strong bg-surface-2/35 px-6 py-8">
      <p className="font-display text-[19px] font-semibold text-ink">{title}</p>
      {children && <p className="max-w-xl text-[14px] leading-relaxed text-ink-soft">{children}</p>}
      {action && <div className="mt-2">{action}</div>}
    </div>
  );
}

export function SectionHeading({
  eyebrow,
  title,
  description,
  aside,
}: {
  eyebrow: string;
  title: string;
  description?: string;
  aside?: ReactNode;
}) {
  return (
    <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
      <div className="max-w-2xl">
        <p className="eyebrow mb-2">{eyebrow}</p>
        <h2 className="text-[26px] leading-tight sm:text-[30px]">{title}</h2>
        {description && (
          <p className="mt-2 text-[14px] leading-relaxed text-ink-soft">{description}</p>
        )}
      </div>
      {aside}
    </div>
  );
}
