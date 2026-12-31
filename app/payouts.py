"""Pays creators. In production this would run as a background job."""

from uuid import uuid4

from app.models import Deal
from app.provider import FakePaymentProvider, Payment, ProviderTimeout

MAX_TRIES = 3


async def pay_creator(deal: Deal, provider: FakePaymentProvider) -> Payment:
    """Send a deal's money to its creator, trying again if the provider times out."""
    for attempt in range(1, MAX_TRIES + 1):
        try:
            return await provider.send(
                creator_id=deal.creator_id,
                amount=deal.amount,
                idempotency_key=str(uuid4()),
            )
        except ProviderTimeout:
            if attempt == MAX_TRIES:
                raise
