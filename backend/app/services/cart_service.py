from sqlalchemy.orm import Session
from typing import Optional
from app.models.cart import ShoppingCart, SubscriptionCart
from app.models.ticket import Ticket, TicketStatus
from app.models.payment import Payment, PaymentLineItem, PaymentStatus
from app.models.discount import DiscountCode
from app.models.user import User
from app.services.tax_service import TaxService


class CartService:
    """Service for managing shopping cart operations."""

    @staticmethod
    def calculate_cart_total(
        cart: ShoppingCart,
        db: Session,
        discount_code: Optional[DiscountCode] = None
    ) -> dict:
        """Calculate the total for a shopping cart."""
        # Get all waiting tickets for the user
        tickets = db.query(Ticket).filter(
            Ticket.user_id == cart.user_id,
            Ticket.status == TicketStatus.WAITING
        ).all()

        # Calculate subtotal
        subtotal_cents = sum(ticket.price_cents for ticket in tickets)

        # Apply discount
        discount_cents = 0
        if discount_code and discount_code.active:
            discount_amount = int(subtotal_cents * (float(discount_code.percentage) / 100))

            # Apply min/max constraints
            if discount_code.minimum_amount_cents and subtotal_cents < discount_code.minimum_amount_cents:
                discount_amount = 0
            elif discount_code.maximum_amount_cents:
                discount_amount = min(discount_amount, discount_code.maximum_amount_cents)

            discount_cents = discount_amount

        # Calculate tax
        tax_cents = 0
        if cart.address:
            taxable_amount = subtotal_cents - discount_cents
            tax_cents = TaxService.calculate_tax(taxable_amount, cart.address)

        # Calculate total
        total_cents = subtotal_cents - discount_cents + tax_cents

        return {
            "subtotal_cents": subtotal_cents,
            "discount_cents": discount_cents,
            "tax_cents": tax_cents,
            "total_cents": total_cents,
            "tickets": tickets
        }

    @staticmethod
    def create_payment_from_cart(
        cart: ShoppingCart,
        user: User,
        db: Session
    ) -> Payment:
        """Create a payment from a shopping cart."""
        # Calculate totals
        cart_data = CartService.calculate_cart_total(cart, db, cart.discount_code)

        # Create payment
        payment = Payment(
            user_id=user.id,
            amount_cents=cart_data["total_cents"],
            discount_cents=cart_data["discount_cents"],
            tax_cents=cart_data["tax_cents"],
            status=PaymentStatus.CREATED,
            discount_code_id=cart.discount_code_id,
            affiliate_id=cart.affiliate_id
        )
        db.add(payment)
        db.flush()  # Get payment ID

        # Create line items for each ticket
        for ticket in cart_data["tickets"]:
            line_item = PaymentLineItem(
                payment_id=payment.id,
                buyable_type="ticket",
                buyable_id=ticket.id,
                ticket_id=ticket.id,
                price_cents=ticket.price_cents,
                quantity=1
            )
            db.add(line_item)

        db.commit()
        return payment

    @staticmethod
    def complete_payment(payment: Payment, db: Session):
        """Mark payment as succeeded and update associated tickets."""
        payment.status = PaymentStatus.SUCCEEDED

        # Update all tickets to purchased
        for line_item in payment.line_items:
            if line_item.ticket:
                line_item.ticket.status = TicketStatus.PURCHASED

        db.commit()
