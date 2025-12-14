from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_session
from app.services.city_service import CityService
from app.schemas.city import CityResponse

router = APIRouter()

@router.get("/city", response_model=CityResponse)
async def get_city(session: AsyncSession = Depends(get_session)):
    stats = await CityService.get_city_stats(session)
    return CityResponse(stats=stats)
