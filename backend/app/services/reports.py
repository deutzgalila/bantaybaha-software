"""Report serialization helpers (public usernames are never exposed)."""

from __future__ import annotations

from app.db.models import CommunityReport, User
from app.services.scenarios import as_utc
from app.schemas import ReportOut


def public_author_display(user: User) -> str:
    if user.display_name and user.display_name.strip():
        return user.display_name.strip()
    return f"Reporter-{user.user_id:04d}"


def serialize_report(
    report: CommunityReport, road_section_code: str | None, author: User
) -> ReportOut:
    return ReportOut(
        report_id=report.report_id,
        run_id=report.run_id,
        road_section_id=report.road_section_id,
        road_section_code=road_section_code,
        vehicle_class=report.vehicle_class,
        passability_status=report.passability_status,
        moderation_status=report.moderation_status,
        moderation_reason=report.moderation_reason,
        observed_at=as_utc(report.observed_at),
        reviewed_at=as_utc(report.reviewed_at) if report.reviewed_at else None,
        author_display=public_author_display(author),
    )
