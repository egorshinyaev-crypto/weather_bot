import asyncio
import logging

from aiogram import Dispatcher, Bot

from config.settings import app_settings

from handlers.text import router as text_router
from handlers.callback import router as callback_router
from database.tables import create_users_table, create_weather_table


# id
# weather
# city
# temperature
# feels_like
# created_at
# user_id


async def main():
    logging.basicConfig(level=logging.INFO)  # логирование

    # создание таблиц БД
    create_users_table('bot_weather.db')
    create_weather_table('bot_weather.db')

    bot = Bot(token=app_settings.BOT_TOKEN)

    dp = Dispatcher()

    dp.include_router(text_router)
    dp.include_router(callback_router)

    await dp.start_polling(bot)


asyncio.run(main())


