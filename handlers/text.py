from aiogram import Router, types, F
from aiogram.filters.command import Command, CommandStart
from keyboards.reply import start_kb
from database import functions as db_funcs
from keyboards.callback import show_storages_keyboard
from states.weather import WeatherStates
from aiogram.fsm.context import FSMContext
from weather_service.storage.db_storage import DatabaseStorage
from weather_service.services.weatherapi import WeatherapiService
from weather_service.services.openweathermap import OpenWeatherService
from config.settings import app_settings

router = Router()


@router.message(CommandStart())
async def handle_start(message: types.Message):
    chat_id = message.chat.id
    username = message.chat.username

    db_user = db_funcs.get_user_by_tg_chat_id('bot_weather.db', chat_id)
    print(db_user)
    db_funcs.add_user('bot_weather.db', username, chat_id)
    await message.answer('Hello, user', reply_markup=start_kb())


@router.message(Command('help'))
async def handle_help(message: types.Message):
    await message.answer('help')


# сделать отдельную обработку команд /help, /about


# lambda msg: msg.text == 'asdf'
@router.message(F.text.lower() == 'узнать погоду')
async def get_city_for_weather(message: types.Message):
    chat_id = message.chat.id

    await message.answer('Выберите место, где будут храниться данные о погоде', reply_markup=show_storages_keyboard())


@router.message(WeatherStates.city)
async def get_weather_by_city(message: types.Message, state: FSMContext):
    state_data = await state.get_data()

    service_name = state_data.get('service_name')
    storage_name = state_data.get('storage_name')

    if storage_name == 'database_storage':
        storage = DatabaseStorage('./bot_weather.db')
    else:
        storage = None

    if service_name == 'openweathermap':
        service = OpenWeatherService(api_key=app_settings.OPENWEATHER_API_KEY)
    elif service_name == 'weatherapi':
        service = WeatherapiService(api_key=app_settings.WEATHER_API_KEY)

    user_id = db_funcs.get_user_by_tg_chat_id('./bot_weather.db', message.chat.id)
    weather_data = service.get_weather(message.text, user_id[0])
    storage.save(weather_data)

    await message.answer(f'''
City: {weather_data.city}
Temperature: {weather_data.temperature}
Feels like: {weather_data.feels_like}
Created at: {weather_data.created_at.isoformat()}
''')
    await state.clear()

# TODO: отобразить историю переводов пользователя

@router.message(F.text.lower() == 'узнать историю')
async def get_city_for_weather(message: types.Message):
    chat_id = message.chat.id

    await message.answer('история')
