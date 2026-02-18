import logging

from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.keyboards.reply_boards import bet_board
from app.states.user_states import BetCreation
from app.templates.user_messages import get_start_message
from app.validation import Validator
router = Router()




@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(get_start_message(),reply_markup=bet_board)



@router.message(Command('bet'))
async def make_bet(message: Message):
    bet = message.text.split()[-1]
    min_bet = 0
    msg = Validator.check_bet(bet,min_bet)
    await message.answer(msg)



@router.message(F.text =='Повысить  ставку')
async def make_bet(message: Message, state: FSMContext):

    await state.set_state(BetCreation.amount)
    await message.answer('Введите сумму для ставки')

@router.message(BetCreation.amount)
async def publish_lot_data(message: Message, state: FSMContext):
    await state.update_data(amount=message.text)
    data = await state.get_data()
    amount = data['amount']
    min_bet = 0
    bot_answer = Validator.check_bet(amount,min_bet)

    await message.answer(bot_answer)
    await state.clear()