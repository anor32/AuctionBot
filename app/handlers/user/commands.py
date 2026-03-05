from aiogram import Router
from aiogram.filters import CommandStart, CommandObject, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.db.requests import DBQueries
from app.handlers.user.utils import check_bet, edit_post_channel, notify_user
from app.keyboards.inline_boards import user_bet_board
from app.schemes import UserSchema, BetSchema
from app.templates.user_messages import get_start_message

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, command: CommandObject):
    user = message.from_user
    user_data = {}
    user_data['tg_id'] = user.id
    user_data['user_name'] = user.username

    if command.args:
        lot_id = command.args
        user_data['lot_id'] = int(lot_id)
        print(lot_id)
    schema = UserSchema(**user_data).model_dump()

    await DBQueries.get_user_or_create(schema)
    await message.answer(get_start_message(), reply_markup=user_bet_board)


@router.message(StateFilter('amount'))
async def make_bet(message: Message, state: FSMContext):
    tg_id = message.from_user.id
    bet_data = {}
    user = await DBQueries.get_user_or_create({'tg_id':tg_id})
    bet_data['user_id'] = user.id
    bet_data['lot_id'] = user.lot_id
    bet_data['amount'] = message.text
    error = await check_bet(bet_data)
    if error:
        await message.answer(error)
        return
    schema = BetSchema(**bet_data)
    await message.answer('Ставка успешно повышена мы сообщим если вашу ставку перебьют')
    await DBQueries.create_bet(schema)
    await DBQueries.update_lot(schema.lot_id,start_price=schema.amount)
    last_bet, prev_bet = await DBQueries.get_last_bet(lot_id=schema.lot_id)
    await edit_post_channel(schema.lot_id)
    await state.clear()


    if prev_bet and prev_bet.user_id != last_bet.user_id:
        await notify_user(prev_bet.user.tg_id,prev_bet.lot)
    elif prev_bet is None and last_bet:
        await message.answer('Вы первый сделали ставку ожидайте мы сообщим вам если вашу ставку перебьют')
    else:
        await message.answer("Ошибка ставок нет")