from fastapi import FastAPI
# В начало main.py добавь:
from app.background.simulation_runner import run_simulation_loop
from app.api.v1.api import router as api_router
from app.core.database import engine, Base, get_session
from app.services.citizen_service import CitizenService
from app.background.simulation_runner import run_simulation_loop
import asyncio
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
logging.getLogger("sqlalchemy").setLevel(logging.WARNING)

app = FastAPI(title="Эхо-город", description="Симулятор цифрового города")

app.include_router(api_router)

@app.on_event("startup")
async def startup_event():
    # Создание таблиц
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Инициализация жителей
    async for session in get_session():
        await CitizenService.create_random_citizens(session, 10)
        await session.commit()
    
    # Запуск симуляции
    asyncio.create_task(run_simulation_loop())
    logger.info("🚀 Эхо-город запущен! Симуляция работает...")

@app.get("/")
async def root():
    return {"message": "Добро пожаловать в Эхо-город! Проверь /docs"}
