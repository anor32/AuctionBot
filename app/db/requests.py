from sqlalchemy import select


from app.db.models import Lot, LotStatus, User, Bet
from app.settings.db_conn import async_session
from app.schemes import DtoLotSchema, DtoBetSchema




class DBQueries:
    @staticmethod
    async def create_lot( data: DtoLotSchema) -> None:
        async with async_session() as session:
            lot_data = data.model_dump()
            lot_data['status'] = LotStatus.ACTIVE
            session.add(Lot(**lot_data))
            await session.commit()

    @staticmethod
    async def set_user( user_data: dict) -> None:
        tg_id = user_data['tg_id']
        async with async_session() as session:
            user = await  session.scalar(select(User).where(User.tg_id == tg_id))

            if not user:
                session.add(User(**user_data))
                await session.commit()

    @staticmethod
    async def create_bet( bet_data: DtoBetSchema) -> None:
        async with async_session() as session:
            session.add(bet_data)
            await session.commit()
