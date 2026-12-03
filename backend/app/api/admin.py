"""Administrator moderation queue and role management."""

from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.models import CommunityReport, RoadSection, User
from app.db.session import get_db
from app.schemas import ReportOut, ReviewRequest, RoleUpdate, UserOut
from app.services.reports import serialize_report
from app.services.security import get_current_user, require_roles

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.get("/reports/pending", response_model=list[ReportOut])
def pending_reports(
    admin: User = Depends(require_roles("admin")), db: Session = Depends(get_db)
):
    rows = db.execute(
        select(CommunityReport, RoadSection.code, User)
        .join(RoadSection, RoadSection.road_section_id == CommunityReport.road_section_id)
        .join(User, User.user_id == CommunityReport.author_user_id)
        .where(CommunityReport.moderation_status == "pending")
        .order_by(CommunityReport.observed_at.asc())
    ).all()
    return [serialize_report(report, code, author) for report, code, author in rows]


@router.patch("/reports/{report_id}/review", response_model=ReportOut)
def review_report(
    report_id: int,
    payload: ReviewRequest,
    admin: User = Depends(require_roles("admin")),
    db: Session = Depends(get_db),
):
    report = db.get(CommunityReport, report_id)
    if report is None:
        raise HTTPException(status_code=404, detail="Report not found")
    if report.moderation_status != "pending":
        raise HTTPException(
            status_code=409,
            detail=f"Only pending reports can be reviewed (currently {report.moderation_status})",
        )

    report.moderation_status = payload.decision
    report.moderation_reason = payload.moderation_reason
    report.reviewed_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(report)

    section = db.get(RoadSection, report.road_section_id)
    author = db.get(User, report.author_user_id)
    return serialize_report(report, section.code if section else None, author)


@router.get("/users", response_model=list[UserOut])
def list_users(
    admin: User = Depends(require_roles("admin")), db: Session = Depends(get_db)
):
    users = db.scalars(select(User).order_by(User.user_id)).all()
    return [UserOut.model_validate(user) for user in users]


@router.patch("/users/{user_id}/role", response_model=UserOut)
def update_role(
    user_id: int,
    payload: RoleUpdate,
    admin: User = Depends(require_roles("admin")),
    db: Session = Depends(get_db),
):
    target = db.get(User, user_id)
    if target is None:
        raise HTTPException(status_code=404, detail="User not found")

    if target.role == "admin" and payload.role != "admin":
        active_admins = db.scalar(
            select(func.count(User.user_id)).where(
                User.role == "admin", User.is_active.is_(True)
            )
        )
        if (active_admins or 0) <= 1:
            raise HTTPException(
                status_code=409,
                detail="At least one active administrator must remain",
            )

    target.role = payload.role
    db.commit()
    db.refresh(target)
    return UserOut.model_validate(target)
