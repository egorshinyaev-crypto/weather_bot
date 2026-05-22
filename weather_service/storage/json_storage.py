from .base import BaseStorage
import json
import os

from models.weather import WeatherData


class JsonStorage(BaseStorage):
    def __init__(self, filepath: str = 'data/weather.json'):
        self.filepath = filepath
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

    def save(self, data: WeatherData):
        records = self._read()
        records.append(data.to_dict())

        with open(self.filepath, mode='w', encoding='utf-8') as f:
            json.dump(records, f, ensure_ascii=False, indent=4)

        print(f'[JSON] сохранено в {self.filepath}')

    def load_all(self) -> list[WeatherData]:
        return [WeatherData.from_dict(item) for item in self._read()]

    def _read(self) -> list[dict]:
        if not os.path.exists(self.filepath):
            return []

        with open(self.filepath, mode='r', encoding='utf-8') as f:
            return json.load(f)
