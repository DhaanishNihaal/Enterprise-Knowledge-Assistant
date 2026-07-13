from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    APP_NAME: str
    APP_ENV: str

    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str

    MONGO_URI: str
    MONGO_DB: str

    CHROMA_HOST: str
    CHROMA_PORT: int
    CHROMA_COLLECTION: str

    class Config:
        env_file = ".env"


settings = Settings()