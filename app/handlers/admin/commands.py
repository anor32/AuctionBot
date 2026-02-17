from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm import state
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.keyboards.inline_boards import publish_board
from app.states.admin_states import LotCreation as lotCr

admin_router = Router()


@admin_router.message(Command('publish'))
async def publish_lot_name(message: Message, state: FSMContext):
    await state.set_state(lotCr.name)
    await message.answer('начинаем процесс создания лота для начала напишите имя машины для продажи')


@admin_router.message(lotCr.name)
async def publish_lot_description(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(lotCr.description)
    await message.answer('Введите Описание для машины')


@admin_router.message(lotCr.description)
async def publish_lot_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await state.set_state(lotCr.photo)
    await message.answer('Отправьте фото машины')


@admin_router.message(lotCr.photo)
async def publish_lot_photo(message: Message, state: FSMContext):
    await state.update_data(photo=message.photo)
    await state.set_state(lotCr.start_price)
    await message.answer('Введите стартовую цену')


@admin_router.message(lotCr.start_price)
async def publish_lot_start_bet(message: Message, state: FSMContext):
    await state.update_data(start_price=message.text)
    await state.set_state(lotCr.step_bet)
    await message.answer('Введите шаг ставки')


@admin_router.message(lotCr.step_bet)
async def publish_lot_data(message: Message, state: FSMContext):
    await state.update_data(step_bet=message.text)
    await state.set_state(lotCr.end_data)
    await message.answer('введите дату конца ставок ')


@admin_router.message(lotCr.end_data)
async def publish_lot_data(message: Message, state: FSMContext):
    await state.update_data(end_data=message.text)
    data = await state.get_data()
    photo = data['photo'][-1].file_id

    lot_text = f"""
    <b>НОВЫЙ АУКЦИОН!</b>

     <b>Автомобиль:</b> {data['name']}

    <b>Описание:</b>
    {data['description']}

     <b>Стартовая цена:</b> {data['start_price']} ₽
     <b>Минимальный шаг:</b> {data['step_bet']} ₽

     <b>Аукцион проводится до:</b> {data['end_data']}

    #аукцион #авто #{data['name'].replace(' ', '_')}
    """

    await message.answer_photo(
        photo=photo,
        caption=lot_text,
        parse_mode="HTML",
        reply_markup=publish_board,
    )

    await state.clear()
