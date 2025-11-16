from sqlalchemy import Column, Integer, String, Enum as SQLEnum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.db.session import Base


class ShippingMethod(str, enum.Enum):
    ELECTRONIC = "electronic"
    STANDARD = "standard"
    OVERNIGHT = "overnight"


class ShoppingCart(Base):
    __tablename__ = "shopping_carts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Cart details
    address_id = Column(Integer, ForeignKey("addresses.id"), nullable=True)
    discount_code_id = Column(Integer, ForeignKey("discount_codes.id"), nullable=True)
    affiliate_id = Column(Integer, ForeignKey("affiliates.id"), nullable=True)
    shipping_method = Column(SQLEnum(ShippingMethod), default=ShippingMethod.ELECTRONIC, nullable=False)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="shopping_carts")
    address = relationship("Address")
    discount_code = relationship("DiscountCode")
    affiliate = relationship("Affiliate")

    def __repr__(self):
        return f"<ShoppingCart {self.id} for User {self.user_id}>"


class SubscriptionCart(Base):
    __tablename__ = "subscription_carts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    plan_id = Column(Integer, ForeignKey("plans.id"), nullable=True)

    # Cart details
    address_id = Column(Integer, ForeignKey("addresses.id"), nullable=True)
    discount_code_id = Column(Integer, ForeignKey("discount_codes.id"), nullable=True)
    affiliate_id = Column(Integer, ForeignKey("affiliates.id"), nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="subscription_carts")
    plan = relationship("Plan")
    address = relationship("Address")
    discount_code = relationship("DiscountCode")
    affiliate = relationship("Affiliate")

    def __repr__(self):
        return f"<SubscriptionCart {self.id} for User {self.user_id}>"
