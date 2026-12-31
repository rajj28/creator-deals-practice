"""Saves deals that brands send us."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Deal


async def import_deal(payload: dict, session: AsyncSession) -> Deal:
    """Save one deal from a brand's message."""
    deal = Deal(
        creator_id=payload["creator_id"],
        brand=payload["brand"]["name"],
        amount=payload["budget"]["amount"],
        notes=payload["notes"],
    )
    session.add(deal)
    await session.commit()
    return deal
