import asyncio

from app.main import app
from app.models import Deal
from app.payouts import pay_creator
from app.provider import FakePaymentProvider, get_provider


def pending_deal():
    return Deal(id=3, creator_id=1, brand="Fresh Cart", amount=3_000, status="pending")


def test_a_payout_marks_the_deal_as_paid(client):
    provider = FakePaymentProvider()
    app.dependency_overrides[get_provider] = lambda: provider

    response = client.post("/deals/3/payout")

    assert response.status_code == 200
    assert client.get("/deals/3").json()["status"] == "paid"


def test_a_timeout_does_not_pay_twice():
    provider = FakePaymentProvider(timeouts=1)

    asyncio.run(pay_creator(pending_deal(), provider))

    assert len(provider.payments) == 1


def test_running_the_job_again_does_not_pay_twice():
    """The first run paid the creator, then crashed before saving that."""
    provider = FakePaymentProvider()

    asyncio.run(pay_creator(pending_deal(), provider))
    asyncio.run(pay_creator(pending_deal(), provider))

    assert len(provider.payments) == 1
