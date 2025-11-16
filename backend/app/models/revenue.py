from sqlalchemy import Column, Integer, Date, DateTime
from datetime import datetime
from app.db.session import Base


class DayRevenue(Base):
    __tablename__ = "day_revenues"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, unique=True, nullable=False, index=True)

    # Revenue metrics (in cents)
    revenue_cents = Column(Integer, default=0, nullable=False)
    discount_cents = Column(Integer, default=0, nullable=False)
    ticket_count = Column(Integer, default=0, nullable=False)
    payment_count = Column(Integer, default=0, nullable=False)
    refund_count = Column(Integer, default=0, nullable=False)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<DayRevenue {self.date}>"
