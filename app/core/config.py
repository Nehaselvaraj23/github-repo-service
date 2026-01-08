from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://github_user:github123@localhost:5433/github_repo_db"

    class Config:
        env_file = ".env"

settings = Settings()


