from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime
from app.db.session import get_db
from app.api.deps import get_current_user
from app.models.payment import Payment, PaymentStatus, PaymentMethod
from app.models.user import User

router = APIRouter()


# Schemas
class PaymentBase(BaseModel):
    amount_cents: int
    payment_method: PaymentMethod | None = None


class PaymentCreate(PaymentBase):
    pass


class PaymentResponse(PaymentBase):
    id: int
    user_id: int
    status: PaymentStatus
    discount_cents: int
    tax_cents: int
    fee_cents: int
    stripe_charge_id: str | None = None
    paypal_payment_id: str | None = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


@router.get("/", response_model=List[PaymentResponse])
def list_my_payments(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List current user's payments."""
    payments = db.query(Payment).filter(Payment.user_id == current_user.id).all()
    return payments


@router.post("/", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def create_payment(
    payment_data: PaymentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new payment."""
    payment = Payment(
        user_id=current_user.id,
        amount_cents=payment_data.amount_cents,
        payment_method=payment_data.payment_method,
        status=PaymentStatus.CREATED
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment


@router.get("/{payment_id}", response_model=PaymentResponse)
def get_payment(
    payment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific payment."""
    payment = db.query(Payment).filter(
        Payment.id == payment_id,
        Payment.user_id == current_user.id
    ).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payment not found"
        )
    return payment
