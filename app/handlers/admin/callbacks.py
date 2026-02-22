from datetime import datetime

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from app.db.requests import DBQueries
from app.keyboards.inline_boards import create_board_bet
from app.loader import bot
from app.schemes import DtoLotSchema
from app.settings.config import CHANNEL
from app.templates.admin_messages import get_lot_text

callback_router = Router()


@callback_router.callback_query(F.data == 'publicate')
async def post_to_channel(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    lot_text = get_lot_text(data)
    data['photo'] = data['photo'].file_id
    data['end_date'] = datetime.strptime(data['end_date'], "%d.%m.%Y")
    lot_id = await DBQueries.create_lot(DtoLotSchema(**data))

    await bot.send_message(
        chat_id=CHANNEL,
        text=lot_text,
        reply_markup=create_board_bet(lot_id),
        parse_mode="HTML",
    )
    await state.clear()
    await callback.message.answer('Пост опубликован')


@callback_router.callback_query(F.data == 'cancel')
async def cancel_lot_creating(callback: CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await callback.message.answer('Создание лота отменено')
    await state.clear()
