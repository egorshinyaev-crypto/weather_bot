from aiogram import Router, types, F
from keyboards.callback import show_services_keyboard
from states.weather import WeatherStates
from aiogram.fsm.context import FSMContext

router = Router()


@router.callback_query(F.data == "json_storage")
async def handle_json_storage(callback: types.CallbackQuery):
    chat_id = callback.message.chat.id
    await callback.message.edit_text(
        'Вы выбрали "Json storage"\nВыберите сервис получения погоды',
        reply_markup=show_services_keyboard("json_storage"),
    )


@router.callback_query(F.data == "database_storage")
async def handle_database_storage(callback: types.CallbackQuery):
    chat_id = callback.message.chat.id  # callback.data

    await callback.message.edit_text(
        'Вы выбрали "Database storage"\nВыберите сервис получения погоды',
        reply_markup=show_services_keyboard('database_storage')
    )


@router.callback_query(F.data.startswith('service'))
async def handle_service_get_city(callback: types.CallbackQuery, state: FSMContext):
    chat_id = callback.message.chat.id  
    
    _, service_name, storage_name = callback.data.split(':')

    await state.update_data(service_name=service_name, storage_name=storage_name)

    await state.set_state(WeatherStates.city)  # указываем какое действие должно запуститься следующим
    
    await callback.message.edit_text('Напиши название города, в котором хотите узнать погоду')
    
    
