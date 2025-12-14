from fastapi import APIRouter
from app.api.v1.endpoints import city, citizens, events

router = APIRouter(prefix="/v1")

router.include_router(city.router, tags=["city"])
router.include_router(citizens.router, tags=["citizens"])
router.include_router(events.router, tags=["events"])
