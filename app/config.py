from os import environ as env
from pydantic import Field, BaseModel

class PostgresConfig(BaseModel):
    host: str = Field(alias="POSTGRES_HOST")
    port: int = Field(alias="POSTGRES_PORT")
    login: str = Field(alias="POSTGRES_USER")
    password: str = Field(alias="POSTGRES_PASSWORD")
    database: str = Field(alias="POSTGRES_DB")
    
class HttpConfig(BaseModel):
    cors_origins: list[str] = Field(alias="CORS_ORIGINS")


class Config(BaseModel):
    postgres: PostgresConfig = Field(default_factory=lambda: PostgresConfig(**env))
    http: HttpConfig = Field(default_factory=lambda: HttpConfig(**env))