"""A stand-in for a payment company, so no real money moves."""

from dataclasses import dataclass
from itertools import count


class ProviderTimeout(Exception):
    """The provider didn't answer in time. The payment may still have gone through."""


@dataclass
class Payment:
    id: str
    creator_id: int
    amount: int
    idempotency_key: str


class FakePaymentProvider:
    """Takes payments the way a real provider does.

    If it gets a key it has seen before, it doesn't pay again.
    It returns the first payment instead.
    """

    def __init__(self, timeouts: int = 0):
        self.payments: dict[str, Payment] = {}
        self._timeouts_left = timeouts
        self._ids = count(1)

    async def send(self, creator_id: int, amount: int, idempotency_key: str) -> Payment:
        if idempotency_key in self.payments:
            return self.payments[idempotency_key]

        payment = Payment(f"pay_{next(self._ids)}", creator_id, amount, idempotency_key)
        self.payments[idempotency_key] = payment

        if self._timeouts_left > 0:
            self._timeouts_left -= 1
            raise ProviderTimeout("No answer from the payment provider")
        return payment


# The running app shares one provider, which times out on its first payment.
_provider = FakePaymentProvider(timeouts=1)


def get_provider() -> FakePaymentProvider:
    return _provider
