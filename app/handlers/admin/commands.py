from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from pydantic import ValidationError

from app.keyboards.inline_boards import publish_board
from app.middlewares.middlewares import PermissionMiddleware
from app.schemes import LotSchemaState
from app.states.admin_states import LotCreation as lotCr
from app.templates.admin_messages import get_lot_text

admin_router = Router()
admin_router.message.middleware(PermissionMiddleware())


@admin_router.message(Command('publish'))
async def publish_lot_name(message: Message, state: FSMContext):
    await state.set_state(lotCr.name)
    await message.answer('начинаем процесс создания лота для начала напишите имя машины для продажи')


@admin_router.message(lotCr.name)
async def publish_lot_description(message: Message, state: FSMContext):
    name = message.text
    try:
        LotSchemaState(name=name)
        await state.update_data(name=name)
        await state.set_state(lotCr.description)
        await message.answer('Введите Описание для машины')
    except ValidationError as e:

        await message.answer('Ошибка ввода имени неправильная длина ')


@admin_router.message(lotCr.description)
async def publish_lot_description(message: Message, state: FSMContext):
    description = message.text
    try:
        LotSchemaState(description=description)

        await state.update_data(description=description)
        await state.set_state(lotCr.photo)
        await message.answer('Отправьте фото машины')
    except ValidationError as e:

        await message.answer('Ошибка ввода Описания неправильная длина ')


@admin_router.message(lotCr.photo)
async def publish_lot_photo(message: Message, state: FSMContext):
    try:
        photo = message.photo[0]
        LotSchemaState(photo=photo)

        await state.update_data(photo=photo)
        await state.set_state(lotCr.start_price)
        await message.answer('Введите стартовую цену')

    except ValidationError as e:
        error_msg = e.errors()[0]['msg']
        await message.answer(f" {error_msg}")
    except Exception as e:
        await message.answer('Неверный формат фото')


@admin_router.message(lotCr.start_price)
async def publish_lot_start_bet(message: Message, state: FSMContext):
    price = message.text
    try:
        LotSchemaState(start_price=price)

        await state.update_data(start_price=price)
        await state.set_state(lotCr.step_bet)
        await message.answer('Введите шаг ставки')
    except ValidationError as e:
        await message.answer('Ошибка ввода стартовой цены  введите положительное число')


@admin_router.message(lotCr.step_bet)
async def publish_lot_data(message: Message, state: FSMContext):
    bet = message.text
    try:
        LotSchemaState(step_bet=bet)
        await state.update_data(step_bet=bet)
        await state.set_state(lotCr.end_date)

        await message.answer('введите дату конца ставок ')
    except ValidationError as e:
        await message.answer('Ошибка ввода шага ставки введите положительное число  ')


@admin_router.message(lotCr.end_date)
async def finish_lot_data(message: Message, state: FSMContext):
    date = message.text
    try:
        LotSchemaState(end_date=date)

    except ValidationError as e:
        error = e.errors()[0]
        error_msg = error['msg']

        if 'PAST_DATE' in error_msg:
            await message.answer(' Дата должна быть в будущем')
        elif 'YEAR_TOO_HIGH' in error_msg:
            await message.answer('Год слишком большой')
        else:
            await message.answer('Неверный формат. Используйте ДД.ММ.ГГГГ')


    else:
        await state.update_data(end_date=date)
        data = await state.get_data()
        lot_text = await get_lot_text(data)
        photo = data['photo'].file_id

        await message.answer_photo(
            photo=photo,
            caption=lot_text,
            parse_mode="HTML",
            reply_markup=publish_board,
        )
