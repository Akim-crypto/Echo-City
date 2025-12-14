import asyncio
import random
import logging
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.citizen import Citizen
from app.models.event import Event
from app.models.city_stats import CityStats
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class SimulationService:
    UNUSUAL_EVENTS = [
        {"name": "Метеоритный дождь", "mood": -25, "balance": -500, "desc": "Паника в городе!"},
        {"name": "Фестиваль еды", "mood": 20, "balance": -200, "desc": "Все наелись до отвала"},
        {"name": "Зомби-апокалипсис", "mood": -40, "balance": -1000, "desc": "Бегство из города"},
        {"name": "Лотерея", "mood": 30, "balance": 10000, "desc": "Кто-то сорвал джекпот!"},
        {"name": "Черная дыра", "mood": -80, "balance": -5000, "desc": "Портал в другое измерение"},
        {"name": "Танцевальный флешмоб", "mood": 25, "balance": -100, "desc": "Весь город танцует"},
    ]
    
    JOB_SALARIES = {
        "программист": 5000, "врач": 4000, "учитель": 2500, "таксист": 2000,
        "менеджер": 3500, "повар": 2200, "дизайнер": 3800, "юрист": 6000,
        "инженер": 4500, "торговец": 2800
    }
    
    @classmethod
    async def tick(cls, session: AsyncSession):
        """Основной тик симуляции с подробными логами"""
        # Сохраняем статистику ДО тика
        old_stats = await cls._get_current_stats(session)
        
        # 1. Работа и зарплата
        await cls._work_cycle(session)
        
        # 2. Расходы
        await cls._spending_cycle(session)
        
        # 3. Общение
        await cls._social_interaction(session)
        
        # 4. События
        event_happened = False
        if random.random() < 0.05:
            await cls._unusual_event(session)
            event_happened = True
        
        # 5. Финальная статистика
        new_stats = await cls._get_current_stats(session)
        await cls._update_city_stats(session)
        
        # 🆕 ПОДРОБНЫЕ ЛОГИ ИЗМЕНЕНИЙ
        await cls._log_tick_changes(session, old_stats, new_stats, event_happened)
    
    @classmethod
    async def _get_current_stats(cls, session: AsyncSession):
        """Текущая статистика города"""
        stmt = select(
            func.avg(Citizen.mood).label("avg_mood"),
            func.sum(Citizen.balance).label("total_balance"),
            func.count().label("population"),
            func.min(Citizen.mood).label("min_mood"),
            func.max(Citizen.mood).label("max_mood")
        )
        result = await session.execute(stmt)
        return result.fetchone()
    
    @classmethod
    async def _log_tick_changes(cls, session: AsyncSession, old_stats, new_stats, event_happened):
        """Красивые логи изменений после тика"""
        population = int(new_stats.population)
        delta_mood = float(new_stats.avg_mood or 0) - float(old_stats.avg_mood or 0)
        delta_balance = float(new_stats.total_balance or 0) - float(old_stats.total_balance or 0)
        
        # 🎨 ОСНОВНАЯ СТАТИСТИКА
        mood_delta_str = f"🟢+{delta_mood:.1f}" if delta_mood > 0 else f"🔴{delta_mood:.1f}"
        balance_delta_str = f"🟢+{delta_balance:,.0f}" if delta_balance > 0 else f"🔴{delta_balance:,.0f}"
        
        logger.info(f"""
🏙️  === ТИК СИМУЛЯЦИИ ЗАВЕРШЕН ===
👥 Население: {population}
😊 Среднее настроение: {new_stats.avg_mood:.1f}% ({mood_delta_str}%)
💰 Общий баланс: {new_stats.total_balance:,.0f}₽ ({balance_delta_str}₽)
📊 Диапазон настроения: {new_stats.min_mood:.0f} - {new_stats.max_mood:.0f}%
        """)
        
        # 🔥 ТОП ИЗМЕНЕНИЙ
        await cls._log_top_changes(session)
        
        if event_happened:
            logger.info("🌪️  ПРОИЗОШЛО НЕОБЫЧНОЕ СОБЫТИЕ!")
        
        logger.info("─" * 60)
    
    @classmethod
    async def _log_top_changes(cls, session: AsyncSession):
        """Топ-3 жителя по изменениям"""
        # Самый счастливый
        happiest = await session.execute(
            select(Citizen).order_by(Citizen.mood.desc()).limit(1)
        )
        top_happy = happiest.scalar()
        
        # Самый богатый
        richest = await session.execute(
            select(Citizen).order_by(Citizen.balance.desc()).limit(1)
        )
        top_rich = richest.scalar()
        
        # Самый несчастный
        saddest = await session.execute(
            select(Citizen).order_by(Citizen.mood.asc()).limit(1)
        )
        top_sad = saddest.scalar()
        
        logger.info(f"""
⭐ ТОП ИЗМЕНЕНИЙ:
   😄 Самый счастливый: {top_happy.name} ({top_happy.mood:.0f}%)
   💎 Самый богатый: {top_rich.name} ({top_rich.balance:,.0f}₽)
   😢 Самый несчастный: {top_sad.name} ({top_sad.mood:.0f}%)
        """)
    
    @classmethod
    async def _work_cycle(cls, session: AsyncSession):
        stmt = select(Citizen)
        result = await session.execute(stmt)
        citizens = result.scalars().all()
        
        for citizen in citizens:
            if citizen.mood > 20 and random.random() < 0.8:
                salary = cls.JOB_SALARIES.get(citizen.profession, 2000)
                citizen.balance += salary * 0.1
                citizen.mood -= random.uniform(5, 15)
                citizen.last_work = datetime.utcnow()
    
    @classmethod
    async def _spending_cycle(cls, session: AsyncSession):
        stmt = select(Citizen)
        result = await session.execute(stmt)
        citizens = result.scalars().all()
        
        for citizen in citizens:
            expenses = random.uniform(50, 300)
            citizen.balance = max(0, citizen.balance - expenses)
            citizen.mood += random.uniform(-10, 5)
    
    @classmethod
    async def _social_interaction(cls, session: AsyncSession):
        stmt = select(Citizen)
        result = await session.execute(stmt)
        citizens = result.scalars().all()
        
        for citizen in citizens:
            interactions = random.randint(1, 5)
            mood_change = random.uniform(-10, 15) * interactions
            citizen.mood = max(0, min(100, citizen.mood + mood_change))
    
    @classmethod
    async def _unusual_event(cls, session: AsyncSession):
        event = random.choice(cls.UNUSUAL_EVENTS)
        new_event = Event(
            name=event["name"],
            description=event["desc"],
            mood_impact=event["mood"],
            balance_impact=event["balance"]
        )
        session.add(new_event)
        
        stmt = select(Citizen)
        result = await session.execute(stmt)
        citizens = result.scalars().all()
        
        for citizen in citizens:
            citizen.mood = max(0, min(100, citizen.mood + event["mood"]))
            citizen.balance += event["balance"] * random.uniform(0.5, 1.5)
    
    @classmethod
    async def _update_city_stats(cls, session: AsyncSession):
        stmt = select(
            func.avg(Citizen.mood).label("avg_mood"),
            func.sum(Citizen.balance).label("total_balance"),
            func.count().label("population")
        )
        result = await session.execute(stmt)
        stats = result.fetchone()
        
        new_stat = CityStats(
            avg_mood=float(stats.avg_mood or 0),
            total_balance=float(stats.total_balance or 0),
            population=int(stats.population),
            gdp=float(stats.total_balance or 0) * 0.001
        )
        session.add(new_stat)
