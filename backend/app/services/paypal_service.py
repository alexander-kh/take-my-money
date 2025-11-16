import paypalrestsdk
from typing import Dict, Any, Optional
from app.core.config import settings

# Configure PayPal SDK
paypalrestsdk.configure({
    "mode": settings.PAYPAL_MODE,
    "client_id": settings.PAYPAL_CLIENT_ID,
    "client_secret": settings.PAYPAL_CLIENT_SECRET
})


class PayPalService:
    """Service for handling PayPal payment operations."""

    @staticmethod
    def create_payment(
        amount: float,
        currency: str = "USD",
        description: str = "Payment",
        return_url: str = "",
        cancel_url: str = ""
    ) -> paypalrestsdk.Payment:
        """Create a PayPal payment."""
        payment = paypalrestsdk.Payment({
            "intent": "sale",
            "payer": {
                "payment_method": "paypal"
            },
            "redirect_urls": {
                "return_url": return_url,
                "cancel_url": cancel_url
            },
            "transactions": [{
                "item_list": {
                    "items": [{
                        "name": description,
                        "sku": "item",
                        "price": f"{amount:.2f}",
                        "currency": currency,
                        "quantity": 1
                    }]
                },
                "amount": {
                    "total": f"{amount:.2f}",
                    "currency": currency
                },
                "description": description
            }]
        })

        if payment.create():
            return payment
        else:
            raise Exception(f"PayPal payment creation failed: {payment.error}")

    @staticmethod
    def execute_payment(payment_id: str, payer_id: str) -> paypalrestsdk.Payment:
        """Execute a PayPal payment after user approval."""
        payment = paypalrestsdk.Payment.find(payment_id)

        if payment.execute({"payer_id": payer_id}):
            return payment
        else:
            raise Exception(f"PayPal payment execution failed: {payment.error}")

    @staticmethod
    def get_payment(payment_id: str) -> paypalrestsdk.Payment:
        """Retrieve a PayPal payment by ID."""
        return paypalrestsdk.Payment.find(payment_id)

    @staticmethod
    def create_refund(
        sale_id: str,
        amount: Optional[float] = None,
        currency: str = "USD"
    ) -> paypalrestsdk.Refund:
        """Create a refund for a PayPal sale."""
        sale = paypalrestsdk.Sale.find(sale_id)

        refund_params = {}
        if amount:
            refund_params["amount"] = {
                "total": f"{amount:.2f}",
                "currency": currency
            }

        refund = sale.refund(refund_params)

        if refund.success():
            return refund
        else:
            raise Exception(f"PayPal refund failed: {refund.error}")

    @staticmethod
    def get_approval_url(payment: paypalrestsdk.Payment) -> Optional[str]:
        """Extract the approval URL from a PayPal payment."""
        for link in payment.links:
            if link.rel == "approval_url":
                return link.href
        return None
