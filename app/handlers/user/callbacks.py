from aiogram import F, Router
from aiogram.types import CallbackQuery

callback_router  = Router()
@callback_router.callback_query(F.data == 'board')
async def get_post(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer('hello')