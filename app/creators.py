"""Reads creators from the database."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Creator
from app.schemas import CreatorOut


def to_creator_out(creator: Creator, brands: list[str]) -> CreatorOut:
    return CreatorOut(
        id=creator.id,
        name=creator.name,
        niche=creator.niche,
        followers=creator.followers,
        brands=brands,
    )


async def get_creator(creator_id: int, session: AsyncSession) -> CreatorOut | None:
    """One creator, with the brands they have worked with."""
    creator = await session.get(Creator, creator_id, options=[selectinload(Creator.deals)])
    if creator is None:
        return None
    return to_creator_out(creator, [deal.brand for deal in creator.deals])


async def list_creators(session: AsyncSession) -> list[CreatorOut]:
    """Every creator, with the brands they have worked with."""
    creators = await session.scalars(
        select(Creator).options(selectinload(Creator.deals)).order_by(Creator.id)
    )
    return [
        to_creator_out(creator, [deal.brand for deal in creator.deals]) for creator in creators
    ]
