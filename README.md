# Эхо-город 🏙️
Асинхронный симулятор цифрового города: жители работают, тратят деньги, общаются, происходят случайные события.  
FastAPI + async SQLAlchemy + SQLite.

## Требования
- Python 3.10+
- (рекомендуется) VS Code + расширение SQLite Viewer

## Установка и запуск
python -m venv .venv

Windows:
..venv\Scripts\activate



.env
cp .env.example .env

uvicorn app.main:app --reload

text

## Где что смотреть
- Swagger: http://localhost:8000/docs
- База данных: файл `echo_city.db` появится в корне проекта (открывай через SQLite Viewer в VS Code).

## API
- `GET /v1/city` — статистика города
- `GET /v1/citizens?min_mood=70&profession=врач` — жители с фильтрами
- `POST /v1/event` — запустить случайное событие

## Полезные настройки (.env)
- `SIMULATION_TICK_SECONDS=30` — период тика
- `INITIAL_CITIZENS=10` — сколько жителей создать при старте
- `DATABASE_URL=sqlite+aiosqlite:///echo_city.db`