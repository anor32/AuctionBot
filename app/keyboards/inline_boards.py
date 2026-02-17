from aiogram.types import InlineKeyboardMarkup ,InlineKeyboardButton

publish_board = InlineKeyboardMarkup(inline_keyboard= [
    [InlineKeyboardButton(text='Опубликовать',callback_data='publicate'),
    InlineKeyboardButton(text='Отменить',callback_data='cancel')]
    ])