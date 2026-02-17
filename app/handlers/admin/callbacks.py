from aiogram import F, Router
from aiogram.types import CallbackQuery

from app.settings.config import CHANNEL

callback_router  = Router()
@callback_router.callback_query(F.data == 'publicate')
async def post_to_channel(callback: CallbackQuery):
    await callback.answer(сhat_id = CHANNEL,text='пост текста ')
