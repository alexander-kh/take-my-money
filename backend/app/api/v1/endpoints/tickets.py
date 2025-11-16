from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime
from app.db.session import get_db
from app.api.deps import get_current_user
from app.models.ticket import Ticket, TicketStatus
from app.models.performance import Performance
from app.models.user import User

router = APIRouter()


# Schemas
class TicketBase(BaseModel):
    performance_id: int
    price_cents: int


class TicketCreate(TicketBase):
    pass


class TicketResponse(TicketBase):
    id: int
    user_id: int
    status: TicketStatus
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


@router.get("/", response_model=List[TicketResponse])
def list_my_tickets(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List current user's tickets."""
    tickets = db.query(Ticket).filter(Ticket.user_id == current_user.id).all()
    return tickets


@router.post("/", response_model=TicketResponse, status_code=status.HTTP_201_CREATED)
def create_ticket(
    ticket_data: TicketCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Add a ticket to cart."""
    # Verify performance exists
    performance = db.query(Performance).filter(
        Performance.id == ticket_data.performance_id
    ).first()
    if not performance:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Performance not found"
        )

    ticket = Ticket(
        user_id=current_user.id,
        performance_id=ticket_data.performance_id,
        price_cents=ticket_data.price_cents,
        status=TicketStatus.WAITING
    )
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(
    ticket_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific ticket."""
    ticket = db.query(Ticket).filter(
        Ticket.id == ticket_id,
        Ticket.user_id == current_user.id
    ).first()
    if not ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )
    return ticket
