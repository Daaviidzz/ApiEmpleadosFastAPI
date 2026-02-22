from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class ApplicationSettings(BaseSettings):
    db_connection_string: Optional[str] = None
    development_mode: bool = True

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

app_settings = ApplicationSettings()
