"""Reports for the finance team."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Creator, Deal
from app.schemas import EarningsRow


async def earnings_by_creator(session: AsyncSession) -> list[EarningsRow]:
    """How much each creator has been paid, highest first."""
    total_paid = func.sum(Deal.amount).label("total_paid")
    query = (
        select(Creator.id, Creator.name, total_paid)
        .join(Deal, Deal.creator_id == Creator.id)
        .where(Deal.status == "paid")
        .group_by(Creator.id, Deal.amount)
        .order_by(total_paid.desc())
    )
    rows = await session.execute(query)
    return [
        EarningsRow(creator_id=row.id, name=row.name, total_paid=row.total_paid) for row in rows
    ]
