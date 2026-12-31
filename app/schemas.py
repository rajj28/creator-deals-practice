"""The shapes of the data that goes in and out of the API."""

from pydantic import BaseModel, ConfigDict


class CreatorOut(BaseModel):
    id: int
    name: str
    niche: str
    followers: int
    brands: list[str]


class BrandIn(BaseModel):
    name: str


class BudgetIn(BaseModel):
    amount: int


class DealIn(BaseModel):
    creator_id: int
    brand: BrandIn
    budget: BudgetIn
    notes: str | None = None  # brands may leave this out or send null


class DealOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    creator_id: int
    brand: str
    amount: int
    status: str
    notes: str


class EarningsRow(BaseModel):
    creator_id: int
    name: str
    total_paid: int


class PaymentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    creator_id: int
    amount: int


class BriefIn(BaseModel):
    text: str


class BriefOut(BaseModel):
    brand: str
    budget: int
    deliverables: list[str]
