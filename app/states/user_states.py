

from aiogram.fsm.state import StatesGroup, State


class BetCreation(StatesGroup):
    amount = State()