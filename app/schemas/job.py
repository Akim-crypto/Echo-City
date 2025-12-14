from pydantic import BaseModel, Field

class JobBase(BaseModel):
    name: str = Field(..., max_length=100)
    salary: float
    happiness_bonus: float = 0.0

class JobCreate(JobBase):
    pass

class JobRead(JobBase):
    id: int

    class Config:
        from_attributes = True
