from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Enterprise AI Service"
    APP_ENV: str = "development"

    CHROMA_HOST: str
    CHROMA_PORT: int
    CHROMA_COLLECTION: str

    OLLAMA_BASE_URL: str
    OLLAMA_MODEL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()