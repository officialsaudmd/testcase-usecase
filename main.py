from fastapi import FastAPI
from routes.weather import router as weather_router
from core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)


@app.get("/")
def home():
    return {
        "message": "Production Ready Weather API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(weather_router)