from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "AI Task Orchestrator"
    DATABASE_URL: str = "sqlite:///./orchestrator.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    MAX_WORKERS: int = 4
    TASK_TIMEOUT: int = 300
    
    class Config:
        env_file = ".env"

settings = Settings()
