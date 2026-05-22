from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class WeatherData:
    city: str

    temperature: float
    feels_like: float
    user_id: int
    created_at: datetime = datetime.now()

    def to_dict(self) -> dict:
        return {
            "city": self.city,
            "temperature": self.temperature,
            "feels_like": self.feels_like,
            "user_id": self.user_id,
            "created_at": self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

    @staticmethod
    def from_dict(data: dict):
        return WeatherData(
            city=data['city'],
            temperature=data['temperature'],
            feels_like=data['feels_like'],
            user_id=data['user_id'],
            created_at=data['created_at'],
        )

# city
# temperature
# feels_like
# wind_speed
# description
# timestamp 2026-04-17 15:30


