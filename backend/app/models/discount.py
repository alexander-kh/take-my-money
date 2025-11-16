from sqlalchemy import Column, Integer, String, Numeric, DateTime, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.session import Base


class DiscountCode(Base):
    __tablename__ = "discount_codes"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, nullable=False, index=True)
    description = Column(String)

    # Discount details
    percentage = Column(Numeric(5, 2), nullable=False)  # e.g., 10.00 for 10%
    minimum_amount_cents = Column(Integer, default=0)
    maximum_amount_cents = Column(Integer, nullable=True)

    # Usage limits
    max_uses = Column(Integer, nullable=True)
    times_used = Column(Integer, default=0, nullable=False)

    # Validity period
    valid_from = Column(DateTime, nullable=True)
    valid_until = Column(DateTime, nullable=True)
    active = Column(Boolean, default=True, nullable=False)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    payments = relationship("Payment", back_populates="discount_code")

    def __repr__(self):
        return f"<DiscountCode {self.code}>"
