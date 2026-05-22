from weather_service.services.base import BaseWeatherService
from weather_service.models.weather import WeatherData
import requests


class WeatherapiService(BaseWeatherService):
    def __init__(self, api_key):
        self.api_key = api_key

    def get_weather(self, city, user_id):
        params = {
            'q': city,
            'key': self.api_key
        }

        response = requests.get('http://api.weatherapi.com/v1/current.json', params=params).json()
        return WeatherData(
            city=response['location']['name'],
            temperature=response['current']['temp_c'],
            feels_like=response['current']['feelslike_c'],
            user_id=user_id
        )


# чистая архитектура
# разбиение на пакеты и модули
