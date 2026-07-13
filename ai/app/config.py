from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Enterprise AI Service"
    APP_ENV: str = "development"

    CHROMA_HOST: str
    CHROMA_PORT: int
    CHROMA_COLLECTION: str

    OLLAMA_BASE_URL: str
    OLLAMA_MODEL: str

    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_NAME: str = "enterprise_db"

    JWT_SECRET_KEY: str = "supersecretkey"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()