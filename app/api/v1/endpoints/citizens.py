from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_session
from app.services.citizen_service import CitizenService
from app.schemas.citizen import Citizen
from typing import List

router = APIRouter()

@router.get("/citizens", response_model=List[Citizen])
async def get_citizens(
    min_mood: float = Query(None),
    profession: str = Query(None),
    session: AsyncSession = Depends(get_session)
):
    citizens = await CitizenService.get_all(session)
    filtered = []
    
    for citizen in citizens:
        if min_mood and citizen.mood < min_mood:
            continue
        if profession and citizen.profession != profession:
            continue
        filtered.append(citizen)
    
    return filtered
