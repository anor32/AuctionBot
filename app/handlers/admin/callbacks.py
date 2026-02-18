from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from app.keyboards.inline_boards import betting_board
from app.settings.config import CHANNEL
from app.templates.admin_messages import get_lot_text

callback_router  = Router()
@callback_router.callback_query(F.data == 'publicate')
async def post_to_channel(callback: CallbackQuery,state: FSMContext):
    data = await state.get_data()
    lot_text = get_lot_text(data)
    await callback.answer(сhat_id = CHANNEL, text=lot_text, reply_markup = betting_board)
