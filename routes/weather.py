from fastapi import APIRouter

from models.weather_response import WeatherResponse
from services.weather_service import WeatherService

router = APIRouter(prefix="/weather", tags=["Weather"])


@router.get("/{city}", response_model=WeatherResponse)
async def get_weather(city: str):
    return await WeatherService.fetch_weather(city)
