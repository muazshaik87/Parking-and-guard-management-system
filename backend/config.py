from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    supabase_url: Optional[str] = None
    supabase_key: Optional[str] = None
    guard_inactivity_threshold_minutes: int = 30
    alert_check_interval_seconds: int = 60
    upload_dir: str = "./uploads"

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
