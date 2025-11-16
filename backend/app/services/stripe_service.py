import stripe
from typing import Optional, Dict, Any
from app.core.config import settings
from app.models.payment import Payment
from app.models.user import User
from app.models.subscription import Subscription, Plan

stripe.api_key = settings.STRIPE_SECRET_KEY


class StripeService:
    """Service for handling Stripe payment operations."""

    @staticmethod
    def create_customer(user: User) -> str:
        """Create a Stripe customer for a user."""
        customer = stripe.Customer.create(
            email=user.email,
            name=user.name,
            metadata={"user_id": user.id}
        )
        return customer.id

    @staticmethod
    def create_payment_intent(
        amount_cents: int,
        currency: str = "usd",
        customer_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
        application_fee_amount: Optional[int] = None,
        stripe_account: Optional[str] = None
    ) -> stripe.PaymentIntent:
        """Create a Stripe payment intent."""
        params = {
            "amount": amount_cents,
            "currency": currency,
            "metadata": metadata or {},
        }

        if customer_id:
            params["customer"] = customer_id

        if application_fee_amount and stripe_account:
            params["application_fee_amount"] = application_fee_amount
            params["transfer_data"] = {"destination": stripe_account}

        return stripe.PaymentIntent.create(**params)

    @staticmethod
    def create_charge(
        amount_cents: int,
        source: str,
        currency: str = "usd",
        customer_id: Optional[str] = None,
        description: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
        application_fee_amount: Optional[int] = None,
        destination: Optional[str] = None
    ) -> stripe.Charge:
        """Create a Stripe charge."""
        params = {
            "amount": amount_cents,
            "currency": currency,
            "source": source,
            "description": description,
            "metadata": metadata or {},
        }

        if customer_id:
            params["customer"] = customer_id

        if application_fee_amount and destination:
            params["application_fee_amount"] = application_fee_amount
            params["destination"] = destination

        return stripe.Charge.create(**params)

    @staticmethod
    def create_refund(
        charge_id: str,
        amount_cents: Optional[int] = None,
        reason: Optional[str] = None
    ) -> stripe.Refund:
        """Create a refund for a charge."""
        params = {"charge": charge_id}

        if amount_cents:
            params["amount"] = amount_cents

        if reason:
            params["reason"] = reason

        return stripe.Refund.create(**params)

    @staticmethod
    def create_plan(
        name: str,
        amount_cents: int,
        interval: str,
        interval_count: int = 1,
        currency: str = "usd",
        product_data: Optional[Dict[str, Any]] = None
    ) -> stripe.Plan:
        """Create a Stripe subscription plan."""
        return stripe.Plan.create(
            amount=amount_cents,
            currency=currency,
            interval=interval,
            interval_count=interval_count,
            product=product_data or {"name": name},
            nickname=name
        )

    @staticmethod
    def create_subscription(
        customer_id: str,
        plan_id: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> stripe.Subscription:
        """Create a Stripe subscription."""
        return stripe.Subscription.create(
            customer=customer_id,
            items=[{"plan": plan_id}],
            metadata=metadata or {}
        )

    @staticmethod
    def cancel_subscription(subscription_id: str) -> stripe.Subscription:
        """Cancel a Stripe subscription."""
        return stripe.Subscription.delete(subscription_id)

    @staticmethod
    def update_subscription(
        subscription_id: str,
        plan_id: str
    ) -> stripe.Subscription:
        """Update a Stripe subscription plan."""
        subscription = stripe.Subscription.retrieve(subscription_id)
        return stripe.Subscription.modify(
            subscription_id,
            items=[{
                "id": subscription["items"]["data"][0].id,
                "plan": plan_id,
            }]
        )

    @staticmethod
    def create_connect_account(
        email: str,
        country: str = "US",
        account_type: str = "express"
    ) -> stripe.Account:
        """Create a Stripe Connect account for affiliates."""
        return stripe.Account.create(
            type=account_type,
            country=country,
            email=email,
            capabilities={
                "card_payments": {"requested": True},
                "transfers": {"requested": True},
            }
        )

    @staticmethod
    def create_account_link(
        account_id: str,
        refresh_url: str,
        return_url: str
    ) -> stripe.AccountLink:
        """Create an account link for Stripe Connect onboarding."""
        return stripe.AccountLink.create(
            account=account_id,
            refresh_url=refresh_url,
            return_url=return_url,
            type="account_onboarding"
        )

    @staticmethod
    def retrieve_account(account_id: str) -> stripe.Account:
        """Retrieve a Stripe Connect account."""
        return stripe.Account.retrieve(account_id)

    @staticmethod
    def verify_webhook_signature(
        payload: bytes,
        signature: str,
        secret: str
    ) -> Dict[str, Any]:
        """Verify and parse a Stripe webhook event."""
        return stripe.Webhook.construct_event(
            payload, signature, secret
        )
