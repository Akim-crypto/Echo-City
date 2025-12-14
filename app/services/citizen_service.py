from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.citizen import Citizen
from typing import List, Optional

class CitizenService:
    @classmethod
    async def create_random_citizens(cls, session: AsyncSession, count: int = 1):
        for _ in range(count):
            citizen = Citizen.generate_random()
            session.add(citizen)
        await session.commit()
    
    @classmethod
    async def get_all(cls, session: AsyncSession) -> List[Citizen]:
        stmt = select(Citizen)
        result = await session.execute(stmt)
        return result.scalars().all()
    
    @classmethod
    async def get_city_population(cls, session: AsyncSession) -> int:
        stmt = select(func.count(Citizen.id))
        result = await session.execute(stmt)
        return result.scalar() or 0
