from abc import ABC, abstractmethod

from weather_service.models.weather import WeatherData


class BaseStorage(ABC):
    @abstractmethod
    def save(self, data: WeatherData):
        pass

    @abstractmethod
    def load_all(self) -> list[WeatherData]:
        pass


