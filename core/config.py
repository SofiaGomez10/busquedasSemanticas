from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from typing import List


class Settings(BaseSettings):
    # Configuracion de base de datos
    DATABASE_URL: str = Field(
        ...,
        description="URL de conexion a PostgreSQL"
    )

    DEBUG: bool = Field(
        default=False,
        description="Modo debug para SQLAlchemy (muestra consultas SQL en consola)"
    )
    # Configuración de la aplicación
    APP_NAME: str = Field(
        default="Wine Semantic Search API",
        description="Nombre de la aplicación"
    )

    APP_VERSION: str = Field(
        default="1.0.0",
        description="Versión de la aplicación"
    )

    # Configuración de CORS
    ALLOWED_ORIGINS: List[str] = Field(
        default=["*"],
        description="Orígenes permitidos para CORS"
    )

    # Configuración de embeddings
    EMBEDDING_DIM: int = Field(
        default=512,
        description="Dimensión de los embeddings (pgvector)"
    )

    EMBEDDING_MODEL_NAME: str = Field(
        default="distiluse-base-multilingual-cased-v2",
        description="Modelo de SentenceTransformers"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()  # type: ignore
