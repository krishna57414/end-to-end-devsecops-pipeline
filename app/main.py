
from fastapi import FastAPI

from app.config import settings


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="A demonstration API for a secure DevSecOps pipeline.",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to the DevSecOps Demo API",
        "service": settings.app_name,
        "environment": settings.environment,
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }


@app.get("/ready")
def readiness():
    return {
        "status": "ready",
    }


@app.get("/version")
def version():
    return {
        "version": settings.app_version,
    }
