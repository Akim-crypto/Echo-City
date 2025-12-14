from sqlalchemy import Column, Integer, String, Float, DateTime, func, Text
from sqlalchemy.orm import Mapped
from app.core.database import Base

class Event(Base):
    __tablename__ = "events"
    
    id: Mapped[int] = Column(Integer, primary_key=True, index=True)
    name: Mapped[str] = Column(String(100), nullable=False)
    description: Mapped[str] = Column(Text)
    mood_impact: Mapped[float] = Column(Float, default=0.0)
    balance_impact: Mapped[float] = Column(Float, default=0.0)
    created_at: Mapped[DateTime] = Column(DateTime, default=func.now())
