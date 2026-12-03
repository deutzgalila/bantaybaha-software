"""Community report submission, public feed and author withdrawal."""

from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import CommunityReport, RoadSection, User
from app.db.session import get_db
from app.schemas import ReportCreate, ReportOut
from app.services.reports import serialize_report
from app.services.runs import find_active_run, visible_run
from app.services.security import get_current_user, require_roles

router = APIRouter(prefix="/api/reports", tags=["reports"])


@router.post("", response_model=ReportOut, status_code=status.HTTP_201_CREATED)
def submit_report(
    payload: ReportCreate,
    user: User = Depends(require_roles("reporter")),
    db: Session = Depends(get_db),
):
    section = db.get(RoadSection, payload.road_section_id)
    if section is None:
        raise HTTPException(status_code=404, detail="Road section not found")

    run = find_active_run(db)
    if run is None:
        raise HTTPException(
            status_code=409,
            detail="No active replay run — observations are tied to a replay run",
        )

    observed_at = payload.observed_at or run.current_scenario_time
    if observed_at.tzinfo is None:
        observed_at = observed_at.replace(tzinfo=timezone.utc)

    report = CommunityReport(
        run_id=run.run_id,
        road_section_id=section.road_section_id,
        author_user_id=user.user_id,
        vehicle_class=payload.vehicle_class,
        passability_status=payload.passability_status,
        moderation_status="pending",
        observed_at=observed_at,
    )
    db.add(report)
    db.commit()
    db.refresh(report)
    return serialize_report(report, section.code, user)


@router.get("", response_model=list[ReportOut])
def public_feed(
    status_filter: str = Query("approved", alias="status"),
    db: Session = Depends(get_db),
):
    if status_filter != "approved":
        raise HTTPException(
            status_code=422,
            detail="Only status=approved is public; use /api/reports/mine for your own",
        )
    run = visible_run(db)
    if run is None:
        return []
    rows = db.execute(
        select(CommunityReport, RoadSection.code, User)
        .join(RoadSection, RoadSection.road_section_id == CommunityReport.road_section_id)
        .join(User, User.user_id == CommunityReport.author_user_id)
        .where(
            CommunityReport.run_id == run.run_id,
            CommunityReport.moderation_status == "approved",
        )
        .order_by(CommunityReport.observed_at.desc())
        .limit(100)
    ).all()
    return [serialize_report(report, code, author) for report, code, author in rows]


@router.get("/mine", response_model=list[ReportOut])
def my_reports(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    rows = db.execute(
        select(CommunityReport, RoadSection.code)
        .join(RoadSection, RoadSection.road_section_id == CommunityReport.road_section_id)
        .where(CommunityReport.author_user_id == user.user_id)
        .order_by(CommunityReport.observed_at.desc())
    ).all()
    return [serialize_report(report, code, user) for report, code in rows]


@router.patch("/{report_id}/withdraw", response_model=ReportOut)
def withdraw_report(
    report_id: int,
    user: User = Depends(require_roles("reporter")),
    db: Session = Depends(get_db),
):
    report = db.get(CommunityReport, report_id)
    if report is None:
        raise HTTPException(status_code=404, detail="Report not found")
    if report.author_user_id != user.user_id:
        raise HTTPException(status_code=403, detail="You can only withdraw your own reports")
    if report.moderation_status not in ("pending", "approved"):
        raise HTTPException(
            status_code=409,
            detail=f"A {report.moderation_status} report cannot be withdrawn",
        )

    report.moderation_status = "withdrawn"
    db.commit()
    db.refresh(report)
    section = db.get(RoadSection, report.road_section_id)
    return serialize_report(report, section.code if section else None, user)
