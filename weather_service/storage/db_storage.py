import os

import sqlite3

from weather_service.models.weather import WeatherData
from weather_service.storage.base import BaseStorage


class DatabaseStorage(BaseStorage):
    # database
    def __init__(self, db_path='data/weather.db'):
        self._db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)

    def save(self, data: WeatherData):
        with self._connect() as connection:
            connection.execute(
                """
                insert into weather
                    (city, temperature, feels_like, user_id, created_at)
                values(?,?,?,?,?) ;
                """,
                (data.city, data.temperature, data.feels_like, data.user_id, data.created_at)
            )
            print(f'[DB] сохранено в {self._db_path}')

    def load_all(self) -> list[WeatherData]:
        with self._connect() as connection:
            result = "select * from weather order by id"
            result = connection.execute(result).fetchall()
            return [WeatherData(
                city=row['city'],
                temperature=row['temperature'],
                feels_like=row['feels_like'],
                user_id=row['user_id'],
                created_at=row['created_at']
            ) for row in result]

    def _connect(self):
        connection = sqlite3.connect(self._db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _init(self):
        with self._connect() as connection:
            connection.execute(self._CREATE_TABLE)







