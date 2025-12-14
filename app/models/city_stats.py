from sqlalchemy import Column, Integer, Float, DateTime, func
from sqlalchemy.orm import Mapped
from app.core.database import Base

class CityStats(Base):
    __tablename__ = "city_stats"
    
    id: Mapped[int] = Column(Integer, primary_key=True, index=True)
    avg_mood: Mapped[float] = Column(Float, nullable=False)
    total_balance: Mapped[float] = Column(Float, nullable=False)
    population: Mapped[int] = Column(Integer, nullable=False)
    gdp: Mapped[float] = Column(Float, nullable=False)
    created_at: Mapped[DateTime] = Column(DateTime, default=func.now())
