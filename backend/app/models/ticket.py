from sqlalchemy import Column, Integer, String, Numeric, Enum as SQLEnum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.db.session import Base


class TicketStatus(str, enum.Enum):
    WAITING = "waiting"
    PURCHASED = "purchased"
    REFUNDED = "refunded"


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    performance_id = Column(Integer, ForeignKey("performances.id"), nullable=False)
    status = Column(SQLEnum(TicketStatus), default=TicketStatus.WAITING, nullable=False)
    price_cents = Column(Integer, nullable=False, default=0)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="tickets")
    performance = relationship("Performance", back_populates="tickets")
    payment_line_items = relationship("PaymentLineItem", back_populates="ticket")

    def __repr__(self):
        return f"<Ticket {self.id} - {self.status}>"
