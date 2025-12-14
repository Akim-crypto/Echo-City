import asyncio
import logging
from app.services.simulation import SimulationService
from app.core.database import get_db_session

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def run_simulation_loop():
    tick_count = 0
    while True:
        tick_count += 1
        logger.info(f"⏰ ТИК #{tick_count} НАЧАТ...")
        
        try:
            async with get_db_session() as session:
                await SimulationService.tick(session)
        except Exception as e:
            logger.error(f"❌ Ошибка тика #{tick_count}: {e}")
            if "database is locked" in str(e):
                logger.warning("🔄 Пропуск тика (БД заблокирована)")
                await asyncio.sleep(5)
        
        logger.info(f"⏳ Ожидание следующего тика (30 сек)...")
        await asyncio.sleep(30)
