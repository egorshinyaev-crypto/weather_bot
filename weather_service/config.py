import os

from dotenv import load_dotenv


load_dotenv()


def get_api_key() -> str:
    key = os.getenv("WEATHER_API_KEY", "")
    key2 = os.getenv('OPENWEATHER_API_KEY', '')
    if not key and not key2:
        raise EnvironmentError("АПИ ключ не найден")
    return {
        'key_1': key,
        'key_2': key2
    }



