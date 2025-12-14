from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import Mapped
from app.core.database import Base

class Job(Base):
    __tablename__ = "jobs"
    
    id: Mapped[int] = Column(Integer, primary_key=True, index=True)
    profession: Mapped[str] = Column(String(50), unique=True, index=True)
    salary: Mapped[float] = Column(Float, nullable=False)
    required_mood: Mapped[float] = Column(Float, default=30.0)
