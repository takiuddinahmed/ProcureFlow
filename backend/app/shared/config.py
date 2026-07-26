from functools import lru_cache
from typing import Literal
from pydantic import Field
from pydantic_settings import BaseSettings

class Config(BaseSettings):

    app_name: str = "Procureflow API"
    app_environment: Literal["local", "test", "staging", "production"] = Field(
        default="local",
        validation_alias="APP_ENVIRONMENT"
    )
    app_debug: bool = Field(
        default=True,
        validation_alias="APP_DEBUG"
    )

    host: str = Field(
        default="0.0.0.0",
        validation_alias="API_HOST"
    )
    port: int = Field(
        default=8000,
        validation_alias="API_PORT"
    )

    postgres_dsn: str = Field(
        validation_alias="POSTGRES_DSN"
    )
    redis_dsn: str = Field(
        validation_alias="REDIS_DSN"
    )
    
    graphql_ide_enabled: bool = Field(
        default=True,
        validation_alias="GRAPHQL_IDE_ENABLED"
    )

@lru_cache
def get_config() -> Config:
    return Config()
