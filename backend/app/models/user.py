from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.db.session import Base


class UserRole(str, enum.Enum):
    USER = "user"
    VIP = "vip"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    name = Column(String)
    role = Column(SQLEnum(UserRole), default=UserRole.USER, nullable=False)

    # Stripe
    stripe_customer_id = Column(String, unique=True, nullable=True)

    # Two-factor authentication
    two_factor_enabled = Column(Boolean, default=False)
    authy_id = Column(String, nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Password reset
    reset_password_token = Column(String, nullable=True)
    reset_password_sent_at = Column(DateTime, nullable=True)

    # Remember me
    remember_created_at = Column(DateTime, nullable=True)

    # Relationships
    tickets = relationship("Ticket", back_populates="user")
    subscriptions = relationship("Subscription", back_populates="user")
    payments = relationship("Payment", back_populates="user")
    affiliates = relationship("Affiliate", back_populates="user")
    shopping_carts = relationship("ShoppingCart", back_populates="user")
    subscription_carts = relationship("SubscriptionCart", back_populates="user")

    def __repr__(self):
        return f"<User {self.email}>"
