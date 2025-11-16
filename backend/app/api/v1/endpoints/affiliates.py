from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime
from app.db.session import get_db
from app.api.deps import get_current_user, require_admin
from app.models.affiliate import Affiliate
from app.models.user import User

router = APIRouter()


# Schemas
class AffiliateBase(BaseModel):
    name: str
    code: str
    commission_percentage: int = 10


class AffiliateCreate(AffiliateBase):
    pass


class AffiliateResponse(AffiliateBase):
    id: int
    user_id: int
    stripe_account_id: str | None = None
    stripe_charges_enabled: bool = False
    stripe_transfers_enabled: bool = False
    active: bool = True
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


@router.get("/", response_model=List[AffiliateResponse])
def list_affiliates(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """List all affiliates (admin only)."""
    affiliates = db.query(Affiliate).offset(skip).limit(limit).all()
    return affiliates


@router.post("/", response_model=AffiliateResponse, status_code=status.HTTP_201_CREATED)
def create_affiliate(
    affiliate_data: AffiliateCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new affiliate."""
    # Check if code already exists
    existing = db.query(Affiliate).filter(Affiliate.code == affiliate_data.code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Affiliate code already exists"
        )

    affiliate = Affiliate(
        user_id=current_user.id,
        name=affiliate_data.name,
        code=affiliate_data.code,
        commission_percentage=affiliate_data.commission_percentage
    )
    db.add(affiliate)
    db.commit()
    db.refresh(affiliate)
    return affiliate


@router.get("/{affiliate_id}", response_model=AffiliateResponse)
def get_affiliate(
    affiliate_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific affiliate."""
    affiliate = db.query(Affiliate).filter(Affiliate.id == affiliate_id).first()
    if not affiliate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Affiliate not found"
        )

    # Only allow the owner or admin to view
    if affiliate.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )

    return affiliate
