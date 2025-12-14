from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class CitizenBase(BaseModel):
    name: str
    age: int
    profession: str
    balance: float = Field(ge=0)
    mood: float = Field(ge=0, le=100)

class CitizenCreate(CitizenBase):
    pass

class Citizen(CitizenBase):
    id: int
    last_work: Optional[datetime] = None
    created_at: datetime
    
    class Config:
        from_attributes = True
