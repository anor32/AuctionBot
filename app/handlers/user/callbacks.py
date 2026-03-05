from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

callback_router  = Router()

@callback_router.callback_query(F.data == 'bet')
async def make_bet(callback: CallbackQuery,state:FSMContext):
    await state.set_state('amount')
    await callback.message.answer('Введите сумму итоговую сумму')
    await callback.answer()

