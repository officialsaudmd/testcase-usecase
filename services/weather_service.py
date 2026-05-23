import httpx

from core.config import settings
from core.logger import logger
from utils.exceptions import WeatherAPIException


class WeatherService:

    @staticmethod
    async def fetch_weather(city: str):
        params = {
            "q": city,
            "appid": settings.OPENWEATHER_API_KEY,
            "units": "metric"
        }

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(
                    settings.OPENWEATHER_BASE_URL,
                    params=params
                )

            if response.status_code != 200:
                raise WeatherAPIException("City not found")

            data = response.json()

            logger.info(f"Weather fetched for city: {city}")

            return {
                "city": data["name"],
                "country": data["sys"]["country"],
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "weather": data["weather"][0]["description"],
                "wind_speed": data["wind"]["speed"]
            }

        except Exception as ex:
            logger.error(str(ex))
            raise WeatherAPIException(str(ex))