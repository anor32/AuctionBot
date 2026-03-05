from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from app.settings.config import BOT_NAME

publish_board = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Опубликовать', callback_data='publicate'),
     InlineKeyboardButton(text='Отменить', callback_data='cancel')]
])


def create_board_bet(lot_id):
    betting_board = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='Повысить ставку', url=f"https://t.me/{BOT_NAME}?start={lot_id}")],
    ])
    return betting_board


user_bet_board = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Предложить цену', callback_data='bet'), ]])
