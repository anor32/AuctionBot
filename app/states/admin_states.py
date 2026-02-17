from aiogram.fsm.state import StatesGroup, State


class LotCreation(StatesGroup):
    name = State()
    description = State()
    photo = State()
    start_price = State()
    step_bet = State()
    end_data = State()


