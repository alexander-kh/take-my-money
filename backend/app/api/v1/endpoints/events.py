from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime
from app.db.session import get_db
from app.api.deps import get_current_user, require_admin
from app.models.event import Event, Performance
from app.models.user import User

router = APIRouter()


# Schemas
class PerformanceBase(BaseModel):
    start_time: datetime
    end_time: datetime | None = None


class PerformanceCreate(PerformanceBase):
    event_id: int


class PerformanceResponse(PerformanceBase):
    id: int
    event_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class EventBase(BaseModel):
    name: str
    description: str | None = None
    image_url: str | None = None


class EventCreate(EventBase):
    pass


class EventUpdate(EventBase):
    name: str | None = None


class EventResponse(EventBase):
    id: int
    created_at: datetime
    updated_at: datetime
    performances: List[PerformanceResponse] = []

    class Config:
        from_attributes = True


# Event endpoints
@router.get("/", response_model=List[EventResponse])
def list_events(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all events."""
    events = db.query(Event).offset(skip).limit(limit).all()
    return events


@router.get("/{event_id}", response_model=EventResponse)
def get_event(event_id: int, db: Session = Depends(get_db)):
    """Get a specific event."""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    return event


@router.post("/", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """Create a new event (admin only)."""
    event = Event(**event_data.dict())
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """Update an event (admin only)."""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    update_data = event_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(event, field, value)

    db.commit()
    db.refresh(event)
    return event


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """Delete an event (admin only)."""
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    db.delete(event)
    db.commit()


# Performance endpoints
@router.post("/performances", response_model=PerformanceResponse, status_code=status.HTTP_201_CREATED)
def create_performance(
    performance_data: PerformanceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    """Create a new performance (admin only)."""
    # Verify event exists
    event = db.query(Event).filter(Event.id == performance_data.event_id).first()
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    performance = Performance(**performance_data.dict())
    db.add(performance)
    db.commit()
    db.refresh(performance)
    return performance
