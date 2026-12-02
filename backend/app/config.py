from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Lumisend"
    debug: bool = False
    cors_origins: str = "http://localhost:4200"
    command_timeout_seconds: int = 10
    bot_token: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()