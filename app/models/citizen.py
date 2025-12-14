from sqlalchemy import Column, Integer, String, Float, DateTime, func
from sqlalchemy.orm import Mapped
from app.core.database import Base
import random
from datetime import datetime
from typing import Optional

class Citizen(Base):
    __tablename__ = "citizens"
    
    id: Mapped[int] = Column(Integer, primary_key=True, index=True)
    name: Mapped[str] = Column(String(100), nullable=False)
    age: Mapped[int] = Column(Integer, nullable=False)
    profession: Mapped[str] = Column(String(50), nullable=False)
    balance: Mapped[float] = Column(Float, default=1000.0)
    mood: Mapped[float] = Column(Float, default=50.0)  # 0-100
    last_work: Mapped[Optional[DateTime]] = Column(DateTime, default=None)
    created_at: Mapped[DateTime] = Column(DateTime, default=func.now())
    
    @classmethod
    def generate_random(cls) -> 'Citizen':
        professions = ["программист", "врач", "учитель", "таксист", "менеджер", 
                      "повар", "дизайнер", "юрист", "инженер", "торговец"]
        names = ["Иван", "Мария", "Алексей", "Елена", "Дмитрий", "Анна", 
                "Сергей", "Ольга", "Павел", "Татьяна"]
        
        return cls(
            name=f"{random.choice(names)} {random.randint(1, 100)}",
            age=random.randint(18, 80),
            profession=random.choice(professions),
            balance=round(random.uniform(100, 50000), 2),
            mood=random.uniform(20, 90)
        )
