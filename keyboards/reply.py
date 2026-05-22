from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButton


def start_kb():
    kb = ReplyKeyboardBuilder()
    kb.add(
        KeyboardButton(text='Узнать погоду'),
        KeyboardButton(text='Узнать историю'),
    )
    return kb.as_markup(resize_keyboard=True)
