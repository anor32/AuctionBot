from aiogram import Router
from aiogram.filters import CommandStart, Command
from  aiogram.types import Message
from app.templates.user_messages import get_start_message
import logging
router = Router()




@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(get_start_message())


@router.message(Command('about'))
async def cmd_start(message: Message):
    await message.answer('я создан чтобы любить я бот')


@router.message(Command('bet'))
async def make_bet(message: Message):
    logging.info(message.text)
    await message.answer(f' ставка в размере сделана {message.text}')