from pydantic import BaseModel
from typing import Optional

class EventCreate(BaseModel):
    name: str
    description: Optional[str] = None
    mood_impact: Optional[float] = 0.0
    balance_impact: Optional[float] = 0.0

class EventResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    mood_impact: float
    balance_impact: float
    created_at: str
    
    class Config:
        from_attributes = True
