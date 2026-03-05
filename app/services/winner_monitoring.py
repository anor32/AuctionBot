import asyncio

from app.db.requests import DBQueries
from app.handlers.user.utils import notify_winner


async def monitoring_winners()->None:
    while True:
        lots = await DBQueries.check_lots()

        for lot in lots:
            await DBQueries.close_lot(lot)
            winner = await DBQueries.get_winner(lot)
            if winner:
                await notify_winner(winner)
        await asyncio.sleep(24 * 60 * 60)
