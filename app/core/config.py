from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Config(BaseSettings):
    database_url: Optional[str] = None
    debug: bool = True

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

config = Config()