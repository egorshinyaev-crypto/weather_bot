from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        case_sensitive=True,
        env_file_encoding='UTF-8'

    )
    BOT_TOKEN: str = 'token'
    WEATHER_API_KEY: str = ''
    OPENWEATHER_API_KEY: str = ''


app_settings = AppSettings()
