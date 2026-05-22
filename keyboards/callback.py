from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton


def show_storages_keyboard():
    kb = InlineKeyboardBuilder()
    
    kb.row(InlineKeyboardButton(text='Json storage', callback_data='json_storage'))
    kb.row(InlineKeyboardButton(text='Database storage', callback_data='database_storage'))
    
    return kb.as_markup()



def show_services_keyboard(storage_name):
    kb = InlineKeyboardBuilder()
    
    kb.row(InlineKeyboardButton(text='Openweathermap', callback_data=f'service:openweathermap:{storage_name}'))
    kb.row(InlineKeyboardButton(text='Weatherapi', callback_data=f'service:weatherapi:{storage_name}'))
    return kb.as_markup()

# monkeytype
# ratatype