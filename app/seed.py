"""Sample data. Every creator and brand here is made up."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Creator, Deal

# id, name, niche, followers
CREATORS = [
    (1, "Meera", "food", 120_000),
    (2, "Arjun", "travel", 45_000),
    (3, "Sana", "fitness", 310_000),
    (4, "Dev", "tech", 82_000),
    (5, "Isha", "food", 9_500),
]

# id, creator_id, brand, amount, status
DEALS = [
    (1, 1, "Spice Box", 5_000, "paid"),
    (2, 1, "Tawa Kitchen", 8_000, "paid"),
    (3, 1, "Fresh Cart", 3_000, "pending"),
    (4, 2, "Hill Stays", 15_000, "paid"),
    (5, 2, "Trek Gear", 6_000, "cancelled"),
    (6, 3, "Fit Fuel", 40_000, "paid"),
    (7, 3, "Yoga Mats", 12_000, "paid"),
    (8, 3, "Smart Band", 25_000, "pending"),
    (9, 4, "Code Desk", 18_000, "pending"),
    (10, 5, "Chai Co", 2_000, "paid"),
]


async def add_sample_data(session: AsyncSession) -> None:
    """Fill an empty database. Does nothing if creators are already there."""
    if await session.scalar(select(Creator).limit(1)):
        return

    for id, name, niche, followers in CREATORS:
        session.add(Creator(id=id, name=name, niche=niche, followers=followers))
    for id, creator_id, brand, amount, status in DEALS:
        session.add(Deal(id=id, creator_id=creator_id, brand=brand, amount=amount, status=status))
    await session.commit()
