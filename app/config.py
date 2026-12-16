import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@localhost:5432/pcshop",
    )
    session_secret: str = os.getenv(
        "SESSION_SECRET", "change-this-development-secret-before-deployment"
    )
    session_https_only: bool = os.getenv("SESSION_HTTPS_ONLY", "false").lower() == "true"


settings = Settings()