from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Meridian"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/meridian"
    jwt_secret: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    cors_origins: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:5173",
            "http://127.0.0.1:5173",
            "http://0.0.0.0:5173",
        ]
    )
    seed_admin_email: str = "admin@meridian.local"
    seed_admin_password: str = "admin123"
    local_storage_path: str = "./storage"
    expiry_alert_days: int = 30

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)


settings = Settings()
