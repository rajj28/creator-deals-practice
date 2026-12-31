"""The database tables."""

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base


class Creator(Base):
    __tablename__ = "creators"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    niche: Mapped[str]
    followers: Mapped[int]

    deals: Mapped[list["Deal"]] = relationship(back_populates="creator", order_by="Deal.id")


class Deal(Base):
    __tablename__ = "deals"

    id: Mapped[int] = mapped_column(primary_key=True)
    creator_id: Mapped[int] = mapped_column(ForeignKey("creators.id"))
    brand: Mapped[str]
    amount: Mapped[int]  # in rupees
    status: Mapped[str] = mapped_column(default="pending")  # pending, paid or cancelled
    notes: Mapped[str] = mapped_column(default="")

    creator: Mapped[Creator] = relationship(back_populates="deals")
