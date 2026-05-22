from abc import ABC, abstractmethod

from weather_service.models.weather import WeatherData


class WeatherServiceError(Exception):
    """Ошибка при получении данных о погоде"""



class BaseWeatherService(ABC):
    @abstractmethod
    def get_weather(self, city):
        pass





