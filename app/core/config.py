from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite+aiosqlite:///echo_city.db"
    simulation_tick_seconds: int = 30
    initial_citizens: int = 10
    secret_key: str = "change-me-in-production"

    class Config:
        env_file = ".env"

settings = Settings()
