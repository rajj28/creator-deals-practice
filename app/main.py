"""The API routes. Each one hands the real work to a function in another file."""

from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app import briefs, creators, deals, payouts, reports
from app.ai import FakeModel, get_model
from app.db import Base, SessionLocal, engine, get_session
from app.models import Deal
from app.provider import FakePaymentProvider, get_provider
from app.schemas import BriefIn, BriefOut, CreatorOut, DealIn, DealOut, EarningsRow, PaymentOut
from app.seed import add_sample_data

SessionDep = Annotated[AsyncSession, Depends(get_session)]
ModelDep = Annotated[FakeModel, Depends(get_model)]
ProviderDep = Annotated[FakePaymentProvider, Depends(get_provider)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create the tables and add sample data when the app starts."""
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    async with SessionLocal() as session:
        await add_sample_data(session)
    yield


app = FastAPI(title="Creator deals", lifespan=lifespan)


@app.get("/creators")
async def list_creators(session: SessionDep) -> list[CreatorOut]:
    return await creators.list_creators(session)


@app.get("/creators/{creator_id}")
async def get_creator(creator_id: int, session: SessionDep) -> CreatorOut:
    creator = await creators.get_creator(creator_id, session)
    if creator is None:
        raise HTTPException(status_code=404, detail="Creator not found")
    return creator


@app.post("/deals/import", status_code=201)
async def import_deal(payload: DealIn, session: SessionDep) -> DealOut:
    deal = await deals.import_deal(payload, session)
    return DealOut.model_validate(deal)


@app.get("/deals/{deal_id}")
async def get_deal(deal_id: int, session: SessionDep) -> DealOut:
    deal = await session.get(Deal, deal_id)
    if deal is None:
        raise HTTPException(status_code=404, detail="Deal not found")
    return DealOut.model_validate(deal)


@app.post("/deals/{deal_id}/payout")
async def pay_deal(deal_id: int, session: SessionDep, provider: ProviderDep) -> PaymentOut:
    deal = await session.get(Deal, deal_id)
    if deal is None:
        raise HTTPException(status_code=404, detail="Deal not found")
    if deal.status != "pending":
        raise HTTPException(status_code=409, detail=f"Deal is already {deal.status}")

    payment = await payouts.pay_creator(deal, provider)
    deal.status = "paid"
    await session.commit()
    return PaymentOut.model_validate(payment)


@app.get("/provider/payments")
async def list_provider_payments(provider: ProviderDep) -> list[PaymentOut]:
    """What the payment company says it has paid out."""
    return [PaymentOut.model_validate(payment) for payment in provider.payments.values()]


@app.get("/reports/earnings")
async def earnings_report(session: SessionDep) -> list[EarningsRow]:
    return await reports.earnings_by_creator(session)


@app.post("/briefs/extract")
async def extract_brief(brief: BriefIn, model: ModelDep) -> BriefOut:
    return await briefs.extract_brief(brief.text, model)
