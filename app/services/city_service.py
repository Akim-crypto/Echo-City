from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.city_stats import CityStats
from app.models.citizen import Citizen

class CityService:
    @classmethod
    async def get_city_stats(cls, session: AsyncSession):
        # Текущая статистика
        citizens_stmt = select(
            func.avg(Citizen.mood).label("avg_mood"),
            func.sum(Citizen.balance).label("total_balance"),
            func.count().label("population")
        )
        citizens_result = await session.execute(citizens_stmt)
        citizens_stats = citizens_result.fetchone()
        
        happiness_level = "Отлично" if citizens_stats.avg_mood > 70 else \
                         "Хорошо" if citizens_stats.avg_mood > 50 else \
                         "Плохо" if citizens_stats.avg_mood > 30 else "Критично"
        
        return {
            "avg_mood": float(citizens_stats.avg_mood or 0),
            "total_balance": float(citizens_stats.total_balance or 0),
            "population": int(citizens_stats.population),
            "gdp": float(citizens_stats.total_balance or 0) * 0.001,
            "happiness_level": happiness_level
        }
