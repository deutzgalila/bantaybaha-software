import type { ReactNode } from "react";
import { Link, Navigate, useLocation } from "react-router-dom";
import { roleLabel, useAuth } from "../context/AuthContext";
import type { Role } from "../lib/types";
import { EmptyState, Loading } from "./ui";

export function RequireRole({
  roles,
  children,
}: {
  roles: Role[];
  children: ReactNode;
}) {
  const { user, status } = useAuth();
  const location = useLocation();

  if (status === "loading") return <Loading label="Checking your session" />;
  if (!user) {
    const next = encodeURIComponent(`${location.pathname}${location.search}`);
    return <Navigate to={`/auth?next=${next}`} replace />;
  }
  if (!roles.includes(user.role)) {
    return (
      <div className="wrap py-14">
        <EmptyState
          title="This workspace needs a different role"
          action={
            <Link to="/" className="btn btn-ghost">
              Back to the risk map
            </Link>
          }
        >
          You are signed in as {user.display_name || user.username} (
          {roleLabel(user.role)}). This area is limited to{" "}
          {roles.map(roleLabel).join(" or ")}. Permissions are enforced by the API,
          not just by hiding controls.
        </EmptyState>
      </div>
    );
  }
  return <>{children}</>;
}
