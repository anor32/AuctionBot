from datetime import datetime

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from app.keyboards.inline_boards import betting_board
from app.loader import bot
from app.settings.config import CHANNEL
from app.templates.admin_messages import get_lot_text
from app.schemes import DtoLotSchema
from app.db.requests import DBQueries
callback_router  = Router()
@callback_router.callback_query(F.data == 'publicate')
async def post_to_channel(callback: CallbackQuery,state: FSMContext):
    data = await state.get_data()
    lot_text = get_lot_text(data)
    await bot.send_message(
        chat_id = CHANNEL,
        text=lot_text,
        reply_markup = betting_board,
        parse_mode = "HTML",
    )
    data['photo'] = data['photo'].file_id
    data['end_date'] = datetime.strptime(data['end_date'] , "%d.%m.%Y")
    await DBQueries.create_lot(DtoLotSchema(**data))
    await state.clear()
    await callback.message.answer('Пост опубликован')

@callback_router.callback_query(F.data == 'cancel')
async def cancel_lot_creating(callback: CallbackQuery,state:FSMContext):
    await callback.message.delete()
    await callback.message.answer('Создание лота отменено')
    await state.clear()