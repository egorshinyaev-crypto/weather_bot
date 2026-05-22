import requests
from .base import BaseWeatherService

from weather_service.models.weather import WeatherData


class OpenWeatherService(BaseWeatherService):
    BASE_URL = 'https://api.openweathermap.org/data/2.5/weather'

    def __init__(self, api_key: str):
        self.api_key = api_key

    def get_weather(self, city, user_id):
        params = {
            'q': city,
            'appid': self.api_key,
            'units': 'metric',
            'lang': 'ru'
        }
        response = requests.get(self.BASE_URL, params=params)
        response.raise_for_status()
        response = response.json()

        return WeatherData(
            city=response['name'],
            temperature=response['main']['temp'],
            feels_like=response['main']['feels_like'],
            user_id=user_id
        )