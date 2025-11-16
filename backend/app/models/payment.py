from sqlalchemy import Column, Integer, String, Numeric, Enum as SQLEnum, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.db.session import Base


class PaymentStatus(str, enum.Enum):
    CREATED = "created"
    PENDING = "pending"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    REFUND_PENDING = "refund_pending"
    REFUNDED = "refunded"


class PaymentMethod(str, enum.Enum):
    STRIPE = "stripe"
    PAYPAL = "paypal"
    CASH = "cash"


class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Payment details
    status = Column(SQLEnum(PaymentStatus), default=PaymentStatus.CREATED, nullable=False)
    payment_method = Column(SQLEnum(PaymentMethod), nullable=True)

    # Amounts in cents
    amount_cents = Column(Integer, nullable=False, default=0)
    discount_cents = Column(Integer, nullable=False, default=0)
    tax_cents = Column(Integer, nullable=False, default=0)
    fee_cents = Column(Integer, nullable=False, default=0)  # Application fee for affiliates

    # External IDs
    stripe_charge_id = Column(String, unique=True, nullable=True)
    paypal_payment_id = Column(String, unique=True, nullable=True)

    # References
    discount_code_id = Column(Integer, ForeignKey("discount_codes.id"), nullable=True)
    affiliate_id = Column(Integer, ForeignKey("affiliates.id"), nullable=True)

    # Refund tracking
    refund_reason = Column(Text, nullable=True)
    refunded_at = Column(DateTime, nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="payments")
    discount_code = relationship("DiscountCode", back_populates="payments")
    affiliate = relationship("Affiliate", back_populates="payments")
    line_items = relationship("PaymentLineItem", back_populates="payment", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Payment {self.id} - {self.status}>"


class PaymentLineItem(Base):
    __tablename__ = "payment_line_items"

    id = Column(Integer, primary_key=True, index=True)
    payment_id = Column(Integer, ForeignKey("payments.id"), nullable=False)

    # Polymorphic association - can be ticket or subscription
    buyable_type = Column(String, nullable=False)  # 'ticket' or 'subscription'
    buyable_id = Column(Integer, nullable=False)

    # Line item details
    price_cents = Column(Integer, nullable=False, default=0)
    quantity = Column(Integer, nullable=False, default=1)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    payment = relationship("Payment", back_populates="line_items")

    # Polymorphic relationships
    ticket_id = Column(Integer, ForeignKey("tickets.id"), nullable=True)
    subscription_id = Column(Integer, ForeignKey("subscriptions.id"), nullable=True)

    ticket = relationship("Ticket", back_populates="payment_line_items")
    subscription = relationship("Subscription", back_populates="payment_line_items")

    def __repr__(self):
        return f"<PaymentLineItem {self.id} - {self.buyable_type}>"
