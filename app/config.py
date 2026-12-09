
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str
    app_version: str
    environment: str


settings = Settings(
    app_name=os.getenv("APP_NAME", "DevSecOps Demo API"),
    app_version=os.getenv("APP_VERSION", "0.1.0"),
    environment=os.getenv("APP_ENV", "development"),
)
