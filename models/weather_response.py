from pydantic import BaseModel


class WeatherResponse(BaseModel):
    city: str
    country: str
    temperature: float
    feels_like: float
    humidity: int
    weather: str
    wind_speed: float
