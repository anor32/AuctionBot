from aiogram import Router
from aiogram.filters import CommandStart, Command
from  aiogram.types import Message
from app.keyboards import reply_boards as  rb
from app.keyboards import inline_boards as ib
router = Router()


start_message ="""Добро пожаловать в автомобильный аукцион!

Здесь вы можете найти редкие и интересные автомобили и побороться за них в честных торгах.

Как это работает:
1. Смотрите посты с машинами в нашем канале.
2. Нажимаете кнопку «Сделать ставку» под понравившимся лотом.
3. Вводите сумму в личном чате со мной.
4. Следите за обновлениями — я сообщу, если вашу ставку перебьют или если вы победите.

Удачных торгов! """

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(start_message,reply_markup=ib.test_board)


@router.message(Command('about'))
async def cmd_start(message: Message):
    await message.answer('я создан чтобы любиьь я бот')