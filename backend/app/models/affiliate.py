from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base


class Affiliate(Base):
    __tablename__ = "affiliates"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Affiliate details
    name = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False, index=True)

    # Stripe Connect
    stripe_account_id = Column(String, unique=True, nullable=True)
    stripe_charges_enabled = Column(Boolean, default=False)
    stripe_transfers_enabled = Column(Boolean, default=False)

    # Commission
    commission_percentage = Column(Integer, default=10, nullable=False)  # e.g., 10 for 10%

    # Status
    active = Column(Boolean, default=True, nullable=False)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="affiliates")
    payments = relationship("Payment", back_populates="affiliate")

    def __repr__(self):
        return f"<Affiliate {self.code}>"
