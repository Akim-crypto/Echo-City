from pydantic import BaseModel
from typing import Optional

class CityStats(BaseModel):
    avg_mood: float
    total_balance: float
    population: int
    gdp: float
    happiness_level: str

class CityResponse(BaseModel):
    stats: CityStats
