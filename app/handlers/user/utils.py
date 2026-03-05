from pydantic import ValidationError

from app.db.models import User, Lot
from app.db.requests import DBQueries
from app.keyboards.inline_boards import create_board_bet
from app.schemes import BetSchema
from app.loader import bot
from app.settings.config import CHANNEL
from app.templates.admin_messages import get_lot_text


async def check_bet(data:dict)->str| bool:

    if data.get('lot_id'):
        try:
            BetSchema(**data)
        except ValidationError:

            return "Ошибка переданы некорректные данные "
        await DBQueries.show_all_lots()
        print(f"Ищу лот с ID: {data['lot_id']}, тип: {type(data['lot_id'])}")
        lot =  await DBQueries.get_lot(id = data['lot_id'])
        amount =  int(data['amount'])
        min_step = lot.step_bet
        if   amount < lot.start_price + min_step:
          return f"вы не можете повысить ставку меньше чем {lot.start_price+ min_step}  "
        else:
            return False

    else:
        return 'чтобы сделать ставку зайдите в наш телеграм канал выберете пост и перейдите по ссылке и попробуйте снова'


async def notify_user(tg_id:int,lot:Lot):
    await bot.send_message(chat_id=tg_id, text= f'Ваша ставка была перебита текущая стоимость {lot.start_price} для лота {lot.name}')

async def notify_winner(user:User)->None:
    await bot.send_message(chat_id=user.tg_id, text="Поздравляем с победой  в аукционе с вами свяжется наш менеджер в течении 3 дней")


async def edit_post_channel(lot_id:int) -> None:
    lot = await DBQueries.get_lot(lot_id)
    lot_dict = {
        'name': lot.name,
        'description': lot.description,
        'start_price': lot.start_price,
        'step_bet': lot.step_bet,
        'end_date': lot.end_date
    }
    if not lot or not lot.message_id:
        print(" Нет message_id")
        return
    lot_text = await get_lot_text(lot_dict)
    print(lot_text)
    await bot.edit_message_caption(
        chat_id=CHANNEL,
        message_id=lot.message_id,
        caption= lot_text,
        parse_mode='HTML',
        reply_markup=create_board_bet(lot_id)
    )